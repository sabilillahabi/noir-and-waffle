#!/usr/bin/env python3
"""Whisper-verify the fixed narration lines against word-times.json.

Transcribes every atempo115 line wav (small model, en) and compares the
heard words with the expected word list, case-insensitive, punctuation
stripped. Prints MATCH / MISMATCH per line with the heard text, so a
real defect (missing/changed word) is distinguishable from a Whisper
mishear of one word (e.g. paw -> puddle's, Crepitus -> Crepidus).

Usage: verify_lines_whisper.py <short-dir>
"""
import json
import re
import sys
from pathlib import Path

import whisper

SHORT = Path(sys.argv[1]).resolve()
NARR = SHORT / "narration" / "atempo115"
wt = json.loads((NARR / "word-times.json").read_text())


def norm(s):
    return re.sub(r"[^a-z0-9']", "", s.lower())


model = whisper.load_model("small")
n_ok = 0
for lid in sorted(wt):
    exp = [norm(w["w"]) for w in wt[lid]["words"]]
    exp = [w for w in exp if w]
    r = model.transcribe(str(NARR / f"{lid}.wav"), language="en", fp16=False, verbose=False)
    heard = [norm(w) for w in r["text"].split()]
    heard = [w for w in heard if w]
    ok = heard == exp
    n_ok += ok
    print(f"{lid}: {'MATCH' if ok else 'MISMATCH'} heard={r['text'].strip()!r}")
    if not ok:
        print(f"   expected={' '.join(exp)}")
        print(f"   heard   ={' '.join(heard)}")
print(f"{n_ok}/{len(wt)} lines match exactly")
