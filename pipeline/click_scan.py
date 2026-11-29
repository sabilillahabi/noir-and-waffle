#!/usr/bin/env python3
"""Scan re-cut narration line tails for lip-smack/click transients.

For each line in narration/atempo115/:
  - last word end from word-times.json
  - tail = audio after the last word ends
  - per-5ms broadband RMS + high-frequency (first-difference) RMS in the tail
  - flags any 5ms window after last_word_end + 50 ms with RMS above -45 dBFS
    (an isolated transient sitting alone before silence = the "tep" pop)
With --mix, also scans output-sm/mixed.wav around each line end in the
final mix (absolute time = line start + last word end).

Usage: click_scan.py <short_dir> [--mix]
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

SR = 48000


def decode(path):
    """Decode any audio file to float32 mono at 48k via ffmpeg."""
    r = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(SR),
         "-f", "f32le", "-"],
        capture_output=True)
    if r.returncode != 0:
        raise RuntimeError(f"decode failed for {path}: {r.stderr.decode()[-300:]}")
    return np.frombuffer(r.stdout, dtype=np.float32)


def dbfs_peak(seg):
    return 20 * np.log10(max(float(np.max(np.abs(seg))), 1e-9))


def dbfs_rms(seg):
    return 20 * np.log10(max(float(np.sqrt(np.mean(seg ** 2))), 1e-9))


def scan_tail(x, t_end, label):
    """Scan the tail of one line wav. Returns a dict of findings."""
    n = len(x)
    dur = n / SR
    i_end = int(round(t_end * SR))
    tail = x[i_end:]
    tail_s = len(tail) / SR
    win = int(0.005 * SR)  # 5 ms windows
    nwin = len(tail) // win
    worst = None
    hits = []
    for k in range(nwin):
        seg = tail[k * win:(k + 1) * win]
        t0 = t_end + k * 0.005
        rms = dbfs_rms(seg)
        hf = dbfs_rms(np.diff(seg)) if len(seg) > 1 else -99.0
        peak = dbfs_peak(seg)
        if worst is None or peak > worst[2]:
            worst = (t0, rms, peak, hf)
        # isolated transient: after last word + 50 ms, audible energy
        if t0 >= t_end + 0.05 and rms > -45:
            hits.append((round(t0, 3), round(rms, 1), round(peak, 1), round(hf, 1)))
    return {
        "label": label,
        "dur_s": round(dur, 3),
        "last_word_end_s": round(t_end, 3),
        "tail_s": round(tail_s, 3),
        "tail_peak_dbfs": round(dbfs_peak(tail), 1) if len(tail) else -99.0,
        "tail_peak_at_s": round(t_end + (int(np.argmax(np.abs(tail))) / SR), 3) if len(tail) else None,
        "worst_5ms": (round(worst[0], 3), round(worst[1], 1), round(worst[2], 1), round(worst[3], 1)) if worst else None,
        "hits_after_50ms": hits,
    }


def main():
    short_dir = Path(sys.argv[1])
    do_mix = "--mix" in sys.argv
    narr = short_dir / "narration" / "atempo115"
    timeline = json.loads((narr / "timeline.json").read_text())
    wt = json.loads((narr / "word-times.json").read_text())
    starts = {l["id"]: l["start"] for l in timeline["lines"]}

    print(f"== line tails ({short_dir.name}) ==")
    n_click_lines = 0
    for line in timeline["lines"]:
        lid = line["id"]
        words = wt[lid]["words"]
        t_end = max(w["e"] for w in words)
        x = decode(narr / f"{lid}.wav")
        r = scan_tail(x, t_end, lid)
        flag = "CLICK" if r["hits_after_50ms"] else "clean"
        if r["hits_after_50ms"]:
            n_click_lines += 1
        print(f"{lid:7s} dur={r['dur_s']:5.2f}s last_word_end={r['last_word_end_s']:5.2f}s "
              f"tail={r['tail_s']:5.2f}s tail_peak={r['tail_peak_dbfs']:6.1f}dBFS @{r['tail_peak_at_s']}s "
              f"[{flag}] hits={r['hits_after_50ms']}")
    print(f"lines with tail clicks: {n_click_lines}/{len(timeline['lines'])}")

    if do_mix:
        mix_path = short_dir / "output-sm" / "mixed.wav"
        if not mix_path.exists():
            print("no mixed.wav found, skipping mix scan")
            return
        mix = decode(mix_path)
        print(f"\n== final mix scan around line ends ({mix_path.name}) ==")
        for line in timeline["lines"]:
            lid = line["id"]
            t_end = max(w["e"] for w in wt[lid]["words"])
            abs_end = starts[lid] + t_end
            # window: 0.1 s before to 0.5 s after the last word ends
            a = int(round(max(0, abs_end - 0.1) * SR))
            b = int(round(min(len(mix) / SR, abs_end + 0.5) * SR))
            seg = mix[a:b]
            t0 = a / SR
            win = int(0.010 * SR)
            hits = []
            for k in range(len(seg) // win):
                s2 = seg[k * win:(k + 1) * win]
                tt = t0 + k * 0.01
                rms = dbfs_rms(s2)
                if tt >= abs_end + 0.05 and rms > -45:
                    hits.append((round(tt, 2), round(rms, 1)))
            print(f"{lid:7s} abs_end={abs_end:5.2f}s hits_after_50ms={hits}")


if __name__ == "__main__":
    main()
