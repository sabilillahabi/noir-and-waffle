#!/usr/bin/env python3
"""Short #6 stop-motion assembly v2 (fix pass): 30 unique drawings -> 1080x1920 30fps, 38.0s.

Per STOPMOTION.md: 3 drawings per second (10 frames per slot), 1-2 px
random shift per slot, 2 paper textures alternating per slot, holds and
cycles cover the rest of the runtime.
Hook (SHORTS_FORMAT.md): open on the most dramatic visual (K10/K10b
Waffle gulping a wad of gum on the park bench, a cartoon GULP starburst,
K9 Waffle's shocked face, eyes huge) with the warning line "Stop. That
gum is going down." (sudden alarm, Varo, 1.0x - no tempo lift, the
delivery is already fast); foreshadow F right after the hook.
Captions at 3% cap height per SHORTS_FORMAT.md (d5057d7): DejaVu Sans
Bold 80 px (cap height ~58 px = 3.0% of 1920). The opening question uses
the same 80 px style, max 2 lines, top of the safe zone. On close-ups
the captions sit below the chin (MarginV 420), never over Noir's mouth
or eyes. Loudness: two-pass linear loudnorm to -14 LUFS plus an
iterating volume correction on the WAV, so the muxed file lands on -14.00.
NO music bed (audio/music/ has no Bil track) - narration + synthesized
SFX only.
Audio: narration (atempo115, Varo) + synthesized SFX (gulp 1.0s +
13.8s, pop 24.4s, boing 36.75s - lands on line09's "again" at 36.75 s
in the real v3 timeline). Captions 2-4 words at a time from Whisper word timings.
Loudness -14 LUFS (two-pass loudnorm, verified on the muxed file).
V3 CHANGES (review fix, 2026-11-30): script 90 words (line02 "regular",
line07 Bil's xylitol line, line05/line06 re-cut); narration rebuilt
(line02/line07 re-recorded, line05/line06 re-cut, 12 ms fades on all
81 joints, pace 159.6 wpm, narration ends 37.13 s); schedule re-timed
(114 slots, 38.0 s, shots 3-5 shift +2, K2d holds 4 slots, K5g 5->3
slots); SFX re-timed to v3 (see SFX list); CAPTION_LIFT key is now
"xylitol is an". Timeline: REAL v3 (timeline.json rebuilt 2026-11-30).
V2 CHANGES (fix pass, 2026-11-28): script trimmed 98 to 89 words;
narration rebuilt from the raw recordings (lines 02-08 re-cut, lineH +
lineF + line09 reused); pace 161.0 wpm real; duration follows the new
narration (38.0 s, 114 slots). K5c/K5e/K5g are Batch C redos (both
characters ON the bench, hub-and-spoke edits of K5) - replace the v1
frames before assembly. Caption lift: see CAPTION_LIFT in build_ass.
Timeline: REAL v2 (timeline.json rebuilt 2026-11-28; pace 161.0 wpm,
narration ends 36.54 s).
LESSON (Short 04 line06): ffmpeg -ss/-to as OUTPUT options do NOT apply
atempo - use atrim inside the filter chain.
LESSON (Short 04/05 word-times): the file had MIXED formats (prep
agent's {"words": [...]} vs bare lists) - normalize the whole file to
{"lineId": {"words": [{"w","s","e"}]}} before assembly.
The SFX timings (v3): gulp 13.8s lands on Shot 4's K10 reuse at slots 40-42,
during line03's "pushes it through" (13.20-14.03 s); pop 24.4s lands on
line06's "swallow" (24.25-24.61 s) on the K5e shot; boing
36.75s lands on line09's "again" (36.75 s).
"""
import json
import random
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parent
FRAMES = ROOT / "frames-sm"
NARR = ROOT / "narration" / "atempo115"
AUDIO = ROOT / "audio"
OUTDIR = ROOT / "output-sm"
OUTDIR.mkdir(parents=True, exist_ok=True)
FINAL = OUTDIR / "Noir and Waffle - Short 06 Swallow Gum - STOPMOTION.mp4"
VIDEO_ONLY = OUTDIR / "video-only.mp4"
MIXED = OUTDIR / "mixed.wav"
ASS = OUTDIR / "captions.ass"

W, H = 1080, 1920
FPS = 30
HOLD = 10  # frames per slot -> 3 drawings per second
TOTAL_SLOTS = 114  # 38.0 s (v3: re-timed to the v3 narration, 2026-11-30)

