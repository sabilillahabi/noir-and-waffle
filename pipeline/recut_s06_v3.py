#!/usr/bin/env python3
"""Re-cut Short 06 narration lines for v3 (Bil's review fix, 2026-11-30).

Method (same as the v2 fix-pass prep, from trims.json):
- Re-cut from the raw recording at Whisper word boundaries (0.01 s pads,
  atrim inside the filter chain, never silenceremove).
- Gaps: raw gap preserved at sentence / <short pause> boundaries,
  0.15 s at dropped-word junctions.
- No normalizer/loudnorm/gain change.
- atempo = 165/raw_wpm, clamped [0.85, 1.15].

Lines handled:
- line02: NEW recording line02_v3.wav (9 words, "One regular piece").
  atempo 1.15 (clamped; raw 127.9 wpm).
- line05: re-cut from raw line05.wav, dropping "at" + "once"
  (12 words). atempo recomputed from the new raw pace.
- line06: re-cut from raw line06.wav, dropping "little"
  (9 words). atempo recomputed from the new raw pace.
- line07: NEW recording line07_v3.wav (14 words, Bil's exact line).
  atempo 1.01 (raw 163.4 wpm).

Writes the new atempo115 wavs in place and prints a JSON summary
(word list, atempo, out duration, mean dB) for the timeline rebuild.
"""
import json
import subprocess
import sys
from pathlib import Path

SHORT = Path("/home/hatch/workspace/noir-and-waffle/shorts/06-swallow-gum")
NARR = SHORT / "narration"
ATEMPO = NARR / "atempo115"
TRIMS = json.load(open(ATEMPO / "trims.json"))
V3_WT = json.load(open(NARR / "v3_word_times_raw.json"))

TARGET_WPM = 165.0
CLAMP = (0.85, 1.15)
PAD = 0.01
DROP_GAP = 0.15


def clamp(x, lo, hi):
    return max(lo, min(hi, x))


def build_line(line_id, raw_wav, segments, gaps, atempo, out_wav):
    """Build one atempo115 wav from word segments.

    segments: list of [start, end] in the raw wav (already padded).
    gaps: list of silence seconds AFTER each segment (len == len(segments)-1
          plus a trailing entry ignored, matching trims.json shape).
    Returns the output duration in seconds.
    """
    # Build the ffmpeg filter: for each segment, atrim + asetpts, then
    # concat with silence gaps via adelay + amix (single amix, no sidechain).
    inputs = []
    filters = []
    # We use one input file, many atrim branches.
    n = len(segments)
    # Compute the output timeline: each segment placed after the previous
    # segment + its gap.
    starts = []
    t = 0.0
    for i, (s, e) in enumerate(segments):
        starts.append(t)
        t += (e - s)
        if i < len(gaps):
            t += gaps[i]
    out_dur = t
    # ffmpeg: atrim each segment, set pts, adelay to its start, amix.
    # atempo applied to the whole mix (single atempo after amix) so the
    # gaps scale with the speech, matching the v2 process (atempo on the
    # spliced line).
    parts = []
    for i, (s, e) in enumerate(segments):
        parts.append(
            f"[0:a]atrim={s:.3f}:{e:.3f},asetpts=PTS-STARTPTS,"
            f"adelay={int(starts[i]*1000)}:all=1[s{i}]"
        )
    mix = "".join(f"[s{i}]" for i in range(n))
    filt = ";".join(parts) + f";{mix}amix=inputs={n}:normalize=0,atempo={atempo:.4f},aresample=48000,pan=mono|c0=c0[aout]"
    cmd = [
        "ffmpeg", "-y", "-v", "error", "-i", str(raw_wav),
        "-filter_complex", filt, "-map", "[aout]",
        "-ac", "1", "-ar", "48000", str(out_wav),
    ]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(f"ffmpeg failed for {line_id}:\n{r.stderr}", file=sys.stderr)
        sys.exit(1)
    return out_dur / atempo


def mean_db(wav):
    r = subprocess.run(
        ["ffmpeg", "-i", str(wav), "-af", "volumedetect", "-vn", "-sn", "-dn",
         "-f", "null", "-"],
        capture_output=True, text=True)
    for line in r.stderr.splitlines():
        if "mean_volume" in line:
            return float(line.split("mean_volume:")[1].split("dB")[0].strip())
    return None


def word_segments_from_whisper(words):
    """words: list of {w, s, e} (Whisper). Returns padded segments + raw gaps."""
    segs = []
    gaps = []
    for i, w in enumerate(words):
        segs.append([max(0.0, round(w["s"] - PAD, 3)),
                     round(w["e"] + PAD, 3)])
        if i < len(words) - 1:
            gaps.append(round(max(0.0, words[i + 1]["s"] - w["e"]), 3))
    return segs, gaps


