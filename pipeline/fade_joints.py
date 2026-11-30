"""Fade every narration splice joint + line edge (Short 03 v4 tool).
Works on Short 03's per-word format: joints come from word-times.json
(word k end -> word k+1 start), NOT from trims.json segments (the v3
script's joint path skipped this format entirely, which is why Bil
still heard hard cuts at the internal joints in v3).

Technique (same as the v3 script's numpy envelope, NOT chained ffmpeg
afades which cannot make a dip): per-sample gain envelope, fade-out
ending at each word end + fade-in starting at the next word start +
fades at the line edges. No adeclick (v3 lesson: adeclick eats
word-final fricatives), no trim, durations unchanged, timeline and
captions untouched.

Usage: python3 fade_joints.py <short-dir> [fade_ms] [line-id ...]
  fade_ms defaults to 12. Backs up the current line wavs to
  narration/atempo115_v3/ on first run (only the lines being faded).
"""
import json
import shutil
import sys
from pathlib import Path

import numpy as np
from scipy.io import wavfile

SHORT = Path(sys.argv[1])
FADE = float(sys.argv[2]) / 1000.0 if len(sys.argv) > 2 else 0.012
NARR = SHORT / "narration" / "atempo115"
BACKUP = SHORT / "narration" / "atempo115_v3"
BACKUP.mkdir(parents=True, exist_ok=True)

wt = json.load(open(NARR / "word-times.json"))
targets = sys.argv[3:] or sorted(wt.keys())

for lid in targets:
    if lid not in wt:
        print(f"skip {lid}: not in word-times.json")
        continue
    src = NARR / f"{lid}.wav"
    bak = BACKUP / f"{lid}.wav"
    if not bak.exists():
        shutil.copy2(src, bak)
    sr, x = wavfile.read(str(src))
    y = x.astype(np.float64)
    dur = len(y) / sr
    words = wt[lid]["words"]

    pts = [(0.0, 0.0), (FADE, 1.0)]
    for a, b in zip(words, words[1:]):
        we, ns = a["e"], b["s"]
        # Fade-out ramps over [we-FADE-3ms, we-3ms] and ENDS 3 ms BEFORE the
        # word end, so the +-2 ms window around the cut is pure silence
        # (a fade ending exactly at we leaves the word's own steep slope in
        # the last 2 ms, which the AAC mix scales back up to a 0.1+ jump).
        # The word loses only its last 3 ms of already-decaying tail.
        pts.append((max(FADE, we - FADE - 0.003), 1.0))
        pts.append((max(0.0, we - 0.003), 0.0))
        pts.append((ns, 0.0))
        pts.append((ns + FADE, 1.0))
    pts.append((max(FADE, dur - FADE), 1.0))
    pts.append((dur, 0.0))
    pts.sort()
    env_pts = [pts[0]]
    for p in pts[1:]:
        if p[0] - env_pts[-1][0] < 0.001:
            env_pts[-1] = p
        else:
            env_pts.append(p)
    times = np.arange(len(y)) / sr
    gain = np.interp(times, [p[0] for p in env_pts], [p[1] for p in env_pts])
    if y.ndim > 1:
        gain = gain[:, None]
    y = y * gain
    y = np.clip(np.round(y), -32768, 32767).astype(np.int16)
    wavfile.write(str(src), sr, y)
    print(f"{lid}: {len(words)-1} joints faded at {FADE*1000:.0f} ms, dur {dur:.3f}s (unchanged)")
print("done")
