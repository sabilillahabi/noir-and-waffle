# Short 06 — Metadata

## Title

Is It Safe to Swallow Gum? (26 characters)

## Description

Waffle gulps a wad of gum on a park bench. Noir explains why one piece
usually passes through, why the seven-year story is a myth,
and what to do instead. Part of the Is It Actually Safe to...? series.
Sources: Hull University Teaching Hospitals NHS Trust, "Swallowed
Objects" (https://www.hey.nhs.uk/patient-leaflet/swallowed-objects/);
MedlinePlus, "Bezoar" (https://medlineplus.gov/ency/article/001582.htm);
NHS North West London ICB, "Recurrent Abdominal Pain in Children"
(https://www.nwlondonicb.nhs.uk/download_file/view/3162/889); FDA,
"Paws Off Xylitol; It's Dangerous for Dogs"
(https://www.fda.gov/consumers/consumer-updates/paws-xylitol-its-dangerous-dogs).

## Sources

- Hull University Teaching Hospitals NHS Trust, "Swallowed Objects" —
  "Nearly all swallowed objects will pass through the digestive system
  without causing any harm, including those with sharp edges." / "Once
  a swallowed object has passed this point, it is very unlikely to
  cause any problems. It probably will not even be noticed when it is
  passed in the stool (poo)." / "Children often explore objects by
  putting them in their mouths. Please ensure that you keep any small
  objects away from children and supervise them closely."
  https://www.hey.nhs.uk/patient-leaflet/swallowed-objects/
- MedlinePlus Medical Encyclopedia, "Bezoar" — "A bezoar is a ball of
  swallowed foreign material most often composed of hair or fiber. It
  collects in the stomach and fails to pass through the intestines." /
  "Chewing on or eating hair or fuzzy materials (or indigestible
  materials such as plastic bags) can lead to the formation of a
  bezoar."
  https://medlineplus.gov/ency/article/001582.htm
- NHS North West London ICB, "Recurrent Abdominal Pain in Children" —
  "Bezoar (a ball of swallowed material that gets stuck in the
  intestines). This is fairly unusual now. In the nineteenth century,
  chewing gum was a culprit."
  https://www.nwlondonicb.nhs.uk/download_file/view/3162/889
- FDA, "Paws Off Xylitol; It's Dangerous for Dogs" — "Sugarless gum
  may contain xylitol, a class of sweetener known as sugar alcohol.
  Xylitol is present in many products and foods for human use, but can
  have devastating effects on your pet." / "Over the past several
  years, the Center for Veterinary Medicine at the U.S. Food and Drug
  Administration has received several reports — many of which pertained
  to chewing gum — of dogs being poisoned by xylitol."
  https://www.fda.gov/consumers/consumer-updates/paws-xylitol-its-dangerous-dogs

Note: no page on BRIEF.md's allowed list states the seven-year figure
verbatim (the Mayo Clinic FAQ does, but Mayo Clinic is not on the
allowed list, so it is NOT cited). The myth-bust in line 3 rests on
the NHS swallowed-objects leaflet: nearly all swallowed objects pass
through the digestive system without harm and are passed in the stool,
which directly contradicts a seven-year stay. No other numbers are
used.

## Audio log

| File | Source | License |
|---|---|---|
| narration (Varo, gemini-3.8-flash-tts) | Gemini TTS | Generated |
| sfx_gulp_synth.wav | synthesized, original | Original |
| sfx_pop_synth.wav | synthesized, original | Original |
| sfx_boing_synth.wav | synthesized, original | Original |

No music bed: audio/music/ has no Bil-committed track. Missing mood: a
playful, upbeat bed.

## Pinned comment

What should Waffle chew next? Tell us in the comments.

## Threads post

Waffle swallowed his gum.

No, it does not stay in there for seven years. Your gut just pushes it through. But a lot can clump and block it.

Keep it from kids. Real dogs are different. Sugar-free gum with xylitol is an emergency. Call a vet.

Wrapper for the next piece. Boring. Safe.

## v1 notes (prep, 2026-11-27)

- Script: 98 words, 10 lines (H + F + 2-9). Narration Varo, 1/10:
  line09 reused from Short 01 (identical line, 1.81 s, real
  word-times). All 9 other lines (H, F, 02-08) hit Gemini TTS 429s at
  ~04:0x WIB 2026-11-27 — the quota was fully exhausted, all 9
  attempts 429'd with no window. Re-record those 9 lines, trim +
  atempo, Whisper them, and rebuild timeline.json + word-times.json
  before assembly. Timeline.json is PARTIAL (9 lines estimated at
  165 wpm, evenly spaced word timings); estimated pace 165.0 wpm,
  speech 35.63 s, narration ends ~38.83 s. Line 09 sigh captioned
  "Ugh," (Short 01/02/03/04/05 precedent).
- SFX: gulp (NEW synthesized two-blip descending sweep 380->140 Hz +
  260->110 Hz + soft thump, 0.45 s) at 1.0 s and 14.0 s (Shot 4's K10
  reuse); pop + boing copied from Short 05 (both "synthesized,
  original") at 26.5 s and 38.4 s (boing is a PLACEHOLDER — move it to
  line09's "again" once the timeline is real, estimated "again" at
  38.44 s).
- Drawings: 30 unique (Batch A 15, Batch B 15), same slot pattern as
  Shorts 02-05. Location: a NEW sunny park bench (no prior park
  keyframe; Short 06's own K1 is the location reference). SFX words
  on-image: GULP only (shots 1 and 4).
- Upload: Sun 6 Dec 2026 00:00 WIB.

## v2 notes (fix pass, 2026-11-28)

- Script trimmed 98 to 89 words (line 2 "straight", line 3 "in there"
  + "just", line 4 "whole", line 5 "up" + "it", line 6 "first", line 7
  "real" — filler only, no sourced fact and no punchline cut; every
  trimmed line is a clean subset of the v1 wording). Pace 161.0 wpm
  REAL on explanation lines 2-7 (63 words / 23.47 s); punchline
  excluded. Duration follows the new narration: 38.0 s (114 slots),
  speech 33.34 s, narration ends 36.54 s, tail 1.46 s.
- Narration rebuilt from the raw recordings: lines 02-08 re-cut at
  Whisper word boundaries (0.01 s pads, atrim in the filter chain,
  never silenceremove); lineH + lineF reused from v1; line09 reused
  from Short 01 v4 (identical line). 0 re-recorded, 0 TTS 429s.
  atempo: line02 1.15x (clamped), line03 1.107x, line04 0.947x,
  line05 0.933x, line06 0.949x, line07 1.15x (clamped), line08 1.0x
  (punchline, never lifted, never gap-compressed; pauses 0.56 s
  before "Boring." and 0.38 s between "Boring." and "Safe." from the
  raw read). All rebuilt lines in the healthy -18 to -25 dB mean band
  (line03 -25.1 dB after the same +1 dB flat gain as v1). Whisper
  hallucinated the dropped words in the 0.15 s splice silences
  ("for"/"whole"/"up"/"first"/"real") — RMS in those gaps is -26 to
  -45 dB (pad tails only, no speech), so the words are NOT in the
  audio; same class as the v1 "Just" hallucination. Whisper word
  timings match the computed word-times within ~0.05 s on every line.
- SFX re-timed to the v2 timeline: gulp 1.0 s (unchanged) + 13.0 s
  (was 14.0 s; lands on line03's "pushes it through", 12.41-13.24 s,
  on Shot 4's K10 reuse); pop 24.6 s (was 26.5 s; lands on line06's
  "swallow", 24.41-24.83 s, on the K5f top-down shot); boing 36.2 s
  (was 38.2 s; lands on line09's "again" at 36.16 s).
- Drawings: same 30, same order, same shot-to-line mapping; schedule
  re-allocated to 114 slots (shot 1: 6, 2: 20, 3: 9, 4: 14, 5: 31,
  6: 13, 7: 12, 8: 9). Longest same-framing run 13 slots (4.33 s,
  slots 47-59); longest hold K1d 6 slots (2.0 s). K5c/K5e/K5g are
  Batch C redos (flow-prompts.md): both characters ON the bench as in
  K5/K5b, hub-and-spoke edits of K5, same poses — the v1 frames must
  be replaced before assembly.
- Caption fix: "once can clump" (17.61-19.01 s) needs NO lift in v2 —
  the re-time moved it onto the on-bench K5b (slots 53-56), where the
  default MarginV 420 sits over the bench seat, clear of both faces
  (verified at full size); the v1 PARTIAL came from the ground-level
  K5c framing, which the Batch C redo removes. "And xylitol can"
  (28.68-29.92 s, K9 + K6d) is lifted to the TOP of the frame
  (MarginV 1500, CAPTION_LIFT in assemble-stopmotion.py): the K9
  close-up fills the whole frame, and a full-size simulation showed
  MarginV 720 puts the text over Waffle's mouth and nose (worse than
  the default) while MarginV 420 grazes the chin/collar — only the
  top (over trees/starburst) is clear of the face. Verify both at QA
  at full size.
- Threads post pasted verbatim from Bil's fix-pass order (2026-11-28).
- No music bed: audio/music/ has no Bil-committed track. Missing
  mood: a playful, upbeat bed.
- Upload: Sun 6 Dec 2026 00:00 WIB (upload the v2).

## v1 FINAL (2026-11-28 ~11:10 WIB)

- FINAL: 41.0 s, 1080x1920, 30 fps, 23,027,434 B (22.0 MB), measured −14.07 LUFS / TP −1.31 dBTP / LRA 4.80. QA.md all PASS except ONE PARTIAL (captions off faces): "once can clump" (19.31–20.79 s, 1.48 s) crosses Waffle's eyes + muzzle in K5c; "And xylitol can" (31.39–32.23 s, 0.84 s) brushes Waffle's chin in K9. Moving captions lower would hit the Shorts bottom UI (same class as Short 01 v4's K7b and Short 03's K5f PARTIALs).
- Narration 10/10 REAL: 166.3 wpm, speech 35.354 s, narration ends 38.554 s. LineH mean −12.6 dB HOT (a shout) but did NOT dominate the mix. Boing at 38.2 s (lands on line09's "again" at 38.17 s).
- Drawings 30/30, 0 pose redos. Total generation ≈ 11 h 07 min (mostly Flow throttle waits; 12 consecutive blocks Fri, then the throttle cleared overnight and allowed ~4 per burst: 4 Sat morning + 2 late morning). STAGING QUIRK: K5c/K5e both characters on the ground in front of the bench, K5g Noir on the ground / Waffle on the bench, vs K5/K5b both ON the bench — visible jumps at slots 61, 73, 81; pose lines met; Bil's keep-or-regenerate call needed.
- Drive folder "NW Short 06 - Swallow Gum" ID 1pkyluTUOn-gxxWAwxNn64RmMQlsNcVEn. Upload Sun 6 Dec 2026 00:00 WIB.

## v3 notes (Bil's review fix, 2026-11-30)

- Script: 90 words (v2 89). Line 2 now "Short answer? Yes. One
  regular piece usually passes through." ("regular" establishes
  Waffle's gum is NOT sugar-free); line 5 dropped "at once"; line 6
  dropped "little"; line 7 is Bil's exact wording: "Real dogs are
  different. Sugar-free gum with xylitol is an emergency. Call a
  vet." (FDA "Paws Off Xylitol"). Threads post updated to match
  (FDA line kept).
- Narration: line02 + line07 re-recorded (Varo, deadpan, Whisper
  word-exact); line05/line06 re-cut from raw dropping the cut words;
  word-times.json rebuilt with SCRIPT words (Whisper hallucinated
  the dropped words in splice silences — RMS proves them absent).
  timeline.json rebuilt (0.30 s gaps, hook 0.5 s; narration ends
  37.134 s; pace 159.6 wpm on lines 2-7). Fades: 12 ms on all 10
  lines, 81 joints; only remaining hard joint is lineH "is->going"
  (0.070, unchanged v1 hook line, natural contiguous onset).
  Bil's three named hard cuts (14.8/23.6/30.9 s) all fixed. SFX
  re-timed with 20 ms fade-outs: gulp 1.0 + 13.8 s, pop 24.4 s,
  boing 36.75 s (ends 37.45 s, inside the 38.0 s video).
- Slot re-time: total stays 114 slots / 38.0 s; Shots 3-5 shift +2
  slots (line02 grew +0.786 s); K2d holds 4 slots (24-27); K5g
  trimmed 5->3 (77-79) so Shot 6 keeps the v2 xylitol-caption
  mapping (K9 86-88 + K6d 89-92). CAPTION_LIFT key now
  "xylitol is an": 1500. Tail is 0.87 s (v2: 1.46 s).
- Drawings: Batch D, 13 redos (5 fresh keyframes K2, K4, K5, K6, K7
  + 8 edits K4e, K5b, K5c, K5e, K5f, K5g, K6d, K7b), all locked to
  K1: LIGHT wooden bench, bin beside it, same path/trees, Noir on
  the PATH (ground), Waffle ON the bench. Fixes the v1/v2 bench
  drift (dark heavy bench in K2/K4/K4e/K5/K5b; far bench + Waffle
  on ground in K6/K6d/K7/K7b; Noir ON the bench in K5/K5b/K5c/
  K5e/K5g). Wrapper in K5f/K7/K7b says "regular" in small plain
  letters (Bil's explicit exception to the no-on-image-text rule);
  K7d's wrapper stays blank. All 13 verified by me side by side
  vs K1 + pose lines before installing; 1 redo (K5f attempt 1 was
  a wide shot, not a close-up). Flow note: verbatim "Same shot as
  NEW K4/K5..." prompts land as in-place edits of the base asset
  (History entry 2) — frame prompts as "Generate a new image in
  the same shot as..." for separate tiles. v2 frames backed up in
  frames-sm/v2-bench-drift/.
- Upload: Sun 6 Dec 2026 00:00 WIB (upload the v3).

## v3 FINAL (2026-11-30 ~15:00 WIB)

- FINAL: 38.0 s, 1080x1920, 30 fps, 22,332,649 B (21.3 MB),
  measured -14.03 LUFS / TP -1.38 dBTP / LRA 5.20. QA full PASS:
  technical, drawings (13/13 Batch D in place), captions (all
  checked at full size — "xylitol is an" lifted to 1500, clear of
  the K9 face; "clump and block" on K5b, "Sugar-free gum with" on
  K6b, "Call a vet." on K7, "Boring."/"Safe." on K7d, all clear
  of faces at default MarginV), loop (hook K10 -> tail K1d, 0.87 s).
- Quirks (all accepted, no redo): K7/K7b have a blank warm-paper
  band across the bottom ~25% of the frame (captions sit above it
  on the path, fine); K5g keeps the raised paw from K5 (held pose
  across the shot, fine); K4e's starburst is empty (prompt said
  no text — K4 carries the GULP word); K6b's raised paw reads
  slightly claw-like (v2 drawing, unchanged).
- Drive: v3 MP4 ID 1sGHWP4pO56xwpd6iG3Cp9IH1_cF6NElA (22,332,649 B
  verified); contact-sheet-v3.jpg ID
  1mt0-yw8z19olPdDUK3hTjTlqDQsL2Osg (1,346,556 B verified).
  Folder "NW Short 06 - Swallow Gum" ID
  1pkyluTUOn-gxxWAwxNn64RmMQlsNcVEn. Upload Sun 6 Dec 2026
  00:00 WIB.