def main():
    summary = {}

    # ---- line02: new recording ----
    w02 = V3_WT["line02_v3"]
    # Merge nothing; words are already the 9 script words.
    segs02, gaps02 = word_segments_from_whisper(w02)
    raw_span02 = (w02[-1]["e"] + PAD) - (w02[0]["s"] - PAD)
    raw_wpm02 = 9 / (raw_span02 / 60)
    atempo02 = clamp(TARGET_WPM / raw_wpm02, *CLAMP)
    out02 = build_line("line02", NARR / "line02_v3.wav", segs02, gaps02,
                       atempo02, ATEMPO / "line02.wav")
    summary["line02"] = {
        "words": [w["w"] for w in w02], "atempo": round(atempo02, 3),
        "raw_wpm": round(raw_wpm02, 1), "out_s": round(out02, 3),
        "mean_dB": mean_db(ATEMPO / "line02.wav"),
        "note": "New TTS recording (v3), 9 words incl 'regular'.",
    }

    # ---- line07: new recording ----
    w07 = V3_WT["line07_v3"]
    # Whisper split "Sugar-free" into "Sugar" + "-free"; merge for the count.
    script_words07 = ["Real", "dogs", "are", "different.", "Sugar-free", "gum",
                      "with", "xylitol", "is", "an", "emergency.", "Call",
                      "a", "vet."]
    segs07, gaps07 = word_segments_from_whisper(w07)
    # Merge the Sugar/-free segments into one (they are contiguous).
    merged_segs, merged_gaps = [], []
    i = 0
    while i < len(segs07):
        if w07[i]["w"] == "Sugar" and i + 1 < len(segs07) and w07[i + 1]["w"] == "-free":
            merged_segs.append([segs07[i][0], segs07[i + 1][1]])
            i += 2
            if i < len(segs07):
                merged_gaps.append(gaps07[i - 1] if i - 1 < len(gaps07) else 0.0)
        else:
            merged_segs.append(segs07[i])
            if i < len(segs07) - 1:
                merged_gaps.append(gaps07[i])
            i += 1
    # gaps list must be len(segments)-1; fix up if the merge shifted it.
    merged_gaps = merged_gaps[: len(merged_segs) - 1]
    while len(merged_gaps) < len(merged_segs) - 1:
        merged_gaps.append(0.0)
    raw_span07 = (w07[-1]["e"] + PAD) - (w07[0]["s"] - PAD)
    raw_wpm07 = 14 / (raw_span07 / 60)
    atempo07 = clamp(TARGET_WPM / raw_wpm07, *CLAMP)
    out07 = build_line("line07", NARR / "line07_v3.wav", merged_segs,
                       merged_gaps, atempo07, ATEMPO / "line07.wav")
    summary["line07"] = {
        "words": script_words07, "atempo": round(atempo07, 3),
        "raw_wpm": round(raw_wpm07, 1), "out_s": round(out07, 3),
        "mean_dB": mean_db(ATEMPO / "line07.wav"),
        "note": "New TTS recording (v3), Bil's exact line, 14 words.",
    }

    # ---- line05: re-cut, drop "at" + "once" ----
    t05 = TRIMS["line05"]
    # v2 word order: A, lot, at, once, can, clump, and, block, your, gut,
    # Don't, make, a, habit. Drop indices 2, 3.
    words05 = ["A", "lot", "at", "once", "can", "clump", "and", "block",
               "your", "gut.", "Don't", "make", "a", "habit."]
    keep05 = [i for i, w in enumerate(words05) if w not in ("at", "once")]
    segs05 = [t05["segments"][i] for i in keep05]
    gaps05_raw = t05["gaps_s"]
    # Rebuild gaps: raw gap between kept neighbours, 0.15 at the drop junction.
    gaps05 = []
    for j in range(len(keep05) - 1):
        a, b = keep05[j], keep05[j + 1]
        if b == a + 1:
            gaps05.append(gaps05_raw[a])
        else:
            gaps05.append(DROP_GAP)
    # Raw pace of the kept words (sum of segment durs + gaps).
    raw_dur05 = sum(e - s for s, e in segs05) + sum(gaps05)
    raw_wpm05 = 12 / (raw_dur05 / 60)
    atempo05 = clamp(TARGET_WPM / raw_wpm05, *CLAMP)
    out05 = build_line("line05", NARR / "line05.wav", segs05, gaps05,
                       atempo05, ATEMPO / "line05.wav")
    summary["line05"] = {
        "words": [words05[i] for i in keep05], "atempo": round(atempo05, 3),
        "raw_wpm": round(raw_wpm05, 1), "out_s": round(out05, 3),
        "mean_dB": mean_db(ATEMPO / "line05.wav"),
        "note": "Re-cut from raw, dropped 'at once' (12 words).",
    }

    # ---- line06: re-cut, drop "little" ----
    t06 = TRIMS["line06"]
    words06 = ["Keep", "it", "from", "little", "kids.", "They", "swallow",
               "and", "ask", "later."]
    keep06 = [i for i, w in enumerate(words06) if w != "little"]
    segs06 = [t06["segments"][i] for i in keep06]
    gaps06_raw = t06["gaps_s"]
    gaps06 = []
    for j in range(len(keep06) - 1):
        a, b = keep06[j], keep06[j + 1]
        if b == a + 1:
            gaps06.append(gaps06_raw[a])
        else:
            gaps06.append(DROP_GAP)
    raw_dur06 = sum(e - s for s, e in segs06) + sum(gaps06)
    raw_wpm06 = 9 / (raw_dur06 / 60)
    atempo06 = clamp(TARGET_WPM / raw_wpm06, *CLAMP)
    out06 = build_line("line06", NARR / "line06.wav", segs06, gaps06,
                       atempo06, ATEMPO / "line06.wav")
    summary["line06"] = {
        "words": [words06[i] for i in keep06], "atempo": round(atempo06, 3),
        "raw_wpm": round(raw_wpm06, 1), "out_s": round(out06, 3),
        "mean_dB": mean_db(ATEMPO / "line06.wav"),
        "note": "Re-cut from raw, dropped 'little' (9 words).",
    }

    print(json.dumps(summary, indent=1))
    json.dump(summary, open(ATEMPO / "v3-recut-summary.json", "w"), indent=1)


if __name__ == "__main__":
    main()
