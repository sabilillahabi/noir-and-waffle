# Short 03 — Production report (v1, 2026-11-26)

## Final

**"Is It Safe to Reheat Rice?"** — 41.0 s, 1080x1920, 30 fps,
H.264 + AAC, 20,872,742 B (19.9 MB), **-14.03 LUFS / TP -1.57 dBTP / LRA 3.60**
(measured on the muxed file). 44 caption events. Narration 99 words,
167.3 wpm, ends 38.71 s; the loop shot runs to 41.0 s (last ~2 s silent,
same as Short 01 v4 and Short 02 v1).

File: `output-sm/Noir and Waffle - Short 03 Reheat Rice - STOPMOTION.mp4`

## What was made

- Script: 10 lines (H + F + 2-9), beat order Hook/Foreshadow/Short answer/Why/
  Solution/Bonus fact/Rescue/Loop. Hook opens on the rice bowl with a
  cartoon stink cloud (K10/K10b) then Waffle's sniffing close-up (K9),
  Noir's warning "Stop. That rice sat out all night." (sudden alarm),
  then cuts back to the wide kitchen. Foreshadow right after the hook;
  payoff is line 6 (overnight rice goes in the bin).
- Sources verified on the actual official pages: NHS "Starchy foods and
  carbohydrates", UK FSA SFBB Rice PDF, USDA FSIS "Leftovers and Food
  Safety" (line 7 bonus-fact contrast only). All listed in metadata.md.
  Editorial decision: "Bacillus cereus" is NOT named in the script — the
  NHS and FSA pages verified do not name it (they say "spores of some
  food poisoning bugs" / "a type of harmful bacteria"); the name comes
  from sources not on BRIEF.md's allowed list. The script says "spores"
  and the sources back it.
- Drawings: **30 unique** (target 30-36), **32 completed generations**
  (3 pose redos: K3b, K5c, K1d). Batch A (16:12-17:06 WIB, 53 min):
  15 drawings, 17 generations. Batch B (17:09-19:35 WIB, 2 h 25 min):
  15 drawings, 15 completed generations — much slower because Flow
  threw "Something went wrong" errors (K7, 4 attempts) and an
  "unusual activity" flag (K7b 4x, K8c 1x, K7d 1x, K1d 1x), each
  cleared by a wait (5-15 min) plus a page reload. Total generation
  time: ~3 h 18 min. Render time: ~1 min (plus a re-render after the
  line08 audio fix, ~1 min).
- Narration: Varo, 10/10 lines recorded. **line07 hit a Gemini TTS 429**
  at ~16:00 WIB — stopped immediately per the 429 rule, no retry;
  re-recorded successfully ~17:07 WIB (quota back), Whisper verified
  10/10 words, timeline rebuilt. **line08 was rebuilt by hand**: the
  prep agent's gap-compressed version came out 20 dB too hot (mean
  -1.0 dB vs -18 to -25 dB for every other line), which made the first
  assembled mix nearly inaudible for 0-32 s (only line08 at full
  volume). I re-spliced line08 from the raw recording (tight word cuts,
  0.15 s gaps, no gain change) + atempo 1.15x, re-Whispered it, and
  rebuilt the timeline. Final: 99 words, 35.51 s speech, 167.3 wpm.
  Pace fixes: lineH 1.0x (sudden alarm); line04 0.85x (was 243 wpm at
  1.15x); line08 gap-compressed + 1.15x (was 92 wpm, now 2.92 s).
