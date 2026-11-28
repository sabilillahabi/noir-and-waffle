# Short 02 — Production report (v1, 2026-11-26)

## Final

**"Is It Safe to Charge Your Phone Overnight?"** — 41.0 s, 1080x1920, 30 fps,
H.264 + AAC, 18,027,001 B (17.2 MB), **-14.03 LUFS / TP -1.16 dBTP / LRA 5.60**
(measured on the muxed file). 42 caption events. Narration 97 words, 170 wpm,
ends 38.42 s; the loop shot runs to 41.0 s (last ~2 s silent, same as Short 01 v4).

File: `output-sm/Noir and Waffle - Short 02 Charge Your Phone Overnight - STOPMOTION.mp4`

## What was made

- Script: 10 lines (H + F + 2-9), beat order Hook/Foreshadow/Short answer/Why/
  Solution/Bonus fact/Rescue/Loop. Hook opens on the phone glowing hot under
  Waffle's pillow (K10/K10b) then Waffle's shocked close-up (K9), Noir's warning
  "Stop. That phone is cooking under your pillow." (sudden alarm), then cuts back
  to the wide bedroom. Foreshadow right after the hook; payoff is line 6
  (phone out from under the pillow, onto the nightstand).
- Sources verified on the actual official pages: Apple Support ("Charge and
  maintain your iPhone battery"), US Fire Administration (lithium-ion batteries
  blog), UK Electrical Safety First (via the UK fire service advice page),
  County Durham and Darlington Fire and Rescue Service. All listed in
  metadata.md. No unsourced numbers; the only number is Apple's 95°F, cited
  in metadata.md.
- Drawings: **30 unique** (target 30-36), **31 generations** (1 redo: K2).
  Batch A (13:17-14:04 WIB, 47 min): 15 drawings, 16 generations.
  Batch B (14:05-14:57 WIB, 52 min): 15 drawings, 15 generations, 0 redos.
  Total generation time: ~1 h 39 min. Render time: ~1 min.
- Narration: Varo, 9/10 lines recorded fresh. line09 hit a Gemini TTS 429
  (quota exhausted) — stopped immediately per the 429 rule, no retry; line09
  is the identical line to Short 01 v4 ("<sigh> ...and he's doing it again.",
  deadpan), so Short 01's atempo115/line09.wav was reused (same line, same
  voice/style, no re-record needed). Pace fixes: line03 ran 253 wpm at 1.15x,
  re-atempo'd to 0.85x (5.11 s, 188 wpm); line08 ran 83 wpm (0.48 s gaps
  between the one-word sentences), gap-compressed to 0.15 s gaps + 1.15x
  (2.36 s, 127 wpm). Final: 97 words, 34.32 s speech, 170 wpm.
- SFX: sizzle synthesized in code (white noise + crackle, 1.5 s) at 1.0 s;
  pop + boing copied from Short 01 (both "synthesized, original") at 26.5 s
  and 37.4 s. No music bed: audio/music/ has no Bil-committed track.
  Missing mood: a playful, upbeat bed.
- Captions: DejaVu Sans Bold 80 px (cap height ~58 px = 3.0% of 1920),
  bold white, thick black outline, safe zone, off faces. Opening question
  same size, 2 lines, top of the safe zone. On close-ups the captions sit
  below the chin (MarginV 420).
- Threads post: placeholder (Claude writes it).

## QA (QA.md, full checklist)

**All PASS, no PARTIAL.** Technical: 41.0 s (35-50 s), 17.2 MB (<50 MB),
30 fps, 1080x1920, H.264, -14.03 LUFS. Story: beat order correct,
foreshadow at 3.34 s (2-4 s) with payoff at line 6, slapstick harmless,
Noir never claims a profession, every claim sourced, no CTA, framing
changes at least every 5 s (longest single-framing stretch 4.67 s),
3+ close-up keyframes (K10 hazard, K9 Waffle, K8 Noir), loop works.
Text: title exact search wording (42 chars), captions 2-4 words at 3%,
same size as the question, safe zone, off faces (verified in QA frames;
the f34.5 frame shows no caption only because it falls in a 0.13 s gap
between "Nightstand." ending at 34.46 s and "proper charger." starting
at 34.59 s — the captions are all present in captions.ass). No on-image
text except SIZZLE (shot 4) and POP (shot 5), both matching an SFX.
Sources/audio: every claim in metadata.md; SFX-only audio log.
Drawings: pose list in shotlist.md, every drawing matched its line,
redo count logged (1 redo: K2); K8/K8b/K8c verified side by side with
noir_expressions.jpg, no drift toward realism; Noir ~1.6x Waffle;
visible thick oil pastel strokes; Noir reads clearly against the
warm lamp light.

## Known quirks (accepted, disclosed)

1. Scattered crayon/pastel sticks on the rug in the wide shots (K1, K1b,
   K1c, K2, K2d, K3, K3b, K4, K4e, K5 family). Unplanned, but consistent
   across all wide shots, so they read as part of the room. Accepted.
2. K2 keyframe: the phone lies on the bed beside the pillow, not tucked
   under it. Accepted (attempt 2 had the same placement plus unplanned
   crayon sticks; attempt 1 was the cleaner keyframe).
3. K4: the phone sits at the foot of the pillow rather than fully tucked
   under it, and the heat lines are faint. Accepted — the core story
   (phone glowing hot, Waffle watching) reads clearly.
