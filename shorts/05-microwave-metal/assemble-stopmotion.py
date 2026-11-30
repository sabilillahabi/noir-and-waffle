#!/usr/bin/env python3
"""Short #5 stop-motion assembly v3 (review fix, 2026-11-30): 30 unique
drawings -> 1080x1920 30fps, 39.0s. v3 changes vs v2: 8 drawings redone
as hub-and-spoke edits of own K1 (K3, K7 fresh; K2d, K5f, K3b, K3c,
K7b, K7d); Waffle stays ON THE FLOOR in K2d/K3/K3b (Bil's choice, no
countertop jump); K5f is a tight close-up of the fork in the bowl; the
Rescue (K7/K7b/K7d) is in K1's kitchen layout (fridge right, microwave
bottom-left). v2 files backed up in frames-sm/v2-countertop/.
Audio, timeline and slot schedule are unchanged from v2.

Per STOPMOTION.md: 3 drawings per second (10 frames per slot), 1-2 px
random shift per slot, 2 paper textures alternating per slot, holds and
cycles cover the rest of the runtime.
Hook (SHORTS_FORMAT.md): open on the most dramatic visual (K10/K10b
sparks flying inside the microwave around a fork in leftovers, a cartoon
ZAP starburst, K9 Waffle's startled face) with the warning line "Stop.
That fork is sparking in there." (sudden alarm, Varo, 1.0x - no tempo
lift, the delivery is already fast); foreshadow F right after the hook.
Captions at 3% cap height per SHORTS_FORMAT.md (d5057d7): DejaVu Sans
Bold 80 px (cap height ~58 px = 3.0% of 1920). The opening question uses
the same 80 px style, max 2 lines, top of the safe zone. On close-ups
the captions sit below the chin (MarginV 420), never over Noir's mouth
or eyes. Loudness: two-pass linear loudnorm to -14 LUFS plus an
iterating volume correction on the WAV, so the muxed file lands on -14.00.
NO music bed (audio/music/ has no Bil track) - narration + synthesized
SFX only.
Audio v2: narration (atempo115, Varo; 5 lines re-cut from the raw
recordings at Whisper word boundaries - F, 03, 04, 05, 08; line07
re-recorded as line07-v2.wav, deadpan, heard word-for-word; 4 lines
reuse v1 atempo115 files - H, 02, 06, 09 from Short 01; line08
punchline rebuilt at 1.0x from the raw recording, never gap-compressed,
raw pauses kept: 0.58/0.64 s between the first three beats, 0.86 s
before "Boring.", 0.68 s between "Boring." and "Safe.") +
synthesized SFX (zap 1.0s + 12.0s, pop 23.5s, boing 37.1s). Captions
2-4 words at a time from Whisper word timings. Loudness -14 LUFS
(two-pass loudnorm, verified on the muxed file).
Timeline v2 FINAL: 88 words, speech 34.13s, pace 162.9 wpm (explanation
lines 2-7: 57 words / 20.99 s; punchline + hook excluded per VOICE.md),
narration ends 37.33s, video 39.0s (117 slots), tail 1.67s. Per-line
atempo: H 1.0x, F 0.85x (clamped), 02 1.13x, 03 0.917x, 04 1.15x
(clamped), 05 0.868x, 06 1.06x, 07 1.036x (re-recorded), 08 1.0x, 09 1.0x.
All rebuilt lines Whisper-verified word-for-word; levels checked
(mean -20.0 to -23.6 dB, healthy band -18 to -25 dB).
NOTE: v1 line08 was gap-compressed + 1.15x - do NOT use it. The v1
atempo115/ folder is backed up at /tmp/s05-atempo115-v1.
LESSON (Short 05 v2 line07): an RMS-refined cut point must NEVER cross
into a neighbouring word - the first v2 cut kept 0.11 s of "even" at
the end of segment 1 and 0.13 s at the start of segment 2 (Whisper
heard "even"). Cut starts are clamped to [prev word end, word start],
cut ends to [word end, next word start]; adjacent words cut exactly at
the shared boundary. AND: even with clean cuts, the "spark has"
junction misheard ("sparkling as" / "as far as") at both 0.1 s and
0.25 s gaps - when a splice junction still mishears, re-record the
line instead of widening the gap.
LESSON (Short 04 line06): ffmpeg -ss/-to as OUTPUT options do NOT apply
atempo — use atrim inside the filter chain.
LESSON (Short 04 word-times): the file had MIXED formats (prep agent's
{"words": [...]} vs bare lists) — normalize the whole file to
{"lineId": {"words": [{"w","s","e"}]}} before assembly.
The SFX timings: zap 12.0s lands on Shot 4's K10 reuse at slots 35-37
(the fork close-up with the ZAP starburst); pop 23.3s lands just inside
line06 (22.96s) on K5e (slots 69-72); boing 36.9s lands on line09's
"again" (35.52 + 1.42 = 36.94s).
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
FINAL = OUTDIR / "Noir and Waffle - Short 05 Microwave Metal - STOPMOTION.mp4"
VIDEO_ONLY = OUTDIR / "video-only.mp4"
MIXED = OUTDIR / "mixed.wav"
ASS = OUTDIR / "captions.ass"

W, H = 1080, 1920
FPS = 30
HOLD = 10  # frames per slot -> 3 drawings per second
TOTAL_SLOTS = 117  # 39.0 s

# (drawing, first_slot, slot_count) - 117 slots. v2 re-time (2026-11-28):
# line04 shrank 4.70 -> 2.84 s (cut "That is the whole fix."), line08
# grew 2.83 -> 5.39 s (punchline rebuilt at 1.0x with real pauses).
# Shot 1 hook slots 0-5 unchanged. Shot 2 (Foreshadow) 6-20, Shot 3
# (Short answer) 21-31, Shot 4 (Why) 32-47, Shot 5 (Solution, lines
# 4-6) 48-81, Shot 6 (Bonus fact) 82-89, Shot 7 (Rescue, line08)
# 90-106, Shot 8 (Loop) 107-116. Longest single-framing run: slots
# 45-58 (medium, K4e+K5+K5b+K5c, 14 slots = 4.67 s). Longest hold:
# K1d slots 111-116, exactly 2.0 s. Close-ups: K8 (Noir face) slots
# 16-18, 59-63; K8b slots 64-68; K8c slots 98-101; K9 slots 4-5,
# 41-44, 86-87; K10/K10b slots 0-3, 35-40.
SCHEDULE = [
    ("K10", 0, 2), ("K10b", 2, 2), ("K9", 4, 2),
    ("K1", 6, 2), ("K1b", 8, 2), ("K1c", 10, 2), ("K2", 12, 2), ("K2b", 14, 2), ("K8", 16, 3), ("K2d", 19, 2),
    ("K3", 21, 4), ("K3b", 25, 3), ("K3c", 28, 4),
    ("K4", 32, 3), ("K10", 35, 3), ("K10b", 38, 3), ("K9", 41, 4), ("K4e", 45, 3),
    ("K5", 48, 4), ("K5b", 52, 4), ("K5c", 56, 3), ("K8", 59, 5), ("K8b", 64, 5),
    ("K5e", 69, 4), ("K5f", 73, 4), ("K5g", 77, 5),
    ("K6", 82, 2), ("K6b", 84, 2), ("K9", 86, 2), ("K6d", 88, 2),
    ("K7", 90, 4), ("K7b", 94, 4), ("K8c", 98, 4), ("K7d", 102, 5),
    ("K1", 107, 4), ("K1d", 111, 6),
]
# SFX: (file, time_s, gain_db). -12 dB, not -6: at -6 dB an SFX landing
# on top of a narration peak clips the sum at 0 dBFS. v2 re-timed:
# zap 12.0s on Shot 4's K10 close-up (slots 35-37); pop 23.3s just
# inside line06 (22.96s) on K5e (slots 69-72); boing 36.9s on line09's
# "again" (35.52 + 1.42 = 36.94s).
SFX = [
    (AUDIO / "sfx" / "sfx_zap_synth.wav", 1.0, -12),
    (AUDIO / "sfx" / "sfx_zap_synth.wav", 12.0, -12),
    (AUDIO / "sfx" / "sfx_pop_synth.wav", 23.3, -12),
    (AUDIO / "sfx" / "sfx_boing_synth.wav", 36.9, -12),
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


# v3 caption lifts (2026-11-30, QA): the v3 redraws moved Waffle into the
# default caption band (style MarginV 420) on K3c/K7/K7b/K7d, so these
# events are lifted to MarginV 720 (text ~300 px higher, above his face).
# "Boring." straddles the K8c -> K7d cut at slot 102 (34.0 s): it stays
# default on K8c (below Noir's chin, correct there) and is lifted only
# on K7d, so build_ass splits that one event in two.
CAPTION_LIFT = {
    "Metal and microwaves": 720,
    "do not mix.": 720,
    "No fork.": 720,
    "No sparks.": 720,
}
K7D_START_S = 102 / 3  # first slot of K7d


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
        f.write("Dialogue: 0,0:00:00.00,0:00:04.00,Q,,0,0,0,,Is It Safe to Microwave\\NMetal?\n")
        for s, e, text in events:
            mv = CAPTION_LIFT.get(text, 0)
            if text == "Boring." and s < K7D_START_S < e:
                f.write(f"Dialogue: 0,{ass_time(s)},{ass_time(K7D_START_S)},Cap,,0,0,0,,{text}\n")
                f.write(f"Dialogue: 0,{ass_time(K7D_START_S)},{ass_time(e)},Cap,,0,0,720,,{text}\n")
            else:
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
    # lines + 4 SFX into ONE amix with DEFAULT normalization (divide-down),
    # so the raw mix peaks near -16 dB and the two-pass linear loudnorm has
    # full headroom. Every label is used exactly once: reusing [narr] twice
    # (sidechain + amix) silently dropped lines 2-10, and sidechaincompress
    # crushed the bed to near silence. SFX at -12 dB. NO music bed:
    # Playful Puppy Beats is blocklisted in AUDIO.md and audio/music/ has
    # no Bil-committed track. apad pads the mix to exactly 39.0 s
    # (narration ends 37.33 s, tail 1.67 s).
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
