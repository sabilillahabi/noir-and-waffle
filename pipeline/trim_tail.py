#!/usr/bin/env python3
"""Trim a leftover tail smack from one fixed narration line.

Takes the CURRENT atempo115 line wav (already faded + de-clicked by the
v3 fix), cuts it at <cut_s> (the dip between the last word's decay and
the smack), applies a 12 ms fade-out ending at the cut, and runs adeclick.
The pre-trim file is backed up to narration/atempo115_v3a/ first.

Usage: trim_tail.py <short-dir> <line-id> <cut_s>
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

SHORT = Path(sys.argv[1]).resolve()
LID = sys.argv[2]
CUT = float(sys.argv[3])
NARR = SHORT / "narration" / "atempo115"
BAK = SHORT / "narration" / "atempo115_v3a"
BAK.mkdir(parents=True, exist_ok=True)

src = NARR / f"{LID}.wav"
bak = BAK / f"{LID}.wav"
if not bak.exists():
    shutil.copy2(src, bak)
    print(f"backed up {LID}.wav -> atempo115_v3a/")

# atrim to the cut, 12 ms fade-out ending at the cut, then adeclick.
tmp = NARR / f"{LID}.tmp.wav"
r = subprocess.run([
    "ffmpeg", "-v", "error", "-y", "-i", str(src),
    "-af", f"atrim=0:{CUT},afade=t=out:st={CUT - 0.012:.3f}:d=0.012,adeclick",
    "-ac", "1", "-ar", "48000", str(tmp)], capture_output=True, text=True)
if r.returncode != 0:
    print("trim failed:", r.stderr[-500:], file=sys.stderr)
    sys.exit(1)
shutil.move(tmp, src)

# report the new duration
r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                    "-of", "csv=p=0", str(src)], capture_output=True, text=True)
print(f"{LID}: cut at {CUT:.3f}s -> new dur {float(r.stdout.strip()):.3f}s")
