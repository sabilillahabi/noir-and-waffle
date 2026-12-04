#!/usr/bin/env python3
"""Standard v2 Short assembler for Noir and Waffle (Short 07+).

Enforces the post-audit production rules (2026-12-03):
- Zero dead-air lead-in (rejects timelines starting >= 0.25 s).
- Mandatory adult dry-comedy BGM from repo audio/music/ (ducked under narration).
- Blocks kids'-cartoon SFX (boing, slide whistle, spring, honk).
- Verified YouTube Shorts & channel-grid safe-zone ASS captions:
  - Top hook (Style: Q): MarginV=280, MarginL=80, MarginR=80 (0.00-2.50 s).
  - Spoken captions (Style: Cap): MarginV=460, MarginL=60, MarginR=160,
    with editorial accent highlighting on configured danger/fact keywords.
  - Source badge (Style: Src): clean top-left agency citation overlay.
- Kinetic camera motion on top of 3-fps stop-motion slots:
  static, push_in, punch_in, pan_left, pan_right, shake.
- Two-pass linear loudnorm to -14.00 LUFS (TP <= -1.5 dBTP) before AAC mux.

Usage:
  python3 pipeline/assemble_short.py shorts/07-example-slug
  (expects shorts/07-example-slug/assemble_config.json)
"""
import argparse
import json
import random
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageChops

W, H = 1080, 1920
FPS = 30
HOLD = 10  # 10 frames per slot -> 3 drawings/s base stop-motion rhythm

# Kids'-cartoon SFX substrings banned by AUDIO.md
BANNED_SFX_TOKENS = ("boing", "slide_whistle", "slidewhistle", "spring", "honk", "waa")

# Editorial accent colors in ASS (&HBBGGRR&)
ACCENT_AMBER = r"{\c&H66D1FF&}"
ACCENT_CORAL = r"{\c&H5F5AFF&}"
ACCENT_RESET = r"{\c&HFFFFFF&}"


