"""Measure internal splice joints in a Short's narration lines.
For every word boundary inside a line (from word-times.json), report:
  - RMS in the 20 ms before the word end and in the gap
  - the largest sample-to-sample jump at the word end (discontinuity)
  - the largest sample-to-sample jump at the next word start
A hard cut shows as a big jump where the waveform is cut mid-sound
into silence, or a loud onset out of silence. Jumps > 0.05 are flagged.
Usage: python3 measure_joints.py <short-dir> [line-id ...]
"""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.io import wavfile

SHORT = Path(sys.argv[1])
NARR = SHORT / "narration" / "atempo115"
wt = json.load(open(NARR / "word-times.json"))
tl = json.load(open(NARR / "timeline.json"))
starts = {ln["id"]: ln["start"] for ln in tl["lines"]}

targets = sys.argv[2:] or sorted(wt.keys())
for lid in targets:
    if lid not in wt:
        continue
    sr, x = wavfile.read(str(NARR / f"{lid}.wav"))
    x = x.astype(np.float64) / 32768.0
    words = wt[lid]["words"]
    print(f"== {lid} (sr {sr}, {len(x)/sr:.3f}s, mix start {starts.get(lid, '?')})")
    for a, b in zip(words, words[1:]):
        we, ns = a["e"], b["s"]
        gap_ms = (ns - we) * 1000
        i0 = max(0, int((we - 0.020) * sr))
        i1 = int(we * sr)
        seg = x[i0:i1]
        rms_before = np.sqrt(np.mean(seg ** 2)) if len(seg) else 0.0
        j0 = max(0, int((we - 0.002) * sr))
        j1 = min(len(x) - 1, int((we + 0.002) * sr))
        jump_end = np.max(np.abs(np.diff(x[j0:j1]))) if j1 > j0 + 1 else 0.0
        k0 = max(0, int((ns - 0.002) * sr))
        k1 = min(len(x) - 1, int((ns + 0.002) * sr))
        jump_start = np.max(np.abs(np.diff(x[k0:k1]))) if k1 > k0 + 1 else 0.0
        g0 = int(((we + ns) / 2 - 0.01) * sr)
        g1 = int(((we + ns) / 2 + 0.01) * sr)
        gseg = x[max(0, g0):g1]
        rms_gap = np.sqrt(np.mean(gseg ** 2)) if len(gseg) else 0.0
        flag = ""
        if jump_end > 0.05 or jump_start > 0.05:
            flag = "  <-- HARD"
        print(f"  {a['w']}->{b['w']}: end {we:.3f} start {ns:.3f} gap {gap_ms:5.0f}ms "
              f"rms_before {20*np.log10(rms_before+1e-9):6.1f}dB rms_gap {20*np.log10(rms_gap+1e-9):6.1f}dB "
              f"jump_end {jump_end:.3f} jump_start {jump_start:.3f} mix_t {starts.get(lid,0)+we:.2f}{flag}")
