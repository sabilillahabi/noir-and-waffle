#!/usr/bin/env python3
"""Scan the FINAL mp4's audio in the inter-line gaps for leftover clicks.

Extracts the mp4 audio to mono 48k PCM, then for each gap (line end ->
next line start, from timeline.json + word-times.json) prints per-5ms
windows with peak above -45 dBFS, plus the gap's max peak. A clean gap
shows only the decaying tail of the last word's final fricative (if any)
and then silence; an isolated burst after the word is a leftover click.

Usage: final_gap_scan.py <short-dir>
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

SR = 48000
SHORT = Path(sys.argv[1]).resolve()
NARR = SHORT / "narration" / "atempo115"
MP4 = next((SHORT / "output-sm").glob("*.mp4"))
# the final is the STOPMOTION mp4, not video-only
cands = [p for p in (SHORT / "output-sm").glob("*.mp4") if "STOPMOTION" in p.name]
MP4 = cands[0]

timeline = json.loads((NARR / "timeline.json").read_text())
wt = json.loads((NARR / "word-times.json").read_text())
lines = timeline["lines"]

r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(MP4), "-ac", "1",
                    "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
x = np.frombuffer(r.stdout, dtype=np.float32)
dur = len(x) / SR
print(f"final: {MP4.name} dur={dur:.2f}s")


def peak_db(seg):
    return 20 * np.log10(max(float(np.max(np.abs(seg))), 1e-9))


def rms_db(seg):
    return 20 * np.log10(max(float(np.sqrt(np.mean(seg ** 2))), 1e-9))


gaps = []
for i, line in enumerate(lines):
    lid = line["id"]
    end = line["start"] + max(w["e"] for w in wt[lid]["words"])
    nxt = lines[i + 1]["start"] if i + 1 < len(lines) else timeline["video_total_s"]
    gaps.append((lid, end, nxt))

n_bad = 0
for lid, a, b in gaps:
    i0, i1 = int(a * SR), int(b * SR)
    win = int(0.005 * SR)
    hits = []
    maxp = -99.0
    for k in range((i1 - i0) // win):
        seg = x[i0 + k * win:i0 + (k + 1) * win]
        t = a + k * 0.005
        p = peak_db(seg)
        maxp = max(maxp, p)
        # ignore the first 50 ms (the word's own decay) and the boing tail
        if t >= a + 0.05 and p > -45:
            hits.append((round(t, 3), round(rms_db(seg), 1), round(p, 1)))
    flag = "CHECK" if hits else "clean"
    if hits:
        n_bad += 1
    print(f"after {lid:7s} gap {a:5.2f}-{b:5.2f}s maxpeak={maxp:6.1f} [{flag}] {hits[:8]}")
print(f"gaps with transients after +50ms: {n_bad}/{len(gaps)}")
