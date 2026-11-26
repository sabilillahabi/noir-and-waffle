# Short #1 — Production Report (v4, stop-motion)

Title: "Is It Safe to Microwave Plastic Containers?" (43 chars)
Final: `output-sm/Noir and Waffle - Short 01 Microwave Plastic Containers - STOPMOTION v4.mp4`
41.0 s, 1080x1920, 30 fps, H.264 + AAC, 18,975,182 B (18.1 MB, under the 50 MB cap).
Loudness: -14.01 LUFS integrated, true peak -1.60 dBTP (measured on the muxed file).
Narration: Varo, 170 wpm, 99 words, 10 lines (hook line H + foreshadow F + lines 2-9).
Drive folder: https://drive.google.com/drive/folders/1F6g9NQEMYA_3IAP0EgHD-x15Katy8oGh

## What changed in v4 (Bil's final fixes, baseline d5057d7)

- New hook (SHORTS_FORMAT.md at d5057d7): opens on the most dramatic
  visual, the tub warping and steaming inside the microwave (K10/K10b),
  then cuts to Waffle's shocked close-up (K9), with Noir's first line a
  sharp warning: "Stop. That tub is about to melt." (sudden alarm). Then
  cuts back to the wide shot of Waffle putting the tub in, and continues
  the current script. Line 1 ("He's microwaving a yogurt tub. Again.")
  removed. No new drawings: the hook reuses the existing K10/K10b/K9
  close-ups. The foreshadow line stays right after the hook (starts
  3.39 s, inside the 2-4 s window).
- Hook line recorded 2026-11-26 ~12:36 WIB: Varo, gemini-3.8-flash-tts,
  style "sudden alarm". Two takes; both came out fast (the alarm delivery
  rushes). Take 2 used at 1.0x, no tempo lift: 1.86 s, 226 wpm, a sharp
  shout with a clear 0.4 s pause after "Stop." (Whisper word timings
  verified: every word distinct). A 1.15x lift would have pushed it to
  260 wpm. Episode pace 170 wpm (99 words, 35.03 s speech).
- Captions: 80 px (cap height ~58 px = 3.0% of 1920, per the 3% spec at
  d5057d7). Opening question same 80 px style, max 2 lines ("Is It Safe
  to Microwave" / "Plastic Containers?"), top of the safe zone. On
  close-ups the captions sit below the chin, never over Noir's mouth or
  eyes (verified at 7.8 s and 21.5 s).
- Schedule reworked (still 123 slots, 41.0 s): hook 6 slots, the rest
  shifted +6, with 6 slots trimmed from the long holds (K8 5→4, K8b
  6→5, K5e 6→5, K5g 6→5, K1d 8→6). Same 30 unique drawings, same
  narration timing for F and lines 2-9.
- Loudness: -14.01 LUFS / TP -1.60 dBTP (two-pass loudnorm + iterating
  volume correction; the raw mix was louder this time so the correction
  went down: -0.31 dB, then -0.01 dB). LRA reads 3.80 (v3 was 12.60);
  LRA is not a QA item, and the per-0.5 s RMS confirms all 10 lines and
  all 3 SFX are present at the same levels as v3.
- No music bed (SFX only): audio/music/ still has no Bil-committed track.
  Missing mood: a playful, upbeat bed.

## Build

- Assemble script: build_ass (Cap + Q styles now 80 px, Q 2 lines),
  render_video (v4 schedule), build_audio (lineH replaces line01;
  SFX timings unchanged: beep 14.8 s, pop 25.3 s, boing 37.4 s),
  loudnorm_and_mux (iterating correction + limiter). Build run
  12:41-12:42 WIB.
- Loudnorm: raw mix -33.45 LUFS; normalized wav -13.69 LUFS; correction
  round 0 -0.31 dB, round 1 -0.01 dB; final muxed file -14.01 LUFS /
  TP -1.60 dBTP / LRA 3.80.
- Audio check (per-0.5 s RMS): narration present 0.5-38.97 s, natural
  inter-line pauses (gaps at 2.5 s after the hook line, 16.5 s, 31.0 s);
  last ~2 s silent (loop shot runs to 41.0 s, same as v1/v2/v3). SFX
  present (beep 14.8 s, pop 25.3 s, boing 37.4 s).

## QA (QA.md, full, including the new hook item)

- Technical: 41.0 s (35-50 s), 18.1 MB (<50 MB), 1080x1920, 30 fps,
  H.264 + AAC, -14.01 LUFS. PASS.
- Hook: first drawing is K10, the tub warping at its peak (not a calm
  wide shot); Noir's first line is the warning "Stop. That tub is about
  to melt." PASS.
- Beat order: Hook, Foreshadow, Short answer, Why, Solution, Bonus fact,
  Rescue, Loop. PASS. Foreshadow line F at 3.39 s, payoff at 23.37 s. PASS.
- Slapstick harmless. Noir never claims a profession. Claims attributed
  (USDA/FDA). No CTA. PASS.
- Framing changes at least every 5 s (longest single-framing stretch
  4.67 s, slots 50-63). 3 close-up keyframes (K8 Noir, K9 Waffle, K10
  tub). PASS.
- Loop works. Title 43 chars, exact search wording. PASS.
- Captions: 2-4 words, cap height 3.0% (spec 3%), bold white, thick
  black outline, safe zone, no clipping. Opening question same size and
  style as the captions, max 2 lines. PASS.
- Captions off faces: PASS on close-ups (below the chin, mouth and eyes
  clear, verified at 7.8 s and 21.5 s). PARTIAL on the K7b wide shot:
  caption overlaps Waffle's muzzle ~2 s during "glass or ceramic" (same
  quirk as v2/v3, smaller now at 80 px; his face sits low where bottom
  captions go, eyes stay visible).
- On-image text: K4e "BEEP" twice, allowed (matches an SFX). PASS.
- Sources and audio log: USDA/FDA in metadata.md; SFX-only log, Playful
  Puppy Beats blocklisted. PASS.
- Drawings: pose list in shotlist.md, no drift (eye color, chest patch,
  red collar, proportions, Noir ~1.6x Waffle, visible oil pastel
  strokes). PASS. No new drawings in v4 (hook reuses K10/K10b/K9).

## Known quirks (carried over from v2/v3)

- Caption overlaps Waffle's muzzle ~2 s in the K7b wide shot ("glass or
  ceramic"); smaller at 80 px than at 130 px; moving captions lower
  would hit the Shorts bottom UI; eyes stay visible.
- K9 is a medium close-up, not a tight face close-up.
- Last ~2 s silent (narration ends 38.97 s, loop shot runs to 41.0 s).
- No music bed (SFX only); playful/upbeat mood missing until Bil commits
  a track to audio/music/.
- The hook reuses the K10/K10b/K9 close-ups that also appear in Shot 4
  (the Why beat, ~14 s): the viewer sees the same tub-warping images
  twice, once as the cold-open teaser and once as the actual consequence.
  Deliberate (Bil's hook order).
- v1 quirks carried over: Waffle's face reflected in the microwave door
  (K2/K2d/K3/K4e), K4e double BEEP, K1b wide framing, K7d two bowls,
  K1d tipped tub, tiny display digits in K1/K4.

## Drive

Folder "NW Short 01 - Microwave Plastic Containers"
(https://drive.google.com/drive/folders/1F6g9NQEMYA_3IAP0EgHD-x15Katy8oGh):
- v4 MP4 (18,975,182 B), contact-sheet-stopmotion-v4.jpg (1,125,384 B),
  metadata.md (updated with the v4 notes).
- v2 and v3 files kept in the same folder (v3 MP4 must never be sent as
  the current final).