- SFX: stink = new synthesized descending slide whistle (1200-380 Hz,
  1.0 s) at 1.0 s; pop + boing copied from Short 02 (both "synthesized,
  original") at 26.5 s and 38.3 s. No music bed: audio/music/ has no
  Bil-committed track. Missing mood: a playful, upbeat bed.
- Captions: DejaVu Sans Bold 80 px (cap height ~58 px = 3.0% of 1920),
  bold white, thick black outline, safe zone. Opening question same
  size, 2 lines, top of the safe zone. On close-ups the captions sit
  below the chin (MarginV 420).
- Threads post: placeholder (Claude writes it).

## QA (QA.md, full checklist)

**All PASS except one PARTIAL** (captions off faces, see below).
Technical: 41.0 s (35-50 s), 19.9 MB (<50 MB), 30 fps, 1080x1920,
H.264, -14.03 LUFS. Story: beat order correct, foreshadow at 3.08 s
(2-4 s) with payoff at line 6, slapstick harmless, Noir never claims
a profession, every claim sourced, no CTA, framing changes at least
every 5 s (longest single-framing stretch 4.67 s), 3+ close-up
keyframes (K10 hazard, K9 Waffle, K8 Noir), loop works. Text: title
exact search wording (27 chars), captions 2-4 words at 3%, same size
as the question, safe zone. No on-image text except POP (K5f, matching
the SFX). Sources/audio: every claim in metadata.md; SFX-only audio
log. Drawings: pose list in shotlist.md, every drawing matched its
line, redo count logged; K8/K8b/K8c verified side by side with
noir_expressions.jpg, no drift toward realism; Noir ~1.6x Waffle;
visible thick oil pastel strokes; Noir reads clearly against the
bright kitchen.

**PARTIAL — captions off faces:** in the K5f top-down shot, the caption
"Overnight rice goes" (26.40-27.36 s) crosses Waffle's forehead and
right eye for ~0.6 s (26.40-27.00 s, while K5f is on screen). Moving
captions lower would hit the Shorts bottom UI. Same class of issue as
Short 01 v4's K7b muzzle overlap (accepted there). The f34.5 frame
shows no caption only because it falls in a 0.18 s gap between "rice,"
(ends 34.40 s) and "steaming" (starts 34.58 s) — the captions are all
present in captions.ass.

## Known quirks (accepted, disclosed)

1. A pug face appears in the microwave window in K5b, K5c and K5e.
   It reads as Waffle's reflection in the microwave glass, not a second
   character — same accepted quirk as Short 01 (K2/K2d/K3/K4e).
2. K7 and K7b are very similar framings (Noir at the microwave with the
   bowl going in vs coming out). The pose lines are met; the difference
   is the bowl's position and the steam.
3. K6b: the raised paw is large and central with Noir's face also in
   frame. Accepted.
4. K5g: Noir's paws together at his chest read as dusting. Accepted.
5. K2b: Noir's eyes read wider than the half-closed ideal mid-speech.
   Accepted (same as Short 02's K5b).
6. Line 09 starts 0.71 s before the Loop shot (slot 113 = 37.67 s), so
   its first word ("Ugh,") plays over K7d — the sigh over Waffle eating
   the rice. Accepted.
7. Last ~2 s silent (narration ends 38.71 s, loop shot runs to 41.0 s).
   Same as Short 01 v4 and Short 02 v1.
8. No music bed (SFX only); playful/upbeat mood missing until Bil
   commits a track to audio/music/.

## Files

- `shorts/03-reheat-rice/` — script.md, shotlist.md, flow-prompts.md,
  assemble-stopmotion.py, metadata.md, report.md, narration/ (10 line
  .txt + .wav, 4 style files, atempo115/ with timeline.json +
  word-times.json + trims.json), audio/sfx/ (stink, pop, boing),
  frames-sm/ (30 drawings + contact sheets), output-sm/ (final MP4,
  video-only.mp4, mixed.wav, captions.ass, qa-frames/).
- Flow collection: "NW Short 03 - Reheat Rice"
  https://flow.google.com/project/facbc41c-fc62-4d26-822c-37302e99b591/collection/c8a0c674-44e3-4f8a-92c4-7bdb4a87d946
- Drive folder: "NW Short 03 - Reheat Rice"
  https://drive.google.com/drive/folders/1bFQ8z_WOo7pvb8WatwBqRVBT-QipQoHW
- Upload: Thu 3 Dec 2026 00:00 WIB.

---

# Short 03 — Fix pass (v2, 2026-11-28)

## Final

**"Is It Safe to Reheat Rice?"** — 39.0 s, 1080x1920, 30 fps,
H.264 + AAC, 20,070,251 B (19.1 MB), **-14.04 LUFS / TP -1.43 dBTP / LRA 3.60**
(measured on the muxed file). 39 caption events. Narration 89 words, 160.1 wpm
(real, explanation lines; punchline + hook excluded), ends 37.54 s; the loop
shot runs to 39.0 s (last ~1.5 s silent).

File: `output-sm/Noir and Waffle - Short 03 Reheat Rice - STOPMOTION.mp4`
(uploaded as "...STOPMOTION v2.mp4"; v1 stays in the Drive folder).

## What changed (A0+A+B, repo HEAD 5fb6f63)

- Script trimmed 99 -> 89 words (-10): F dropped "here"; line 2 dropped
  "it", "was", "and"; line 3 dropped "wake up and"; line 5 dropped "it",
  "it's"; line 7 dropped "Most". No sourced fact and no punchline cut.
  "Bacillus cereus" still not named (the NHS/FSA pages do not name it).
- Narration rebuilt from the v1 raw recordings (6 re-cut, 4 reused,
  0 re-recorded, 0 TTS calls, no 429s). Atempo never above 1.15x; no gap
  compression anywhere. Line08 punchline at 1.0x with real pauses:
  0.30 s before "Boring.", 0.46 s between "Boring." and "Safe."
  (Whisper word times). All rebuilt lines Whisper-verified word-for-word
  and volumedetect-verified in the healthy -18 to -25 dB band (no
  normalizer/loudnorm/gain change anywhere — the v1 lesson).
- Drawings re-timed to the new timeline: same 30 drawings, same order, same
  shot->line mapping; holds re-allocated (117 slots, 39.0 s).
- Batch C kitchen redos (Flow, 2026-11-28, all 4 on the first attempt, no
  throttle flag): K2b, K2d, K5c, K5e redone as hub-and-spoke edits of their
  shot keyframes with Short 03's own K1 as the location reference — all 4 now
  in the WOOD kitchen, same poses. The v1 white-kitchen files are backed up
  in frames-sm/v1-white-kitchen/. Verified by me: SHA differs from v1, wood
  kitchen in all 4, poses match shotlist.md, no on-image text.
- Caption fix (found at QA, not in the brief): the v2 re-time moved both
  line-6 events ("Overnight rice goes", "in the bin.") onto the K5f top-down
  shot, where they crossed Waffle's forehead and right eye for ~1.5 s —
  worse than the v1 PARTIAL (~0.6 s). Fixed in assemble-stopmotion.py with
  a per-event MarginV lift (720 instead of 420) for those two events only;
  verified at full size: both captions now sit over the floor tiles, clear
  of Waffle's face.
- SFX re-timed: stink 1.0 s (unchanged), pop 26.5 -> 25.5 s (lands mid-K5f,
  just before "bin." ends at 25.81 s), boing 38.3 -> 37.1 s (lands on
  line09's "again" at 37.09 s).
- Threads post pasted verbatim into metadata.md (replaces the placeholder).

## QA (v2, full QA.md run by me)

- QA.md FULL PASS, no PARTIAL. The v1 PARTIAL (caption crossing Waffle's
  face in K5f) is FIXED, and the location defect (4 drawings in the wrong
  kitchen) is FIXED.
- New punchline item passes: line08 at 1.0x with real pauses between
  one-word beats, no gap compression.
- Per-second RMS of the muxed file verified: narration present 0-37 s at
  -11.7 to -21.8 dB, 38 s silent (loop tail). 37 s reads -11.7 dB — the
  boing SFX + "again" together; TP -1.43 dBTP, no clipping.
- QA frames viewed (0.5/2.5/5.5/6.8/9.5/12.5/16.5/18.5/23.5/24.7/25.5/28.5/
  31.5/33.5/35.5/37.5 s): hook opens on the steaming rice bowl + "Stop.";
  foreshadow inside 2-4 s; all 4 redrawn drawings in the wood kitchen;
  captions 2-4 words, off faces, safe zone; framing changes at least every
  5 s; 3+ close-up keyframes; loop works. The 31.5/33.5/35.5 s frames have
  no caption — 0.30-0.32 s inter-line gaps, not missing captions.
- No music bed: audio/music/ has no Bil-committed track. Missing mood: a
  playful, upbeat bed.

## Drive

- Folder "NW Short 03 - Reheat Rice" — https://drive.google.com/drive/folders/1bFQ8z_WOo7pvb8WatwBqRVBT-QipQoHW
- v2 MP4 + contact sheet v2 + metadata.md (updated in place) uploaded; v1 files stay in the folder.
