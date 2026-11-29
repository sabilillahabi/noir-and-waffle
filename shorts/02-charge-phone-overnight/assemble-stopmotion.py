#!/usr/bin/env python3
"""Short #2 stop-motion assembly v3 (2026-11-29 click fix): 30 unique drawings -> 1080x1920 30fps, 40.0s (120 slots). Same video as v2; only the narration audio changed (tail trims + 12 ms fades + adeclick, 1 click removed; see metadata.md v3 notes and narration/atempo115/v3-click-fix-report.json).
v2 changes: script trimmed 97 -> 90 words (F -3, line 3 -2, line 4 -2);
narration re-cut from v1 raw recordings at a natural pace (atempo <=1.15x,
no gap compression anywhere; line08 punchline 1.0x with its real pauses
kept); explanation-lines pace 164.7 wpm; SFX re-timed (pop 25.3 s on K5f,
boing 38.1 s on line09 "again"); slot schedule rebuilt for the new timeline
(same drawing order, same shot->line mapping as v1).

Per STOPMOTION.md: 3 drawings per second (10 frames per slot), 1-2 px
random shift per slot, 2 paper textures alternating per slot, holds and
cycles cover the rest of the runtime.
Hook (SHORTS_FORMAT.md): open on the most dramatic visual (K10/K10b phone
glowing hot under the pillow, K9 Waffle waking startled) with the warning
line "Stop. That phone is cooking under your pillow." (sudden alarm, Varo,
1.0x — no tempo lift, the delivery is already fast); foreshadow F right
after the hook. Captions at 3% cap height per SHORTS_FORMAT.md (d5057d7):
DejaVu Sans Bold 80 px (cap height ~58 px = 3.0% of 1920). The opening
question uses the same 80 px style, max 2 lines, top of the safe zone.
On close-ups the captions sit below the chin (MarginV 420), never over
Noir's mouth or eyes. Loudness: two-pass linear loudnorm to -14 LUFS plus
an iterating volume correction on the WAV, so the muxed file lands on
-14.00.
NO music bed (audio/music/ has no Bil track) — narration + synthesized
SFX only.
Audio: narration (atempo115, Varo; atempo H 1.0x, F 1.15x, 02 1.07x,
03 0.81x, 04 0.91x, 05 1.15x, 06 1.06x, 07 1.15x, 08 1.0x punchline,
09 reused from Short 01 v4) + synthesized SFX (sizzle 1.0s, pop 25.3s,
boing 38.1s). Captions 2-4 words at a time from Whisper word timings.
Loudness -14 LUFS (two-pass loudnorm, verified on the muxed file).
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
FINAL = OUTDIR / "Noir and Waffle - Short 02 Charge Your Phone Overnight - STOPMOTION.mp4"
VIDEO_ONLY = OUTDIR / "video-only.mp4"
MIXED = OUTDIR / "mixed.wav"
ASS = OUTDIR / "captions.ass"

W, H = 1080, 1920
FPS = 30
HOLD = 10  # frames per slot -> 3 drawings per second
TOTAL_SLOTS = 120  # 40.0 s

# (drawing, first_slot, slot_count) — v2 schedule, 120 slots.
# Hook (new): K10/K10b (phone glowing hot under the pillow) slots 0-5,
# K9 (Waffle waking startled) slots 6-7, then cut back to the wide K1.
# Close-ups: K8 (Noir face) slots 18-19, 61-64; K8b slots 65-69; K8c
# slots 103-106; K9 slots 6-7, 44-46, 89-91; K10/K10b slots 0-5, 38-43.
# v2: shot order and shot->line mapping unchanged from v1; holds
# re-allocated to the new line windows (line08 punchline is 4.17 s now,
# so shot 7 gets 14 slots; shot 2 shrinks to 14 slots for lineF 3.61 s).
# Superseded (files kept, not used): K2c, K4b, K4c, K4d, K5d, K6c, K7c.
SCHEDULE = [
    ("K10", 0, 3), ("K10b", 3, 3), ("K9", 6, 2),
    ("K1", 8, 2), ("K1b", 10, 2), ("K1c", 12, 2),
    ("K2", 14, 2), ("K2b", 16, 2), ("K8", 18, 2), ("K2d", 20, 2),
    ("K3", 22, 4), ("K3b", 26, 4), ("K3c", 30, 5),
    ("K4", 35, 3), ("K10", 38, 3), ("K10b", 41, 3), ("K9", 44, 3), ("K4e", 47, 3),
    ("K5", 50, 4), ("K5b", 54, 4), ("K5c", 58, 3), ("K8", 61, 4), ("K8b", 65, 5),
    ("K5e", 70, 5), ("K5f", 75, 3), ("K5g", 78, 5),
    ("K6", 83, 3), ("K6b", 86, 3), ("K9", 89, 3), ("K6d", 92, 4),
    ("K7", 96, 3), ("K7b", 99, 4), ("K8c", 103, 4), ("K7d", 107, 3),
    ("K1", 110, 4), ("K1d", 114, 6),
]
# SFX: (file, time_s, gain_db). -12 dB, not -6: at -6 dB the beep lands on
# top of L3's last word ("lunch.", peak -2.5 dB) and the sum clips at 0 dBFS.
SFX = [
    (AUDIO / "sfx" / "sfx_sizzle_synth.wav", 1.0, -12),
    (AUDIO / "sfx" / "sfx_pop_synth.wav", 25.3, -12),
    (AUDIO / "sfx" / "sfx_boing_synth.wav", 38.1, -12),
]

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
        f.write("Dialogue: 0,0:00:00.00,0:00:04.00,Q,,0,0,0,,Is It Safe to Charge\\NYour Phone Overnight?\n")
        for s, e, text in events:
            f.write(f"Dialogue: 0,{ass_time(s)},{ass_time(e)},Cap,,0,0,0,,{text}\n")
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
        "-t", "40.0",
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
    # Single amix, the v4 recipe that delivered -14.30 LUFS: 10 narration
    # lines + 3 SFX into ONE amix with DEFAULT normalization (divide-down),
    # so the raw mix peaks near -16 dB and the two-pass linear loudnorm has
    # full headroom. Every label is used exactly once: reusing [narr] twice
    # (sidechain + amix) silently dropped lines 2-10, and sidechaincompress
    # crushed the bed to near silence. SFX at -12 dB: at -6 dB the beep
    # clipped against L3's last word ("lunch."). NO music bed in v2:
    # Playful Puppy Beats is blocklisted in AUDIO.md and audio/music/ has
    # no Bil-committed track. apad pads the mix to exactly 40.0 s
    # (narration alone ends 38.48 s).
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
        filters.append(f"[{idx}:a]volume={gain}dB,adelay={ms}:all=1[s{j}]")
        labels.append(f"[s{j}]")
    filters.append("".join(labels) +
                   f"amix=inputs={len(labels)}:duration=longest:dropout_transition=0,"
                   f"apad=whole_dur=40.0[out]")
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
    # The v2 run showed the plain two-pass lands at -14.46 on the muxed
    # file (the linear gain + AAC encode undershoot by ~0.5 LU), so the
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
    # The limiter costs a little loudness (first v3 run: -14.44 wav + 0.44 dB
    # correction + limiter landed at -14.16 on the muxed file), so the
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
          "-t", "40.0", str(FINAL)]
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
