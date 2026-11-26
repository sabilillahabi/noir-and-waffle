# Short #1 — Production Report (v3, stop-motion)

Title: "Is It Safe to Microwave Plastic Containers?" (43 chars)
Final: `output-sm/Noir and Waffle - Short 01 Microwave Plastic Containers - STOPMOTION v3.mp4`
41.0 s, 1080x1920, 30 fps, H.264 + AAC, 18,208,634 B (17.4 MB, under the 50 MB cap).
Loudness: -14.08 LUFS integrated, true peak -1.03 dBTP (measured on the muxed file).
Narration: Varo, 164 wpm, 98 words, 10 lines. Pace 164 wpm.
Drive folder: https://drive.google.com/drive/folders/1F6g9NQEMYA_3IAP0EgHD-x15Katy8oGh

## What changed in v3 (Bil's approval fixes, baseline f8f726b)

- Loudness: re-normalized to -14.08 LUFS (v2 measured -14.46, Bil measured
  -14.7). Two-pass linear loudnorm, then an iterating volume correction
  on the WAV (two rounds: +0.44 dB, then +0.13 dB) with an alimiter at
  -1.5 dB, so the true peak stays under -1.0 dBTP. The correction happens
  on the WAV before muxing, never on the AAC.
- Close-up Noir drawings redone (Batch D): the v2 K8 trio had drifted to
  a semi-realistic painted cat with brownish smooth fur. The new K8 is a
  fresh generation matching noir_expressions.jpg; K8b and K8c are edits
  of the new K8. Same expressions and timing (same slots). Old v2 files
  kept in frames-sm/rejected/ as K8-v2-realistic-drift.jpg etc.
- Captions: 130 px (cap height ~95 px = 4.9% of 1920), inside the new
  4-5% spec in SHORTS_FORMAT.md at f8f726b. Opening question now the same
  130 px size and style as the captions, split over 4 lines so every line
  fits the frame, inside the safe zone. On close-ups the captions sit
  below the chin, never over Noir's mouth or eyes.
- lessons.md: added "Close-ups drift toward realism; always compare
  close-ups against noir_expressions.jpg before accepting."
- No music bed (SFX only): audio/music/ still has no Bil-committed track.
  Missing mood: a playful, upbeat bed.

## Drawings added and redo count

Batch D, Flow, 2026-11-26 11:58-12:10 WIB (12 minutes), Nano Banana 2.1,
9:16, all 5 reference files attached to every generation, noir_expressions.jpg
first/primary. 4 generations for 3 drawings. All 3 verified by my own
viewing against noir_expressions.jpg before assembly.

- K8: 2 attempts. Attempt 1 failed the side-by-side check (head tilted,
  eyes up-left, muzzle shading softer/more painterly). Attempt 2 PASS:
  front-facing, half-closed lazy eyes, smug smile, mouth closed, pure
  black fur with blue-black highlights, thick pastel strokes, white chest
  patch at the bottom edge.
- K8b: 1 attempt, PASS first try: same face and framing as the new K8,
  mouth clearly open with teeth visible.
- K8c: 1 attempt, PASS first try: same face and framing as the new K8,
  mouth closed and smug, glass bowl rim at the bottom edge (covers the
  chest patch, as the framing implies).

Unique drawings in the v3 cut: 30 (target 30-36), same schedule as v2.

## Build

- Assemble script: build_ass (Q style now 130 px, 4-line question),
  render_video, build_audio (unchanged mix), loudnorm_and_mux (now with
  the iterating correction + limiter). Build run 12:11-12:13 WIB.
- Loudnorm: raw mix -33.40 LUFS; normalized wav -14.44 LUFS; correction
  round 0 +0.44 dB, round 1 +0.13 dB; final muxed file -14.08 LUFS /
  TP -1.03 dBTP / LRA 12.60.
- Audio check (per-0.5 s RMS): narration present 0.5-38.97 s, natural
  inter-line pauses (gaps at 16.5 s and 31.0 s); last ~2 s silent (loop
  shot runs to 41.0 s, same as v1/v2). SFX present (beep 14.8 s,
  pop 25.3 s, boing 37.4 s).

## QA (QA.md, full)

- Technical: 41.0 s (35-50 s), 17.4 MB (<50 MB), 1080x1920, 30 fps,
  H.264 + AAC, -14.08 LUFS. PASS.
- Beat order: Hook, Foreshadow, Short answer, Why, Solution, Bonus fact,
  Rescue, Loop. PASS. Foreshadow line F at 3.39 s, payoff at 23.37 s. PASS.
- Slapstick harmless. Noir never claims a profession. Claims attributed
  (USDA/FDA). No CTA. PASS.
- Framing changes at least every 5 s (longest single-framing stretch
  4.67 s). 3 close-up keyframes (K8 Noir, K9 Waffle, K10 tub). PASS.
- Loop works. Title 43 chars, exact search wording. PASS.
- Captions: 2-4 words, cap height 4.9% (spec 4-5%), bold white, thick
  black outline, safe zone, no clipping. Opening question same size and
  style as the captions. PASS.
- Captions off faces: PASS on close-ups (below the chin, mouth and eyes
  clear, verified at 5.5 s and 20.5 s). PARTIAL on the K7b wide shot:
  caption overlaps Waffle's muzzle ~2 s during "glass or ceramic" (same
  quirk as v2; his face sits low where bottom captions go, eyes stay
  visible).
- On-image text: K4e "BEEP" twice, allowed (matches an SFX). PASS.
- Sources and audio log: USDA/FDA in metadata.md; SFX-only log, Playful
  Puppy Beats blocklisted. PASS.
- Drawings: pose list in shotlist.md, Batch D redo log filled, no drift
  (eye color, chest patch, red collar, proportions, Noir ~1.6x Waffle,
  visible oil pastel strokes). PASS.

## Known quirks (carried over from v2)

- Caption overlaps Waffle's muzzle ~2 s in the K7b wide shot ("glass or
  ceramic"); moving captions lower would hit the Shorts bottom UI; eyes
  stay visible.
- K9 is a medium close-up, not a tight face close-up.
- Last ~2 s silent (narration ends 38.97 s, loop shot runs to 41.0 s).
- No music bed (SFX only); playful/upbeat mood missing until Bil commits
  a track to audio/music/.
- v1 quirks carried over: Waffle's face reflected in the microwave door
  (K2/K2d/K3/K4e), K4e double BEEP, K1b wide framing, K7d two bowls,
  K1d tipped tub, tiny display digits in K1/K4.
- The 4-line opening question covers the top shelf area in the wide shot
  for the first 4 s; it does not cover any character's face or ears.

## Drive

Folder "NW Short 01 - Microwave Plastic Containers"
(https://drive.google.com/drive/folders/1F6g9NQEMYA_3IAP0EgHD-x15Katy8oGh):
- v3 MP4 (18,208,634 B), contact-sheet-stopmotion-v3.jpg (1,125,196 B),
  metadata.md (updated with the v3 notes).
- v2 files kept in the same folder (v2 MP4 must never be sent as the
  current final).
