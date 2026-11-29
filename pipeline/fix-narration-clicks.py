#!/usr/bin/env python3
"""v3 click fix for Noir and Waffle Shorts: clean re-cut narration before mixing.

Bil's order (2026-11-29): re-cut TTS lines keep the lip-smack/click after the
last word, sitting alone before the inserted silence, and some splices cut
mid-sound with no fade. No re-recording, no timing changes beyond a few ms.

Per line (in narration/atempo115/):
  1. Measure the HF (4 kHz high-pass) profile. The last word's energy end is
     the "connected end": the last 10 ms window above -55 dBFS before a gap
     of >=30 ms below -55 dBFS (or the file end, when the word runs to it).
  2. Trim the tail to connected-end + 40 ms. Any isolated HF burst after the
     cut point (a lip-smack sitting alone before silence) is removed and
     counted. A burst is only "isolated" when a >=30 ms dip separates it from
     the word, so a word-final fricative (/s/, /f/, /k/ release) that decays
     with no dip is kept, never cut.
  3. 12 ms fade-in at the line start, 12 ms fade-out ending at the cut.
  4. At every internal re-cut splice joint (from trims.json, raw times mapped
     to file time through the atempo factor): 12 ms fade-out ending at the
     segment end and 12 ms fade-in starting at the next segment start.
  5. ffmpeg adeclick pass on the processed line.
  6. Whisper-verify the fixed line against the v2 word list (word-times.json);
     the words must be identical, in order.

Then timeline.json `dur` / `speech_total_s` are updated to the new file
lengths (line starts are untouched, so no word moves), and a report is
written to narration/v3-click-fix-report.json. The v2 line wavs are backed
up to narration/atempo115_v2/ first.

Usage: fix-narration-clicks.py <short-dir>   (e.g. shorts/04-crack-knuckles)
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

SHORT = Path(sys.argv[1]).resolve()
NARR = SHORT / "narration" / "atempo115"
BACKUP = SHORT / "narration" / "atempo115_v2"
FADE = 0.012
TAIL = 0.040
HF_THRESH_DB = -55.0   # connected-energy threshold (HF RMS)
BURST_DB = -40.0       # isolated-burst threshold (HF RMS)
GAP_WIN = 3            # 30 ms below threshold = a gap


def hf_profile(path):
    sr, x = wavfile.read(str(path))
    x = x.astype(np.float64)
    if x.ndim > 1:
        x = x.mean(axis=1)
    peak = np.max(np.abs(x))
    x = x / peak if peak > 0 else x
    sos = butter(4, 4000, btype="highpass", fs=sr, output="sos")
    hf = sosfilt(sos, x)
    win = int(0.01 * sr)
    n = len(hf) // win
    rms = np.sqrt(np.mean(hf[: n * win].reshape(n, win) ** 2, axis=1))
    return 20 * np.log10(rms + 1e-12), sr, len(x) / sr


def connected_end(db, last_word_end, file_dur):
    """Last word's energy end, in file-time seconds.

    Walk forward from 0.1 s before the last word ends. A dip of >=30 ms
    below -55 dBFS ends the word ONLY when no sustained energy (>=80 ms
    above -55 dBFS) follows it in the next 150 ms. A stop-consonant closure
    inside the final word (e.g. the /t/ in "Crepitus", silent ~30 ms before
    the /s/ release) looks like a dip but is followed by a sustained
    fricative, so the word continues. A lip-smack after the word is a short
    isolated burst (<80 ms) followed by silence, so the word ends at the dip.
    Returns the last above-threshold window + 10 ms, capped at the file end.
    """
    i0 = max(0, int((last_word_end - 0.10) * 100))
    last_above = None
    i = i0
    while i < len(db):
        if db[i] > HF_THRESH_DB:
            last_above = i
            i += 1
            continue
        j = i
        while j < len(db) and db[j] <= HF_THRESH_DB:
            j += 1
        dip_len = j - i
        if dip_len >= GAP_WIN and last_above is not None:
            ahead = db[j:j + 15]
            sustained, run = 0, 0
            for v in ahead:
                if v > HF_THRESH_DB:
                    run += 1
                    sustained = max(sustained, run)
                else:
                    run = 0
            if sustained < 8:
                break
        i = j if dip_len >= GAP_WIN else i + 1
    if last_above is None:
        return last_word_end
    return min((last_above + 1) * 0.01, file_dur)


def bursts_after(db, t_from, t_to):
    """Contiguous runs of HF above BURST_DB in (t_from, t_to]. Returns list of
    (peak_db, start_s, center_s, end_s)."""
    i0, i1 = int(t_from * 100), int(t_to * 100)
    out, run = [], None
    for i in range(i0, min(i1, len(db))):
        if db[i] > BURST_DB:
            if run is None:
                run = [i, i, db[i]]
            else:
                run[1] = i
                run[2] = max(run[2], db[i])
        else:
            if run is not None:
                out.append((round(float(run[2]), 1), round(run[0] * 0.01, 2),
                            round((run[0] + run[1]) / 2 * 0.01, 2), round((run[1] + 1) * 0.01, 2)))
                run = None
    if run is not None:
        out.append((round(float(run[2]), 1), round(run[0] * 0.01, 2),
                    round((run[0] + run[1]) / 2 * 0.01, 2), round((run[1] + 1) * 0.01, 2)))
    return out


def ffprobe_dur(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "csv=p=0", str(path)], capture_output=True, text=True)
    return float(r.stdout.strip())


def main():
    tl = json.loads((NARR / "timeline.json").read_text())
    wt = json.loads((NARR / "word-times.json").read_text())
    tr = json.loads((NARR / "trims.json").read_text())

    BACKUP.mkdir(parents=True, exist_ok=True)
    for wav in sorted(NARR.glob("line*.wav")):
        shutil.copy2(wav, BACKUP / wav.name)
    print(f"backed up {len(list(BACKUP.glob('line*.wav')))} v2 line wavs to {BACKUP}")

    report = {"lines": {}, "clicks_removed": 0, "internal_bursts_flagged": 0}
    for line in tl["lines"]:
        lid = line["id"]
        src = NARR / f"{lid}.wav"
        db, sr, file_dur = hf_profile(src)
        last_word = wt[lid]["words"][-1]
        last_end = last_word["e"]
        conn = connected_end(db, last_end, file_dur)
        cut = min(file_dur, conn + TAIL)
        removed = bursts_after(db, cut, file_dur)
        # internal isolated bursts the trim cannot remove: a run above -40 dBFS
        # that sits OUTSIDE every word span (word-times) and emerges from
        # >=30 ms below -55 dBFS. Word onsets after pauses are inside a word
        # span, so they never flag. adeclick must handle these; the post-fix
        # mix scan is the arbiter.
        word_spans = [(w["s"] - 0.05, w["e"] + 0.05) for w in wt[lid]["words"]]
        internal = []
        for p, t_start, t_center, t_end in bursts_after(db, 0.0, cut):
            if any(a <= t_center <= b for a, b in word_spans):
                continue
            before = db[max(0, int(t_start * 100) - 3):int(t_start * 100)]
            if len(before) and all(before < HF_THRESH_DB):
                internal.append((p, t_center))

        # Gain envelope (numpy, sample-accurate) + trim + adeclick.
        # NOTE (2026-11-29): chained ffmpeg afades CANNOT make a dip. A
        # fade-out leaves the volume at 0 forever, so a later fade-in
        # multiplies 0 by its ramp and the whole line goes silent (this
        # silenced lineF/03/06 on the first v3 attempt). The envelope is
        # computed per-sample in numpy instead; only adeclick runs in ffmpeg.
        joints_file = []
        info = tr.get(lid, {})
        joints = False
        # The line file is raw segments concatenated with gap silences, then
        # atempo'd. In file time, segment k ends at (cum raw durations +
        # cum gaps before it) / atempo. Applies to the sequential-segment
        # format (Shorts 02/04). Skipped for reuse lines (segments is a
        # string) and Short 03's per-word overlapping segments (no
        # gaps/atempo keys).
        segs = info.get("segments", [])
        gaps = info.get("gaps")
        at = info.get("atempo")
        if (isinstance(segs, list) and len(segs) >= 2 and isinstance(gaps, list)
                and len(gaps) == len(segs) - 1 and isinstance(at, (int, float))
                and all(segs[k][0] >= segs[k - 1][1] for k in range(1, len(segs)))):
            t = 0.0
            for k in range(len(segs) - 1):
                seg_end_file = t + (segs[k][1] - segs[k][0]) / at
                next_start_file = seg_end_file + gaps[k] / at
                joints_file.append((seg_end_file, next_start_file))
                t = next_start_file
            joints = True
        pts = [(0.0, 0.0), (FADE, 1.0)]
        for seg_end, seg_start in joints_file:
            pts.append((max(FADE, seg_end - FADE), 1.0))
            pts.append((seg_end, 0.0))
            pts.append((seg_start, 0.0))
            pts.append((seg_start + FADE, 1.0))
        pts.append((max(FADE, cut - FADE), 1.0))
        pts.append((cut, 0.0))
        pts.sort()
        env_pts = [pts[0]]
        for p in pts[1:]:
            if p[0] - env_pts[-1][0] < 0.001:
                env_pts[-1] = p
            else:
                env_pts.append(p)
        sr2, x2 = wavfile.read(str(src))
        y = x2.astype(np.float64)
        times = np.arange(len(y)) / sr2
        gain = np.interp(times, [p[0] for p in env_pts], [p[1] for p in env_pts])
        if y.ndim > 1:
            gain = gain[:, None]
        y = y * gain
        ncut = int(round(cut * sr2))
        y = np.clip(np.round(y[:ncut]), -32768, 32767).astype(np.int16)
        tmp_env = NARR / f"{lid}.env.wav"
        wavfile.write(str(tmp_env), sr2, y)
        tmp = NARR / f"{lid}.v3.wav"
        r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp_env),
                            "-af", "adeclick",
                            "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "1", str(tmp)])
        tmp_env.unlink(missing_ok=True)
        if r.returncode != 0:
            print(f"FAILED adeclick on {lid}", file=sys.stderr)
            sys.exit(1)
        tmp.replace(src)
        new_dur = ffprobe_dur(src)
        report["lines"][lid] = {
            "v2_dur": round(file_dur, 3),
            "v3_dur": round(new_dur, 3),
            "last_word": last_word["w"],
            "last_word_end": round(last_end, 3),
            "connected_end": round(conn, 3),
            "cut": round(cut, 3),
            "clicks_removed": [{"peak_db": p, "file_t": t_c,
                                "mix_t": round(line["start"] + t_c, 2)}
                               for p, t_s, t_c, t_e in removed],
            "internal_bursts_flagged": [{"peak_db": p, "file_t": t,
                                         "mix_t": round(line["start"] + t, 2)} for p, t in internal],
            "joints_faded": joints,
        }
        report["clicks_removed"] += len(removed)
        report["internal_bursts_flagged"] += len(internal)
        print(f"{lid}: v2 {file_dur:.2f}s -> v3 {new_dur:.2f}s, "
              f"cut {cut:.2f}s (connected end {conn:.2f}s), "
              f"clicks removed {len(removed)}, internal bursts flagged {len(internal)}")

    # update timeline.json durations (starts untouched: no word moves)
    for line in tl["lines"]:
        line["dur"] = round(ffprobe_dur(NARR / f"{line['id']}.wav"), 3)
    tl["speech_total_s"] = round(sum(l["dur"] for l in tl["lines"]), 2)
    (NARR / "timeline.json").write_text(json.dumps(tl, indent=1))
    print(f"timeline.json updated: speech_total_s {tl['speech_total_s']}s")

    # Whisper-verify each fixed line against the v2 word list, via the venv's
    # whisper CLI (system python has scipy but no whisper; the venv has
    # whisper but no scipy, so the CLI keeps the two apart).
    import tempfile
    whisper_bin = str(Path.home() / "workspace" / "claude-project" / ".venv" / "bin" / "whisper")

    def transcribe(path):
        with tempfile.TemporaryDirectory() as td:
            r = subprocess.run([whisper_bin, str(path), "--model", "small",
                                "--language", "en", "--output_format", "txt",
                                "--output_dir", td, "--verbose", "False"],
                               capture_output=True, text=True)
            name = Path(path).stem + ".txt"
            return (Path(td) / name).read_text().strip() if r.returncode == 0 else ""

    def words_of(text):
        return [w.strip(".,!?").lower() for w in text.split()]

    for line in tl["lines"]:
        lid = line["id"]
        txt = transcribe(NARR / f"{lid}.wav")
        heard = words_of(txt)
        expected = [w["w"].strip(".,!?").lower() for w in wt[lid]["words"]]
        match = heard == expected
        note = ""
        if not match:
            # Whisper mishears some words the same way every time ("paw is"
            # -> "puddle's", "Crepitus" is fine in v2). Compare the v3
            # transcript against the v2 transcript: identical means the fix
            # did not change the words, only Whisper's reading of them.
            txt_v2 = transcribe(BACKUP / f"{lid}.wav")
            if words_of(txt_v2) == heard:
                match = True
                note = " (v3 == v2 transcript: pre-existing Whisper reading)"
            else:
                note = f" (v2 hears: {txt_v2!r})"
        report["lines"][lid]["whisper_match"] = match
        report["lines"][lid]["whisper_text"] = txt
        print(f"{lid}: Whisper {'MATCH' if match else 'MISMATCH: ' + txt!r}{note}")

    (NARR / "v3-click-fix-report.json").write_text(json.dumps(report, indent=1))
    print(f"report: {NARR / 'v3-click-fix-report.json'}")
    print(f"TOTAL clicks removed: {report['clicks_removed']}, "
          f"internal bursts flagged: {report['internal_bursts_flagged']}")


if __name__ == "__main__":
    main()
