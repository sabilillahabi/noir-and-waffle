"""Scan EVERY silence boundary in a Short's final mix for hard cuts.
Decodes the final MP4's audio, maps each line's word-times through
timeline.json to mix times, and for every inter-word gap reports the
largest sample-to-sample jump at the word end and at the next word
start, plus the peak level inside the gap (an isolated transient after
a word = a click). Jumps > 0.05 or gap peaks > -45 dBFS are flagged.
Usage: python3 scan_mix_boundaries.py <short-dir> [mp4-path]
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from scipy.io import wavfile

SHORT = Path(sys.argv[1])
MP4 = Path(sys.argv[2]) if len(sys.argv) > 2 else None
if MP4 is None:
    mp4s = sorted((SHORT / "output-sm").glob("*.mp4"))
    mp4s = [p for p in mp4s if p.name != "video-only.mp4"]
    MP4 = mp4s[0]
NARR = SHORT / "narration" / "atempo115"
wt = json.load(open(NARR / "word-times.json"))
tl = json.load(open(NARR / "timeline.json"))
starts = {ln["id"]: ln["start"] for ln in tl["lines"]}

with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tf:
    tmp = tf.name
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(MP4), "-ac", "1",
                "-ar", "48000", tmp], check=True)
sr, x = wavfile.read(tmp)
x = x.astype(np.float64) / 32768.0
Path(tmp).unlink()
print(f"mix {MP4.name}: {len(x)/sr:.2f}s, sr {sr}")

n_hard = 0
for lid in sorted(wt.keys()):
    if lid not in starts:
        continue
    base = starts[lid]
    words = wt[lid]["words"]
    for a, b in zip(words, words[1:]):
        we, ns = base + a["e"], base + b["s"]
        j0 = max(0, int((we - 0.002) * sr))
        j1 = min(len(x) - 1, int((we + 0.002) * sr))
        jump_end = np.max(np.abs(np.diff(x[j0:j1]))) if j1 > j0 + 1 else 0.0
        k0 = max(0, int((ns - 0.002) * sr))
        k1 = min(len(x) - 1, int((ns + 0.002) * sr))
        jump_start = np.max(np.abs(np.diff(x[k0:k1]))) if k1 > k0 + 1 else 0.0
        # peak inside the gap (isolated transient = click)
        g0 = int(we * sr)
        g1 = int(ns * sr)
        gap_peak = np.max(np.abs(x[g0:g1])) if g1 > g0 else 0.0
        gap_db = 20 * np.log10(gap_peak + 1e-9)
        flag = ""
        if jump_end > 0.05 or jump_start > 0.05 or (g1 - g0 > int(0.05 * sr) and gap_db > -45):
            flag = "  <-- HARD"
            n_hard += 1
        if flag:
            print(f"  {lid} {a['w']}->{b['w']}: mix {we:.2f} jump_end {jump_end:.3f} "
                  f"jump_start {jump_start:.3f} gap_peak {gap_db:.1f}dB{flag}")
print(f"{n_hard} hard boundaries in the final mix")