def make_texture(seed: int, size=(W, H)) -> Image.Image:
    noise = Image.effect_noise((W // 2, H // 2), 24).resize(size, Image.BICUBIC)
    tex = noise.point(lambda v: 238 + (v * 17) // 255)
    return Image.merge(
        "RGB",
        (tex, tex.point(lambda v: int(v * 0.99)), tex.point(lambda v: int(v * 0.97))),
    )


def ass_time(t: float) -> str:
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def highlight_keywords(text: str, highlight_words: dict) -> str:
    """Wrap configured keywords in editorial accent color tags."""
    if not highlight_words:
        return text
    out = text
    for word, tone in highlight_words.items():
        tag = ACCENT_CORAL if tone == "danger" else ACCENT_AMBER
        pattern = re.compile(rf"\b({re.escape(word)})\b", re.IGNORECASE)
        out = pattern.sub(rf"{tag}\1{ACCENT_RESET}", out)
    return out


def validate_inputs(config: dict, timeline: dict, repo_root: Path, allow_no_bgm: bool):
    # 1. Zero-silence start guard
    lines = timeline.get("lines", [])
    if not lines:
        sys.exit("ERROR: timeline.json has no narration lines.")
    first_start = float(lines[0]["start"])
    if first_start >= 0.25:
        sys.exit(
            f"ERROR: First narration line starts at {first_start:.2f} s. "
            "SHORTS_FORMAT.md requires 0.00-0.05 s start (no 0.50 s dead air)."
        )

    # 2. Mandatory BGM guard
    bgm_rel = config.get("bgm")
    if not bgm_rel:
        if not allow_no_bgm:
            sys.exit(
                "ERROR: No 'bgm' set in assemble_config.json. "
                "AUDIO.md requires an adult dry-comedy BGM track from audio/music/."
            )
    else:
        bgm_path = (repo_root / bgm_rel).resolve()
        if not bgm_path.exists():
            sys.exit(f"ERROR: BGM file not found: {bgm_path}")

    # 3. Cartoon SFX blocklist guard
    for item in config.get("sfx", []):
        name_lower = Path(item["file"]).name.lower()
        for bad in BANNED_SFX_TOKENS:
            if bad in name_lower:
                sys.exit(
                    f"ERROR: Banned kids'-cartoon SFX '{item['file']}' (matched '{bad}'). "
                    "AUDIO.md forbids boing/slide-whistle SFX."
                )


def build_ass(config: dict, timeline: dict, word_times: dict, ass_path: Path):
    starts = {l["id"]: float(l["start"]) for l in timeline["lines"]}
    highlight_words = config.get("highlight_words", {})
    caption_lift = config.get("caption_lift", {})
    top_hook = config.get("top_hook_text", "").strip()
    top_hook_end = float(config.get("top_hook_end_s", 2.5))
    source_badges = config.get("source_badges", [])

    events = []
    for line in timeline["lines"]:
        lid = line["id"]
        words = word_times[lid]["words"]
        chunks, cur = [], []
        for w in words:
            cur.append(w)
            if w["w"][-1] in ".!?," or len(cur) == 3:
                chunks.append(cur)
                cur = []
        if cur:
            chunks.append(cur)
        for ch in chunks:
            s = starts[lid] + float(ch[0]["s"])
            e = starts[lid] + float(ch[-1]["e"])
            raw_text = " ".join(w["w"] for w in ch)
            styled_text = highlight_keywords(raw_text, highlight_words)
            mv = int(caption_lift.get(raw_text, 0))
            events.append((s, e, mv, styled_text))
    events.sort(key=lambda x: x[0])

    with open(ass_path, "w", encoding="utf-8") as f:
        f.write("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\n")
        f.write("[V4+ Styles]\n")
        f.write(
            "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, "
            "OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, "
            "ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, "
            "Alignment, MarginL, MarginR, MarginV, Encoding\n"
        )
        # Cap: bottom-center, MarginL=60, MarginR=160 (clear of right UI), MarginV=460 (clear of bottom UI)
        f.write(
            "Style: Cap,DejaVu Sans,78,&H00FFFFFF,&H000000FF,&H00000000,&H80000000,"
            "-1,0,0,0,100,100,0,0,1,4,1,2,60,160,460,1\n"
        )
        # Q: top hook text, MarginV=280 (safe from channel grid crop & top Shorts bar), MarginL/R=80
        f.write(
            "Style: Q,DejaVu Sans,72,&H00FFFFFF,&H000000FF,&H00000000,&H90000000,"
            "-1,0,0,0,100,100,0,0,1,4,1,8,80,80,280,1\n"
        )
        # Src: subtle editorial agency citation badge in upper-left safe band
        f.write(
            "Style: Src,DejaVu Sans,36,&H00E0E0E0,&H000000FF,&H00000000,&H99141414,"
            "-1,0,0,0,100,100,1,0,3,6,0,7,60,60,280,1\n"
        )
        f.write(
            "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, "
            "MarginV, Effect, Text\n"
        )
        if top_hook:
            hook_ass = top_hook.replace("\n", r"\N")
            f.write(
                f"Dialogue: 1,0:00:00.00,{ass_time(top_hook_end)},Q,,0,0,0,,{hook_ass}\n"
            )
        for badge in source_badges:
            bs = ass_time(float(badge["start"]))
            be = ass_time(float(badge["end"]))
            label = badge["text"]
            f.write(f"Dialogue: 2,{bs},{be},Src,,0,0,0,,{label}\n")
        for s, e, mv, text in events:
            f.write(f"Dialogue: 0,{ass_time(s)},{ass_time(e)},Cap,,0,0,{mv},,{text}\n")
    print(f"wrote {ass_path} ({len(events)} captions, {len(source_badges)} source badges)")


def apply_camera_motion(
    src: Image.Image,
    motion: str,
    progress: float,
    jitter_dx: int,
    jitter_dy: int,
    frame_idx: int,
) -> Image.Image:
    """Apply subtle kinetic camera motion (zoom/pan/shake) to a 1080x1920 frame."""
    scale = 1.01
    pan_x = 0.0
    pan_y = 0.0

    if motion == "push_in":
        scale = 1.01 + 0.035 * progress
    elif motion == "punch_in":
        scale = 1.06
    elif motion == "pan_left":
        scale = 1.05
        pan_x = (0.5 - progress) * 0.035
    elif motion == "pan_right":
        scale = 1.05
        pan_x = (progress - 0.5) * 0.035
    elif motion == "shake":
        scale = 1.04
        if frame_idx < 4:
            pan_x = (6 if frame_idx % 2 == 0 else -6) / W
            pan_y = (4 if frame_idx % 3 == 0 else -4) / H

    rw = max(W + 6, int(round(W * scale)))
    rh = max(H + 6, int(round(H * scale)))
    resized = src.resize((rw, rh), Image.LANCZOS)

    cx = (rw - W) / 2.0 + pan_x * W + jitter_dx
    cy = (rh - H) / 2.0 + pan_y * H + jitter_dy
    x0 = int(max(0, min(rw - W, round(cx))))
    y0 = int(max(0, min(rh - H, round(cy))))
    return resized.crop((x0, y0, x0 + W, y0 + H))


def render_video(config: dict, frames_dir: Path, ass_path: Path, video_only: Path):
    total_slots = int(config["total_slots"])
    duration_s = total_slots * HOLD / FPS
    schedule = config["schedule"]
    rng = random.Random(int(config.get("seed", 7)))

    tex_a = make_texture(11)
    tex_b = make_texture(23)
    textures = [tex_a, tex_b]

    # Map each slot to (drawing_name, motion_type, slot_offset_in_clip, clip_len)
    slot_map = {}
    for entry in schedule:
        name = entry["drawing"]
        first = int(entry["start_slot"])
        count = int(entry["slots"])
        motion = entry.get("camera", "push_in")
        for idx, k in enumerate(range(first, first + count)):
            slot_map[k] = (name, motion, idx, count)

    if len(slot_map) != total_slots:
        sys.exit(f"ERROR: schedule covers {len(slot_map)} slots != total_slots {total_slots}")

    ff = [
        "ffmpeg", "-v", "error", "-y",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
        "-i", "pipe:0",
        "-vf", f"subtitles={ass_path}",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
        "-pix_fmt", "yuv420p", "-r", str(FPS),
        "-t", f"{duration_s:.3f}",
        str(video_only),
    ]
    proc = subprocess.Popen(ff, stdin=subprocess.PIPE)
    cache = {}
    try:
        for slot in range(total_slots):
            name, motion, slot_idx, clip_len = slot_map[slot]
            if name not in cache:
                img_path = frames_dir / f"{name}.jpg"
                if not img_path.exists():
                    img_path = frames_dir / f"{name}.png"
                cache[name] = Image.open(img_path).convert("RGB")
            src = cache[name]
            jitter_dx = rng.randint(-1, 1)
            jitter_dy = rng.randint(-1, 1)
            tex = textures[slot % 2]
            total_clip_frames = max(1, clip_len * HOLD - 1)
            for f_i in range(HOLD):
                progress = (slot_idx * HOLD + f_i) / total_clip_frames
                frame = apply_camera_motion(src, motion, progress, jitter_dx, jitter_dy, f_i)
                frame = ImageChops.multiply(frame, tex)
                proc.stdin.write(frame.tobytes())
    finally:
        proc.stdin.close()
    rc = proc.wait()
    if rc != 0:
        sys.exit("ERROR: video render failed")
    print(f"wrote {video_only} ({duration_s:.2f} s)")
    return duration_s


def build_audio(
    config: dict,
    timeline: dict,
    narr_dir: Path,
    short_root: Path,
    repo_root: Path,
    duration_s: float,
    mixed_path: Path,
):
    inputs = []
    filters = []
    labels = []

    # 1. Narration lines
    for i, line in enumerate(timeline["lines"]):
        inputs += ["-i", str(narr_dir / f"{line['id']}.wav")]
        ms = int(round(float(line["start"]) * 1000))
        filters.append(f"[{i}:a]adelay={ms}:all=1[n{i}]")
        labels.append(f"[n{i}]")

    idx = len(timeline["lines"])

    # 2. Realistic SFX with 20 ms fade-out
    for j, sfx in enumerate(config.get("sfx", [])):
        sfx_path = Path(sfx["file"])
        if not sfx_path.is_absolute():
            cand = short_root / sfx_path
            sfx_path = cand if cand.exists() else (repo_root / sfx_path)
        inputs += ["-i", str(sfx_path)]
        ms = int(round(float(sfx["time_s"]) * 1000))
        gain = float(sfx.get("gain_db", -12.0))
        dur = float(sfx.get("duration_s", 0.5))
        fo_start = max(0.0, dur - 0.02)
        filters.append(
            f"[{idx}:a]volume={gain:.1f}dB,"
            f"afade=t=out:st={fo_start:.2f}:d=0.02,"
            f"adelay={ms}:all=1[s{j}]"
        )
        labels.append(f"[s{j}]")
        idx += 1

    # 3. Mandatory dry-comedy BGM bed, looped & ducked cleanly under Noir
    bgm_rel = config.get("bgm")
    if bgm_rel:
        bgm_path = (repo_root / bgm_rel).resolve()
        bgm_gain_db = float(config.get("bgm_gain_db", -24.0))
        fade_out_st = max(0.0, duration_s - 0.40)
        inputs += ["-stream_loop", "-1", "-i", str(bgm_path)]
        filters.append(
            f"[{idx}:a]atrim=0:{duration_s:.3f},asetpts=PTS-STARTPTS,"
            f"volume={bgm_gain_db:.1f}dB,"
            f"afade=t=in:st=0:d=0.08,"
            f"afade=t=out:st={fade_out_st:.2f}:d=0.40[bgm]"
        )
        labels.append("[bgm]")

    filters.append(
        "".join(labels)
        + f"amix=inputs={len(labels)}:duration=longest:normalize=0,"
        + f"apad=whole_dur={duration_s:.3f},atrim=0:{duration_s:.3f}[out]"
    )

    r = subprocess.run(
        ["ffmpeg", "-v", "error", "-y"]
        + inputs
        + ["-filter_complex", ";".join(filters), "-map", "[out]", "-ac", "2", "-ar", "48000", str(mixed_path)]
    )
    if r.returncode != 0:
        sys.exit("ERROR: audio mix failed")
    print(f"wrote {mixed_path}")


def measure_loudness(path: Path) -> dict:
    r = subprocess.run(
        [
            "ffmpeg", "-v", "info", "-i", str(path), "-af",
            "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-",
        ],
        capture_output=True,
        text=True,
    )
    m = re.search(r"\{[^}]*\}", r.stderr)
    if not m:
        sys.exit(f"ERROR: loudnorm measure failed:\n{r.stderr[-500:]}")
    return json.loads(m.group(0))


def loudnorm_and_mux(video_only: Path, mixed_path: Path, outdir: Path, final_path: Path, duration_s: float):
    vals = measure_loudness(mixed_path)
    norm_path = outdir / "normalized.wav"
    ln = (
        f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={vals['input_i']}:"
        f"measured_TP={vals['input_tp']}:measured_LRA={vals['input_lra']}:"
        f"measured_thresh={vals['input_thresh']}:offset={vals['target_offset']}:linear=true"
    )
    r = subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-i", str(mixed_path), "-af", ln, "-ac", "2", "-ar", "48000", str(norm_path)]
    )
    if r.returncode != 0:
        sys.exit("ERROR: loudnorm pass failed")

    cur_wav = norm_path
    for attempt in range(2):
        m = measure_loudness(cur_wav)
        delta = -14.0 - float(m["input_i"])
        if abs(delta) <= 0.1:
            break
        nxt = outdir / f"normalized-corrected-{attempt}.wav"
        r = subprocess.run(
            [
                "ffmpeg", "-v", "error", "-y", "-i", str(cur_wav),
                "-af", f"volume={delta:.2f}dB,alimiter=limit=-1.5dB:level=false",
                "-ac", "2", "-ar", "48000", str(nxt),
            ]
        )
        if r.returncode != 0:
            sys.exit("ERROR: volume correction failed")
        cur_wav = nxt

    r = subprocess.run(
        [
            "ffmpeg", "-v", "error", "-y",
            "-i", str(video_only), "-i", str(cur_wav),
            "-map", "0:v", "-map", "1:a",
            "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
            "-t", f"{duration_s:.3f}",
            str(final_path),
        ]
    )
    if r.returncode != 0:
        sys.exit("ERROR: final mux failed")

    final_vals = measure_loudness(final_path)
    print(f"wrote {final_path}")
    print("final loudness:", {k: final_vals[k] for k in ("input_i", "input_tp", "input_lra")})


def main():
    parser = argparse.ArgumentParser(description="Assemble a Noir & Waffle Short (v2 rules).")
    parser.add_argument("short_dir", type=Path, help="Path to shorts/NN-slug directory")
    parser.add_argument(
        "--allow-no-bgm",
        action="store_true",
        help="Debug only: bypass mandatory BGM check (never use for final upload).",
    )
    args = parser.parse_args()

    short_root = args.short_dir.resolve()
    repo_root = Path(__file__).resolve().parent.parent
    config_path = short_root / "assemble_config.json"
    if not config_path.exists():
        sys.exit(f"ERROR: missing {config_path}")

    config = json.loads(config_path.read_text(encoding="utf-8"))
    narr_dir = short_root / config.get("narration_dir", "narration/atempo115")
    frames_dir = short_root / config.get("frames_dir", "frames-sm")
    outdir = short_root / "output-sm"
    outdir.mkdir(parents=True, exist_ok=True)

    timeline = json.loads((narr_dir / "timeline.json").read_text(encoding="utf-8"))
    word_times = json.loads((narr_dir / "word-times.json").read_text(encoding="utf-8"))

    validate_inputs(config, timeline, repo_root, args.allow_no_bgm)

    ass_path = outdir / "captions.ass"
    video_only = outdir / "video-only.mp4"
    mixed_path = outdir / "mixed.wav"
    final_path = outdir / config.get("output_filename", f"{short_root.name}.mp4")

    build_ass(config, timeline, word_times, ass_path)
    duration_s = render_video(config, frames_dir, ass_path, video_only)
    build_audio(config, timeline, narr_dir, short_root, repo_root, duration_s, mixed_path)
    loudnorm_and_mux(video_only, mixed_path, outdir, final_path, duration_s)


if __name__ == "__main__":
    main()
