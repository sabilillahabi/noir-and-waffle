#!/usr/bin/env python3
"""Rebuild Short 06 word-times.json + timeline.json for v3 (2026-11-30).

- Transcribes the 4 changed atempo115 lines (02, 05, 06, 07) with Whisper
  (small, en, word_timestamps) and builds their word-times entries from
  the script words + Whisper times (merging the known "Sugar/-free"
  split and normalising "a"/"the" article variance).
- Keeps the 6 unchanged lines' word-times as-is.
- Rebuilds timeline.json: line durations from the actual atempo115 file
  durations (ffprobe), 0.30 s inter-line gaps, hook starts at 0.5 s.
- Prints the new pace (lines 2-7) and the new video length estimate.
"""
import json
import subprocess
import sys
from pathlib import Path

import whisper

SHORT = Path("/home/hatch/workspace/noir-and-waffle/shorts/06-swallow-gum")
NARR = SHORT / "narration"
ATEMPO = NARR / "atempo115"

SCRIPT_WORDS = {
    "line02": ["Short", "answer?", "Yes.", "One", "regular", "piece",
               "usually", "passes", "through."],
    "line05": ["A", "lot", "can", "clump", "and", "block", "your", "gut.",
               "Don't", "make", "a", "habit."],
    "line06": ["Keep", "it", "from", "kids.", "They", "swallow", "and",
               "ask", "later."],
    "line07": ["Real", "dogs", "are", "different.", "Sugar-free", "gum",
               "with", "xylitol", "is", "an", "emergency.", "Call", "a",
               "vet."],
}

CHANGED = ["line02", "line05", "line06", "line07"]
ORDER = ["lineH", "lineF", "line02", "line03", "line04", "line05",
         "line06", "line07", "line08", "line09"]
GAP = 0.30
HOOK_START = 0.5


def file_dur(wav):
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(wav)],
        capture_output=True, text=True)
    return float(r.stdout.strip())


def main():
    wt = json.loads((ATEMPO / "word-times.json").read_text())
    model = whisper.load_model("small")

    for lid in CHANGED:
        r = model.transcribe(str(ATEMPO / f"{lid}.wav"), language="en",
                             word_timestamps=True, verbose=False)
        heard = []
        for seg in r["segments"]:
            for w in seg.get("words", []):
                heard.append({"w": w["word"].strip(),
                              "s": round(w["start"], 2),
                              "e": round(w["end"], 2)})
        # Merge the "Sugar" + "-free" split into "Sugar-free".
        merged = []
        i = 0
        while i < len(heard):
            if (heard[i]["w"] == "Sugar" and i + 1 < len(heard)
                    and heard[i + 1]["w"] == "-free"):
                merged.append({"w": "Sugar-free", "s": heard[i]["s"],
                               "e": heard[i + 1]["e"]})
                i += 2
            else:
                merged.append(heard[i])
                i += 1
        exp = SCRIPT_WORDS[lid]
        # Align: if the heard word count matches the script count, use the
        # script words with the heard times. Otherwise report and keep heard.
        if len(merged) == len(exp):
            words = [{"w": exp[j], "s": merged[j]["s"], "e": merged[j]["e"]}
                     for j in range(len(exp))]
            print(f"{lid}: {len(exp)} words, heard matches script count. "
                  f"heard={' '.join(x['w'] for x in merged)}")
        else:
            words = merged
            print(f"{lid}: WARNING heard {len(merged)} words vs script "
                  f"{len(exp)}. heard={' '.join(x['w'] for x in merged)}",
                  file=sys.stderr)
        wt[lid] = {"words": words}

    (ATEMPO / "word-times.json").write_text(json.dumps(wt, indent=1))

    # ---- timeline ----
    lines = []
    t = HOOK_START
    for lid in ORDER:
        d = file_dur(ATEMPO / f"{lid}.wav")
        lines.append({"id": lid, "start": round(t, 3), "dur": round(d, 3)})
        t += d + GAP
    narration_ends = round(lines[-1]["start"] + lines[-1]["dur"], 3)
    speech_total = round(sum(l["dur"] for l in lines), 3)
    # Pace on explanation lines 2-7 (words / speech time).
    exp_words = sum(len(SCRIPT_WORDS[l]) if l in SCRIPT_WORDS else
                    len(wt[l]["words"]) for l in
                    ["line02", "line03", "line04", "line05", "line06",
                     "line07"])
    exp_dur = sum(l["dur"] for l in lines if l["id"] in
                  ["line02", "line03", "line04", "line05", "line06",
                   "line07"])
    pace = round(exp_words / (exp_dur / 60), 1)
    total_words = 90
    tl = {
        "words": total_words,
        "lines": lines,
        "speech_total_s": speech_total,
        "pace_wpm": pace,
        "narration_ends_s": narration_ends,
        "note": ("REAL timeline v3 (review fix, 2026-11-30). line02 + line07 "
                 "re-recorded (new TTS, Varo, deadpan); line05 + line06 "
                 "re-cut from raw (dropped 'at once' / 'little'). 0.30 s "
                 "inter-line gaps. Pace %.1f wpm on explanation lines 2-7 "
                 "(%d words / %.2f s); punchline excluded. Video length "
                 "follows the narration (re-time slots from this timeline)."
                 % (pace, exp_words, exp_dur)),
    }
    (ATEMPO / "timeline.json").write_text(json.dumps(tl, indent=1))
    print(json.dumps(tl, indent=1))
    print(f"video estimate: narration ends {narration_ends} s; "
          f"with the v2 tail (1.46 s) -> ~{narration_ends + 1.46:.2f} s, "
          f"~{round((narration_ends + 1.46) * 3)} slots")


if __name__ == "__main__":
    main()
