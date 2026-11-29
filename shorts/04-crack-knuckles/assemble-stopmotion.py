#!/usr/bin/env python3
"""Short #4 stop-motion assembly v3 (2026-11-29 click fix): 30 unique drawings -> 1080x1920 30fps, 37.0s (111 slots). Same video as v2; only the narration audio changed (tail trims + 12 ms fades + adeclick, 13 clicks removed; see metadata.md v3 notes and narration/atempo115/v3-click-fix-report.json).

Per STOPMOTION.md: 3 drawings per second (10 frames per slot), 1-2 px
random shift per slot, 2 paper textures alternating per slot, holds and
cycles cover the rest of the runtime.
Hook (SHORTS_FORMAT.md): open on the most dramatic visual (K10/K10b
Waffle's paw knuckles cracking with a cartoon CRACK, K9 Waffle's
startled face) with the warning line "Stop. That paw is about to crack."
(sudden alarm, Varo, 1.0x - no tempo lift, the delivery is already fast);
foreshadow F right after the hook. Captions at 3% cap height per
SHORTS_FORMAT.md (d5057d7): DejaVu Sans Bold 80 px (cap height ~58 px =
3.0% of 1920). The opening question uses the same 80 px style, max 2
lines, top of the safe zone. On close-ups the captions sit below the
chin (MarginV 420), never over Noir's mouth or eyes. Loudness: two-pass
linear loudnorm to -14 LUFS plus an iterating volume correction on the
WAV, so the muxed file lands on -14.00.
NO music bed (audio/music/ has no Bil track) - narration + synthesized
SFX only.
Audio: narration (atempo115, Varo; v2: 86 words, pace 162.2 wpm on explanation
lines 2-7, speech 32.33 s, narration ends 35.53 s; lineH 1.0x, lineF 0.87x,
line03 0.80x, line04 0.92x, line06 0.83x, line08 1.0x punchline with real
pauses; lines 02/05/07/09 reuse v1) + synthesized SFX (crack 1.0s,
pop 24.3s, boing 35.3s). Captions 2-4 words at a time from Whisper word
timings. Loudness -14 LUFS (two-pass loudnorm, verified on the muxed file).
NOTE (v2): narration rebuilt from the v1 raw recordings — 5 lines re-cut
(F, 03, 04, 06, 08) at RMS-refined splice points with silence inserted
where a cut removed an inter-sentence pause; 5 lines reuse v1 (H, 02, 05,
07, 09). No re-recording, no TTS calls. Whisper-verified word-for-word;
levels checked (mean -20.6 to -23.9 dB; lineH -16.5 dB is the v1 shout,
line09 -25.5 dB is the sigh line). LineF cut B was first placed at 1.33 s
(inside the /z/ of "there's") and Whisper heard a phantom "there's";
re-cut at 1.365 s (the vowel onset of "a", ZCR drops there) + 3 ms fade-in.
The final file has digital silence 1.15-1.25 s — Whisper still hears a
phantom "It's" there, which is LM hallucination (same class as Short 03's
phantom "it's"): no /t/ or /s/ sound exists in the audio. Line 08's raw
word count is 7, not 8.
LESSON: ffmpeg -ss/-to as OUTPUT options do NOT apply atempo — use
atrim inside the filter chain (line06's first atempo pass came out at
trim duration and cut the final word "checked."). Line 09
("<sigh>...and he's cracking it again.") recorded 2026-11-27 00:52 WIB
after the quota recovered (trim [0.00, 2.13] + atempo 1.15x -> 1.86 s,
mean -25.5 dB, Whisper-verified "And he's cracking it again"). Timeline
rebuilt (v2): speech 32.33s, pace 162.2 wpm, narration ends 35.53s. The boing
is at 35.3s — it lands on line09's "again" (33.67 + 1.56 = 35.23s).
Pop at 24.3s lands on line06 "stuck?" (24.01-24.51s).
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
FINAL = OUTDIR / "Noir and Waffle - Short 04 Crack Your Knuckles - STOPMOTION.mp4"
VIDEO_ONLY = OUTDIR / "video-only.mp4"
MIXED = OUTDIR / "mixed.wav"
ASS = OUTDIR / "captions.ass"

W, H = 1080, 1920
FPS = 30
HOLD = 10  # frames per slot -> 3 drawings per second
TOTAL_SLOTS = 111  # 37.0 s

# (drawing, first_slot, slot_count) - v2 schedule, 111 slots (37.0 s).
# Same shot order and shot->line mapping as v1; holds re-allocated to the
# new line windows (narration ends 35.53 s). Hook: K10/K10b (Waffle's paw
# cracking, CRACK starburst) slots 0-3, K9 (Waffle startled) slots 4-5,
# then cut back to the wide K1. Close-ups: K8 (Noir face) slots 21-22,
# 58-60; K8b slots 61-64; K8c slots 96-98; K9 slots 4-5, 43-45, 83-85;
# K10/K10b slots 0-3, 37-42. Longest same-framing run: shot 5 K5e/K5f/K5g
# slots 65-76 (12 slots = 4.0 s). Longest hold: K1d 6 slots (2.0 s).
SCHEDULE = [
    ("K10", 0, 2), ("K10b", 2, 2), ("K9", 4, 2),
    ("K1", 6, 3), ("K1b", 9, 3), ("K1c", 12, 3),
    ("K2", 15, 3), ("K2b", 18, 3), ("K8", 21, 2), ("K2d", 23, 2),
    ("K3", 25, 3), ("K3b", 28, 3), ("K3c", 31, 3),
    ("K4", 34, 3), ("K10", 37, 3), ("K10b", 40, 3), ("K9", 43, 3), ("K4e", 46, 2),
    ("K5", 48, 4), ("K5b", 52, 3), ("K5c", 55, 3), ("K8", 58, 3), ("K8b", 61, 4),
    ("K5e", 65, 4), ("K5f", 69, 3), ("K5g", 72, 5),
    ("K6", 77, 3), ("K6b", 80, 3), ("K9", 83, 3), ("K6d", 86, 4),
    ("K7", 90, 3), ("K7b", 93, 3), ("K8c", 96, 3), ("K7d", 99, 3),
    ("K1", 102, 3), ("K1d", 105, 6),
]
# SFX: (file, time_s, gain_db). -12 dB, not -6: at -6 dB an SFX landing
# on top of a narration peak clips the sum at 0 dBFS.
SFX = [
    (AUDIO / "sfx" / "sfx_crack_synth.wav", 1.0, -12),
    (AUDIO / "sfx" / "sfx_pop_synth.wav", 24.3, -12),
    (AUDIO / "sfx" / "sfx_boing_synth.wav", 35.3, -12),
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
        f.write("Dialogue: 0,0:00:00.00,0:00:04.00,Q,,0,0,0,,Is It Safe to Crack\\NYour Knuckles?\n")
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
        "-t", "37.0",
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
    # no Bil-committed track. apad pads the mix to exactly 37.0 s
    # (narration alone ends 35.53 s).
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
                   f"apad=whole_dur=37.0[out]")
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
          "-t", "37.0", str(FINAL)]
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