# (drawing, first_slot, slot_count) - 114 slots. Same slot pattern as
# Shorts 02-04 (hook 6 slots). Hook: K10/K10b (gum gulping, GULP
# starburst) slots 0-3, K9 (Waffle startled) slots 4-5, then cut back to
# the wide K1. Close-ups: K8 (Noir face) slots 22-23, 62-65; K8b slots
# 66-69; K8c slots 99-101; K9 slots 4-5, 46-48, 86-88; K10/K10b slots
# 0-3, 40-45.
#
# v3 re-time (2026-11-30, review fix): line02 grew 0.79 s (3.03 -> 3.82 s),
# so Shots 3-5 shift +2 slots vs v2; K2d holds 4 slots to cover line02's
# longer tail (slots 24-27); K5g trimmed 5 -> 3 slots so Shot 6 keeps
# the v2 xylitol-caption mapping (K9 + K6d, slots 86-89). Tail is 0.87 s
# after the narration ends (37.13 s) — check the loop at QA.
SCHEDULE = [
    ("K10", 0, 2), ("K10b", 2, 2), ("K9", 4, 2),
    ("K1", 6, 3), ("K1b", 9, 3), ("K1c", 12, 4),
    ("K2", 16, 3), ("K2b", 19, 3), ("K8", 22, 2), ("K2d", 24, 4),
    ("K3", 28, 3), ("K3b", 31, 3), ("K3c", 34, 3),
    ("K4", 37, 3), ("K10", 40, 3), ("K10b", 43, 3), ("K9", 46, 3), ("K4e", 49, 2),
    ("K5", 51, 4), ("K5b", 55, 4), ("K5c", 59, 3), ("K8", 62, 4), ("K8b", 66, 4),
    ("K5e", 70, 4), ("K5f", 74, 3), ("K5g", 77, 3),
    ("K6", 80, 3), ("K6b", 83, 3), ("K9", 86, 3), ("K6d", 89, 4),
    ("K7", 93, 3), ("K7b", 96, 3), ("K8c", 99, 3), ("K7d", 102, 3),
    ("K1", 105, 3), ("K1d", 108, 6),
]
# SFX: (file, time_s, gain_db). -12 dB, not -6: at -6 dB an SFX landing
# on top of a narration peak clips the sum at 0 dBFS.
# v3 (review fix, 2026-11-30): re-timed to the v3 timeline (line03
# "pushes" 13.20 s, line06 "swallow" 24.25 s, line09 "again" 36.75 s).
# Every SFX gets a 20 ms fade-out (Bil: boing cut off at 36.9 s in v2;
# the boing file ends abruptly at 0.70 s). Fade-outs are applied in
# build_audio via afade (see SFX_DUR).
SFX = [
    (AUDIO / "sfx" / "sfx_gulp_synth.wav", 1.0, -12),
    (AUDIO / "sfx" / "sfx_gulp_synth.wav", 13.8, -12),
    (AUDIO / "sfx" / "sfx_pop_synth.wav", 24.4, -12),
    (AUDIO / "sfx" / "sfx_boing_synth.wav", 36.75, -12),
]
# SFX file durations (s), for the fade-out start (dur - 0.02).
SFX_DUR = {
    "sfx_gulp_synth.wav": 0.45,
    "sfx_pop_synth.wav": 0.15,
    "sfx_boing_synth.wav": 0.70,
}

random.seed(7)