4. K5b: Noir's eyes read wider than the half-closed ideal in the talking
   pose. Accepted (the mouth-open talking pose is the point of the drawing).
5. K5g: the phone on the nightstand is not clearly visible. Minor.
6. Line 7 says "Above 95 degrees" without the unit in the narration; the
   source is Apple's 95°F, cited as 95°F in metadata.md. The line is
   accurate; the unit is spelled out in the metadata. Noted for the record.
7. Last ~2 s silent (narration ends 38.42 s, loop shot runs to 41.0 s).
   Same as Short 01 v4.
8. No music bed (SFX only); playful/upbeat mood missing until Bil commits
   a track to audio/music/.

## Files

- `shorts/02-charge-phone-overnight/` — script.md, shotlist.md,
  flow-prompts.md, assemble-stopmotion.py, metadata.md, report.md,
  narration/ (10 line .txt + .wav, 4 style files, atempo115/ with
  timeline.json + word-times.json + trims.json), audio/sfx/ (sizzle, pop,
  boing), frames-sm/ (30 drawings + contact sheets), output-sm/ (final MP4,
  video-only.mp4, mixed.wav, captions.ass, qa-frames/).
- Flow collection: "NW Short 02 - Charge Your Phone Overnight"
  https://flow.google.com/project/facbc41c-fc62-4d26-822c-37302e99b591/collection/65ab0f86-f7b8-4e03-9ca0-af3c9ec40fb8
- Drive folder: "NW Short 02 - Charge Your Phone Overnight"
  https://drive.google.com/drive/folders/1C-B0rKucUWql22HNo46yj4nlVHQlEYfi
- Upload: Tue 2 Dec 2026 00:00 WIB (per topics.md week 1 lineup).

---

# Short 02 — Fix pass (v2, 2026-11-28)

## Final

**"Is It Safe to Charge Your Phone Overnight?"** — 40.0 s, 1080x1920, 30 fps,
H.264 + AAC, 18,215,272 B (17.4 MB), **-13.97 LUFS / TP -1.32 dBTP / LRA 3.70**
(measured on the muxed file). 39 caption events. Narration 90 words, 164.7 wpm
(real, explanation lines 2-7; punchline excluded), ends 38.48 s; the loop shot
runs to 40.0 s (last ~1.5 s silent).

File: `output-sm/Noir and Waffle - Short 02 Charge Your Phone Overnight - STOPMOTION.mp4`
(uploaded as "...STOPMOTION v2.mp4"; v1 stays in the Drive folder).

## What changed (A0+A, repo HEAD 5fb6f63)

- Script trimmed 97 -> 90 words (-7): line F cut "in this bedroom"; line 3 cut
  "up" and "that"; line 4 cut "A nightstand," (kept "Not the bed."). No sourced
  fact and no punchline cut. Lines H, 2, 5, 6, 7, 8, 9 unchanged.
- Narration rebuilt from the v1 raw recordings (9 re-cut, 0 re-recorded,
  line09 reused from Short 01 v4, byte-identical). Atempo never above 1.15x;
  no gap compression anywhere. Line08 punchline at 1.0x with real pauses:
  0.48 s before "Boring.", 0.48 s between "Boring." and "Safe." (Whisper word
  times). All rebuilt lines Whisper-verified word-for-word.
- Drawings re-timed to the new timeline: same 30 drawings, same order, same
  shot->line mapping; holds re-allocated (120 slots, 40.0 s). No new drawings.
- SFX re-timed: sizzle 1.0 s (unchanged), pop 26.5 -> 25.3 s (lands mid-K5f),
  boing 37.4 -> 38.1 s (lands on line09's "again" at 38.09 s; v1's 37.4 s was a
  Short 01 carryover that landed on "and he's").
- Threads post pasted verbatim into metadata.md (replaces the placeholder).

## QA (v2, full QA.md run by me)

- QA.md FULL PASS, no PARTIAL. New punchline item passes: line08 at 1.0x with
  real pauses between one-word beats, no gap compression.
- Per-second RMS of the muxed file verified: narration present 0-38 s at
  -9.9 to -26.9 dB (natural inter-line pauses at 9/11/18 s), 39 s silent
  (loop tail). 38 s reads -10.6 dB — the boing SFX + "again" together;
  TP -1.32 dBTP, no clipping.
- QA frames viewed (0.5/1.5/3.5/7.5/12.5/17.5/21.5/26.5/30.5/33.5/35.5/37.5/
  39.5 s): hook opens on the glowing phone + "Stop."; foreshadow at 3.17 s;
  captions 2-4 words, off faces, safe zone; framing changes at least every
  5 s; 3+ close-up keyframes; loop works. The 30.5 s frame was checked at full
  size: "heat can permanently" sits over the quilt, clear of Waffle's face
  (the contact-sheet thumbnail had suggested otherwise). The 33.5 s and
  35.5 s frames have no caption — a 0.58 s inter-caption gap and the
  intentional 0.48 s punchline pause between "Boring." and "Safe.", not
  missing captions.
- No music bed: audio/music/ has no Bil-committed track. Missing mood: a
  playful, upbeat bed.

## Drive

- Folder "NW Short 02 - Charge Your Phone Overnight" — https://drive.google.com/drive/folders/1C-B0rKucUWql22HNo46yj4nlVHQlEYfi
- v2 MP4 + metadata.md (updated in place) uploaded; v1 files stay in the folder.
