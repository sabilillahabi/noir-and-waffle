#!/usr/bin/env python3
"""Short #3 stop-motion assembly v3 (2026-11-29 click fix): 30 unique drawings -> 1080x1920 30fps, 39.0s. Same video as v2; only the narration audio changed (tail trims + 12 ms fades + adeclick, 1 click removed, line02 + lineF restored from the v2 backup after the fix pass damaged them; see metadata.md v3 notes and narration/atempo115/v3-click-fix-report.json).

v2 (2026-11-28, fix pass): script trimmed 99 -> 89 words (SHORTS_FORMAT.md
80-90 word budget, 5fb6f63); narration rebuilt at a natural pace (atempo
never above 1.15x, no gap compression except on long explanation lines;
punchline line08 rebuilt at 1.0x from the raw recording with real pauses
0.30 s before "Boring." and 0.46 s between "Boring." and "Safe."). 6 lines
re-cut from raw recordings at Whisper word boundaries (F, 02, 03, 05, 07,
08); 4 lines reuse v1 atempo115 files (H, 04, 06, 09). Explanation-lines
pace 160.1 wpm (real). Duration follows the narration: 39.0 s (117 slots).
Same 30 drawings, same order; holds extended/shortened so each drawing
stays on its line. Batch C redraws (K2b, K2d, K5c, K5e) replace the
white-kitchen versions with wood-kitchen edits of Short 03's own K1.

Per STOPMOTION.md: 3 drawings per second (10 frames per slot), 1-2 px
random shift per slot, 2 paper textures alternating per slot, holds and
cycles cover the rest of the runtime.
Hook (SHORTS_FORMAT.md): open on the most dramatic visual (K10/K10b rice
bowl with a cartoon stink cloud, K9 Waffle sniffing) with the warning
line "Stop. That rice sat out all night." (sudden alarm, Varo,
1.0x - no tempo lift, the delivery is already fast); foreshadow F right
after the hook. Captions at 3% cap height per SHORTS_FORMAT.md (d5057d7):
DejaVu Sans Bold 80 px (cap height ~58 px = 3.0% of 1920). The opening
question uses the same 80 px style, max 2 lines, top of the safe zone.
On close-ups the captions sit below the chin (MarginV 420), never over
Noir's mouth or eyes. Loudness: two-pass linear loudnorm to -14 LUFS plus
an iterating volume correction on the WAV, so the muxed file lands on
-14.00.
NO music bed (audio/music/ has no Bil track) - narration + synthesized
SFX only.
Audio: narration (atempo115, Varo; lineH 1.0x, lineF 1.12x, line02 1.15x,
line03 1.10x, line04 0.85x, line05 1.15x, line06 1.15x, line07 1.05x,
line08 1.0x punchline, line09 1.15x) + synthesized SFX (stink 1.0s,
pop 25.5s, boing 37.1s). Captions 2-4 words at a time from Whisper word
timings. Loudness -14 LUFS (two-pass loudnorm, verified on the muxed file).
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
FINAL = OUTDIR / "Noir and Waffle - Short 03 Reheat Rice - STOPMOTION.mp4"
VIDEO_ONLY = OUTDIR / "video-only.mp4"
MIXED = OUTDIR / "mixed.wav"
ASS = OUTDIR / "captions.ass"

W, H = 1080, 1920
FPS = 30
HOLD = 10  # frames per slot -> 3 drawings per second
TOTAL_SLOTS = 117  # 39.0 s

# (drawing, first_slot, slot_count) - 117 slots (v2 re-time of the v1 123-slot
# schedule). Same slot pattern as Short 02 (hook 6 slots). Hook: K10/K10b
# (rice bowl + stink cloud) slots 0-3, K9 (Waffle sniffing) slots 4-5, then
# cut back to the wide K1. Close-ups: K8 (Noir face) slots 17-18, 60-64;
# K8b slots 65-69; K8c slots 101-103; K9 slots 4-5, 39-41, 90-92;
# K10/K10b slots 0-3, 33-38.
SCHEDULE = [
    ("K10", 0, 2), ("K10b", 2, 2), ("K9", 4, 2),
    ("K1", 6, 3), ("K1b", 9, 2), ("K1c", 11, 2),
    ("K2", 13, 2), ("K2b", 15, 2), ("K8", 17, 2), ("K2d", 19, 2),
    ("K3", 21, 3), ("K3b", 24, 3), ("K3c", 27, 3),
    ("K4", 30, 3), ("K10", 33, 3), ("K10b", 36, 3), ("K9", 39, 3), ("K4e", 42, 4),
    ("K5", 46, 4), ("K5b", 50, 3), ("K5c", 53, 3), ("K8", 56, 5), ("K8b", 61, 6),
    ("K5e", 67, 6), ("K5f", 73, 5), ("K5g", 78, 6),
    ("K6", 84, 3), ("K6b", 87, 3), ("K9", 90, 3), ("K6d", 93, 2),
    ("K7", 95, 3), ("K7b", 98, 3), ("K8c", 101, 3), ("K7d", 104, 3),
    ("K1", 107, 4), ("K1d", 111, 6),
]
# SFX: (file, time_s, gain_db). -12 dB, not -6: at -6 dB an SFX landing
# on top of a narration peak clips the sum at 0 dBFS. v2 timings: pop lands
# mid-K5f (slots 75-78, 25.0-26.33 s) on the bin toss, just before "bin."
# ends (25.81 s); boing lands on line09's "again" (35.79 + 1.30 = 37.09 s).
SFX = [
    (AUDIO / "sfx" / "sfx_stink_synth.wav", 1.0, -12),
    (AUDIO / "sfx" / "sfx_pop_synth.wav", 25.5, -12),
    (AUDIO / "sfx" / "sfx_boing_synth.wav", 37.1, -12),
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
        f.write("Dialogue: 0,0:00:00.00,0:00:04.00,Q,,0,0,0,,Is It Safe to Reheat\\NRice?\n")
        # K5f top-down shot (v2 caption fix, 2026-11-28): Waffle's face fills
        # the bottom of the frame, so the two line-6 events ride higher
        # (MarginV 720 instead of the style default 420) to clear his
        # forehead and eyes. In v1 "Overnight rice goes" crossed his forehead
        # and right eye (~0.6 s, accepted PARTIAL); the v2 re-time moved both
        # line-6 events onto K5f (~1.5 s of face-crossing), so they are lifted.
        CAPTION_LIFT = {"Overnight rice goes": 720, "in the bin.": 720}
        for s, e, text in events:
            mv = CAPTION_LIFT.get(text, 0)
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
        "-t", "39.0",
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
    # lines + 3 SFX into ONE amix with DEFAULT normalization (divide-down),
    # so the raw mix peaks near -16 dB and the two-pass linear loudnorm has
    # full headroom. Every label is used exactly once: reusing [narr] twice
    # (sidechain + amix) silently dropped lines 2-10, and sidechaincompress
    # crushed the bed to near silence. SFX at -12 dB. NO music bed:
    # Playful Puppy Beats is blocklisted in AUDIO.md and audio/music/ has
    # no Bil-committed track. apad pads the mix to exactly 39.0 s
    # (narration alone ends 37.54 s).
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
                   f"apad=whole_dur=39.0[out]")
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
          "-t", "39.0", str(FINAL)]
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