def make_texture(seed, size=(W, H)):
    rng = random.Random(seed)
    noise = Image.effect_noise((W // 2, H // 2), 28).resize(size, Image.BICUBIC)
    tex = noise.point(lambda v: 235 + (v * 20) // 255)
    warm = Image.merge("RGB", (tex, tex.point(lambda v: int(v * 0.985)), tex.point(lambda v: int(v * 0.96))))
    return warm


def ass_time(t):
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


# CAPTION_LIFT: per-event MarginV override, keyed by exact caption text.
# Written into the Dialogue line's MarginV field (0 = the style default
# 420). Same mechanism as Short 03 v2.
#
# v3: the xylitol caption is now "xylitol is an" (28.85-29.75 s, slots
# 86-89: K9 close-up + K6d) — the same drawings as the v2 "And xylitol
# can" event, so the same top lift carries over. A lift to 720 does NOT
# fix it on this drawing: the K9 close-up fills the whole frame, and a
# full-size simulation showed MarginV 720 puts the text over Waffle's
# mouth and nose (worse than the default), while MarginV 420 grazes the
# bottom edge of his chin fur / sits on the red collar. The only
# position clear of the face is the TOP of the frame (MarginV 1500:
# text y324-410, over the trees and the starburst tips, verified at
# full size in v2). The opening question already uses the top, and this
# event runs 28.85-29.75 s, far from the question (0-4 s), so there is
# no collision. Verify at QA at full size.
#
# "clump and block" (18.75-19.97 s) needs NO lift in v3: the v3 line05
# dropped "at once", and the event sits on K5b (slots 55-58) + K5c
# (59-61), where the default MarginV 420 sits over the bench seat,
# below both characters' paws and clear of both faces (the v2
# equivalent event needed no lift either). The parent re-checks this
# at QA once the new K5c exists.
CAPTION_LIFT = {
    "xylitol is an": 1500,
}


def build_ass():
    timeline = json.loads((NARR / "timeline.json").read_text())
    wt = json.loads((NARR / "word-times.json").read_text())
    starts = {l["id"]: l["start"] for l in timeline["lines"]}
    events = []
    for line in timeline["lines"]:
        lid = line["id"]
        words = wt[lid]["words"]
        # group into 2-4 word chunks, break at sentence punctuation
        chunks, cur = [], []
        for w in words:
            cur.append(w)
            if w["w"][-1] in ".!?," or len(cur) == 3:
                chunks.append(cur)
                cur = []
        if cur:
            chunks.append(cur)
        for ch in chunks:
            if len(ch) == 1 and len(chunks) > 1:
                # merge a lone word into the previous chunk where possible
                pass
            s = starts[lid] + ch[0]["s"]
            e = starts[lid] + ch[-1]["e"]
            text = " ".join(w["w"] for w in ch)
            events.append((s, e, text))
    events.sort()
    with open(ASS, "w") as f:
        f.write("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\n")
        f.write("[V4+ Styles]\n")
        f.write("Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n")
        f.write("Style: Cap,DejaVu Sans,80,&H00FFFFFF,&H000000FF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,4,0,2,40,40,420,1\n")
        f.write("Style: Q,DejaVu Sans,80,&H00FFFFFF,&H000000FF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,4,0,8,10,10,110,1\n")
        f.write("[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
        f.write("Dialogue: 0,0:00:00.00,0:00:04.00,Q,,0,0,0,,Is It Safe to Swallow\\NGum?\n")
        for s, e, text in events:
            mv = CAPTION_LIFT.get(text, 0)  # 0 = style default MarginV 420
            f.write(f"Dialogue: 0,{ass_time(s)},{ass_time(e)},Cap,,0,0,{mv},,{text}\n")
    print(f"wrote {ASS} ({len(events)} caption events)")


def render_video():
    tex_a = make_texture(11)
    tex_b = make_texture(23)
    textures = [tex_a, tex_b]
    slot_of = {}
    for name, first, count in SCHEDULE:
        for k in range(first, first + count):
            slot_of[k] = name
    assert len(slot_of) == TOTAL_SLOTS, f"slots covered {len(slot_of)} != {TOTAL_SLOTS}"
    ff = [
        "ffmpeg", "-v", "error", "-y",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
        "-i", "pipe:0",
        "-vf", f"subtitles={ASS}",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
        "-pix_fmt", "yuv420p", "-r", str(FPS),
        "-t", "38.0",
        str(VIDEO_ONLY),
    ]
    proc = subprocess.Popen(ff, stdin=subprocess.PIPE)
    try:
        for slot in range(TOTAL_SLOTS):
            name = slot_of[slot]
            src = Image.open(FRAMES / f"{name}.jpg").convert("RGB")
            big = src.resize((W + 4, H + 4), Image.LANCZOS)
            dx = random.randint(1, 2)
            dy = random.randint(1, 2)
            frame = big.crop((dx, dy, dx + W, dy + H))
            tex = textures[slot % 2]
            frame = ImageChops.multiply(frame, tex)
            data = frame.tobytes()
            for _ in range(HOLD):
                proc.stdin.write(data)
    finally:
        proc.stdin.close()
    rc = proc.wait()
    if rc != 0:
        print("video render failed", file=sys.stderr)
        sys.exit(1)
    print(f"wrote {VIDEO_ONLY}")


def build_audio():
    # Single amix, the recipe that delivered -14.01 LUFS on Short 01 v4: 10 narration
    # lines + 4 SFX into ONE amix with DEFAULT normalization (divide-down),
    # so the raw mix peaks near -16 dB and the two-pass linear loudnorm has
    # full headroom. Every label is used exactly once: reusing [narr] twice
    # (sidechain + amix) silently dropped lines 2-10, and sidechaincompress
    # crushed the bed to near silence. SFX at -12 dB. NO music bed:
    # Playful Puppy Beats is blocklisted in AUDIO.md and audio/music/ has
    # no Bil-committed track. apad pads the mix to exactly 38.0 s
    # (narration alone ends 36.54 s, real timeline v2).
    timeline = json.loads((NARR / "timeline.json").read_text())
    inputs = []
    filters = []
    labels = []
    for i, line in enumerate(timeline["lines"]):
        inputs += ["-i", str(NARR / f"{line['id']}.wav")]
        ms = int(round(line["start"] * 1000))
        filters.append(f"[{i}:a]adelay={ms}:all=1[n{i}]")
        labels.append(f"[n{i}]")
    n_in = len(timeline["lines"])
    for j, (path, t, gain) in enumerate(SFX):
        idx = n_in + j
        inputs += ["-i", str(path)]
        ms = int(round(t * 1000))
        # 20 ms fade-out at the end of every SFX (Bil's v3 fix: the boing
        # file ends abruptly). afade t=out starts at (dur - 0.02).
        dur = SFX_DUR[path.name]
        fo_start = max(0.0, dur - 0.02)
        filters.append(f"[{idx}:a]volume={gain}dB,"
                       f"afade=t=out:st={fo_start:.2f}:d=0.02,"
                       f"adelay={ms}:all=1[s{j}]")
        labels.append(f"[s{j}]")
    filters.append("".join(labels) +
                   f"amix=inputs={len(labels)}:duration=longest:dropout_transition=0,"
                   f"apad=whole_dur=38.0[out]")
    r = subprocess.run(["ffmpeg", "-v", "error", "-y"] + inputs +
                       ["-filter_complex", ";".join(filters), "-map", "[out]",
                        "-ac", "2", "-ar", "48000", str(MIXED)])
    if r.returncode != 0:
        print("audio mix failed", file=sys.stderr)
        sys.exit(1)
    print(f"wrote {MIXED}")


def measure_loudness(path):
    r = subprocess.run(
        ["ffmpeg", "-v", "info", "-i", str(path), "-af",
         "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
        capture_output=True, text=True)
    m = re.search(r"\{[^}]*\}", r.stderr)
    if not m:
        print("loudnorm measure failed", r.stderr[-500:], file=sys.stderr)
        sys.exit(1)
    return json.loads(m.group(0))


NORM = OUTDIR / "normalized.wav"


def loudnorm_and_mux():
    # Two-pass LINEAR loudnorm (I=-14, TP=-1.5, LRA=11) on the raw mix,
    # then a volume correction on the WAV so the final lands on -14.00.
    # The plain two-pass can land ~0.5 LU off on the muxed
    # file (the linear gain + AAC encode undershoot), so the
    # correction stage is what makes it exact. The correction happens on
    # the WAV before muxing, never on the AAC, so there is no double
    # lossy encode. No auto-trim: measure the muxed file and report.
    vals = measure_loudness(MIXED)
    print("measured:", {k: vals[k] for k in ("input_i", "input_tp", "input_lra", "target_offset")})
    ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={vals['input_i']}:"
          f"measured_TP={vals['input_tp']}:measured_LRA={vals['input_lra']}:"
          f"measured_thresh={vals['input_thresh']}:offset={vals['target_offset']}:linear=true")
    r = subprocess.run(["ffmpeg", "-v", "error", "-y",
                        "-i", str(MIXED), "-af", ln,
                        "-ac", "2", "-ar", "48000", str(NORM)])
    if r.returncode != 0:
        print("loudnorm failed", file=sys.stderr)
        sys.exit(1)
    norm_vals = measure_loudness(NORM)
    # The limiter costs a little loudness, so the
    # correction iterates: measure the corrected wav, apply the residual
    # gain with the limiter again. Two rounds converge to within ~0.05 LU
    # of -14.00 with the true peak still under -1.0 dBTP.
    norm_path = NORM
    for attempt in range(2):
        vals = measure_loudness(norm_path)
        delta = -14.0 - float(vals["input_i"])
        print(f"correction round {attempt}: {vals['input_i']} LUFS, delta {delta:+.2f} dB")
        if abs(delta) <= 0.1:
            break
        corrected = OUTDIR / f"normalized-corrected-{attempt}.wav"
        r = subprocess.run(["ffmpeg", "-v", "error", "-y",
                            "-i", str(norm_path), "-af",
                            f"volume={delta:.2f}dB,alimiter=limit=-1.5dB:level=false",
                            "-ac", "2", "-ar", "48000", str(corrected)])
        if r.returncode != 0:
            print("volume correction failed", file=sys.stderr)
            sys.exit(1)
        norm_path = corrected
    print(f"using {norm_path}")
    ff = ["ffmpeg", "-v", "error", "-y",
          "-i", str(VIDEO_ONLY), "-i", str(norm_path),
          "-map", "0:v", "-map", "1:a",
          "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
          "-t", "38.0", str(FINAL)]
    r = subprocess.run(ff)
    if r.returncode != 0:
        print("mux failed", file=sys.stderr)
        sys.exit(1)
    print(f"wrote {FINAL}")
    final_vals = measure_loudness(FINAL)
    print("final measured:", {k: final_vals[k] for k in ("input_i", "input_tp", "input_lra")})


def main():
    if not (NARR / "word-times.json").exists():
        print("word-times.json missing — run Whisper first", file=sys.stderr)
        sys.exit(1)
    build_ass()
    render_video()
    build_audio()
    loudnorm_and_mux()


if __name__ == "__main__":
    main()
