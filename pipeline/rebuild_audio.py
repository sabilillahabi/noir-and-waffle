#!/usr/bin/env python3
"""Rebuild a Short's audio only: mix + loudnorm + mux with the existing
video-only.mp4. Skips the video render (drawings unchanged) and the
captions build (word-times + line starts unchanged). Used for the v3
click fix, where only the narration line wavs changed.

Usage: rebuild_audio.py <short-dir>
Requires output-sm/video-only.mp4 to exist (from the v2 build).
"""
import importlib.util
import sys
from pathlib import Path

SHORT = Path(sys.argv[1]).resolve()
VIDEO_ONLY = SHORT / "output-sm" / "video-only.mp4"
if not VIDEO_ONLY.exists():
    print(f"video-only.mp4 missing in {SHORT / 'output-sm'} — run the full assemble script first", file=sys.stderr)
    sys.exit(1)

spec = importlib.util.spec_from_file_location("asm", SHORT / "assemble-stopmotion.py")
asm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(asm)
asm.build_audio()
asm.loudnorm_and_mux()
print("audio rebuild done")
