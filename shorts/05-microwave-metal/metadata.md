# Short 05 — Metadata

## Title

Is It Safe to Microwave Metal? (29 characters)

## Description

Waffle puts a fork in the microwave. Noir explains why metal sparks,
what to take out, and how to reheat the food safely instead.

## Sources

- USDA FSIS, "Microwave Ovens and Food Safety" — "Microwaves cannot
  pass through metal but are absorbed by food." / NOT SAFE TO USE:
  "Metal pans." / "China with metallic paint or trim." / "Chinese
  'take-out' containers with metal handles." / "Metal 'twist ties' on
  package wrapping." / "Food completely wrapped in aluminum foil." /
  "What is 'arcing'? Arcing (pronounced 'AR-king') is sparks inside the
  microwave oven caused when microwaves react to gold paint on dishes,
  twist ties and other metallic materials." / "Whatever the cause, turn
  off the oven immediately to end the sparks. Prolonged arcing can
  damage the oven and/or the utensil." / "Remove the offending utensil
  or food from the oven and either substitute a microwave-safe utensil
  or cook the food by other methods." / "Always consult the owner's
  manual of your microwave oven and heed the manufacturer's
  recommendations for the use of aluminum foil. It can be safe to use
  small amounts of aluminum foil in a microwave oven." / "Use new,
  smooth foil only. Wrinkled foil can cause arcing (sparks)." / SAFE TO
  USE: "Heatproof glass (such as Pyrex, Anchor Hocking, etc.)" and
  "Glass-ceramic (such as Corning Ware)." / "Only use cookware that is
  specially manufactured for use in the microwave oven."
  https://permanent.fdlp.gov/websites/fsisusdagov/www.fsis.usda.gov/wps/wcm/connect/b1539e27-362d-4a32-84f4-334aa0870b7a/Microwave_Ovens_and_Food_Safety.pdf-MOD=AJPERES.pdf
- FDA, "Microwave Ovens" — "Microwaves... are reflected by metal; they
  pass through glass, paper, plastic, and similar materials; and they
  are absorbed by foods." / "Generally, metal pans or aluminum foil
  should also not be used in a microwave oven, as the microwaves are
  reflected off these materials causing the food to cook unevenly and
  possibly damaging the oven." / "Glass, paper, ceramic, or plastic
  containers are used in microwave cooking because microwaves pass
  through these materials." / "Use microwave safe cookware specially
  manufactured for use in the microwave oven." / "Follow the
  manufacturer's instruction manual for recommended operating procedures
  and safety precautions for your oven model."
  https://www.fda.gov/radiation-emitting-products/resources-you-radiation-emitting-products/microwave-ovens

Note: the script does NOT say all metal always sparks. The USDA says
arcing is sparks caused when microwaves react to metallic materials, and
the FDA says metal pans or foil generally should not be used. Line 3
keeps "sparks can damage the oven" (not "will damage") per the USDA's
"Prolonged arcing can damage the oven and/or the utensil." Line 6 states
the foil exception exactly as the USDA frames it: small amounts of foil
can be safe when the owner's manual allows it. No wattage numbers, no
temperatures, no other numbers are used.

## Audio log

| File | Source | License |
|---|---|---|
| narration (Varo, gemini-3.8-flash-tts) | Gemini TTS | Generated |
| sfx_zap_synth.wav | synthesized, original | Original |
| sfx_pop_synth.wav | synthesized, original | Original |
| sfx_boing_synth.wav | synthesized, original | Original |

No music bed: audio/music/ has no Bil-committed track. Missing mood: a
playful, upbeat bed.

## Pinned comment

What should Waffle take out of the microwave next? Tell us in the comments.

## Threads post

[Placeholder: Claude writes this.]

## v1 notes (2026-11-27 ~04:0x WIB, FINAL)

- FINAL: 41.0 s, 1080x1920, 30 fps, 18,675,262 B (17.8 MB), measured −13.99 LUFS / TP −1.51 dBTP / LRA 5.50. QA.md FULL PASS, no PARTIAL. Upload Sat 5 Dec 2026 00:00 WIB.
- Script: 98 words, 10 lines. Narration 10/10, Varo, speech 35.36 s, pace 166.3 wpm (in band), narration ends 38.56 s. Line06 recorded last at 04:00 WIB (1.06x, 4.04 s, -20.7 dB) after the flaky quota recovered; line04 at 03:51 WIB (1.15x clamped from 1.23x, 4.70 s, -24.8 dB); line02 at 03:53 WIB (1.13x, 3.31 s, -21.2 dB). All Whisper-verified. LineH mean -14.7 dB is hot (a shout, same class as Short 04 lineH at -16.5 dB); the rest -19.8 to -24.8 dB.
- Drawings: 30 unique, 30 generations, 1 pose redo (K7b — attempt 1 had Waffle standing upright; only attempt 2 downloaded). Batch A 50 min, Batch B 4 h 29 min (mostly Flow "unusual activity" flag waits; K5e took 8 submissions). Total generation ≈ 5 h 19 min.
- SFX: zap 1.0 s + 14.0 s, pop 26.5 s, boing moved 36.5 s → 38.1 s (lands on line09's "again" at 38.13 s).
- Quirks accepted: pug face in the microwave window in K1 is Waffle's reflection (same as Short 01); K4's small yellow "ZAP" in the faint starburst (allowed, matches the SFX). No music bed (audio/music/ empty; missing mood: playful, upbeat bed).
- Per-second RMS of the muxed file verified: narration 0-38 s, 39-40 s silent loop tail. 38 s reads -12.0 dB (boing + "again" together); TP -1.51 dBTP, no clipping.
- LESSON: the word-times.json had MIXED formats again — normalize to {"lineId": {"words": [{"w","s","e"}]}} before assembly (done for Short 05).

## v1 notes (prep, 2026-11-26)

- Script: 98 words, 10 lines (H + F + 2-9). Narration Varo, 5/10 lines
  recorded (H, F, 05, 08 + line09 reused from Short 01, identical
  line); lines 02, 03, 04, 06, 07 hit Gemini TTS 429s at ~22:20 WIB
  (the quota is flaky: a few requests get through, then it 429s again)
  and were NOT recorded. Re-record those 5 lines, trim + atempo,
  Whisper them, and rebuild timeline.json + word-times.json before
  assembly. Timeline.json is PARTIAL (5 lines estimated at 165 wpm);
  estimated pace 168.3 wpm, speech 34.94 s, narration ends ~38.14 s.
- Per-line atempo (recorded lines): lineH 1.0x (189 wpm, sudden alarm,
  no lift — a fast shout is the delivery, same as Short 01/03/04);
  lineF 0.85x (175 wpm, was 206 wpm at 1.0x); line05 0.92x (165 wpm);
  line08 gap-compressed + 1.15x (169 wpm, was 89 wpm raw — long
  inter-phrase gaps, same as Short 02/04 line08). Levels: lineH mean
  -14.7 dB (hot — a shout, same class as Short 04 lineH at -16.5 dB);
  the rest -20.3 to -22.6 dB. All 4 recorded lines Whisper-verified
  word-for-word against the script (line08 "spar"/"sick" are Whisper
  mishearings of "sparks."/"Safe." at 1.15x — the raw recording heard
  them correctly). Line 09 sigh captioned "Ugh," (Short 01/02/03/04
  precedent).
- SFX: zap (NEW synthesized descending sweep 2500->150 Hz + noise
  crackle, 0.45 s) at 1.0 s and 14.0 s (Shot 4's K10 reuse); pop +
  boing copied from Short 04 (both "synthesized, original") at 26.5 s
  and 36.5 s (both estimated from the partial timeline — re-check
  against the final timeline before assembly).
- Drawings: 30 unique (Batch A 15, Batch B 15), same slot pattern as
  Shorts 02-04. Location: the same bright daytime kitchen as Short 01
  (Short 01's K1.jpg is the location reference; Short 05's own K1 is a
  fresh generation with a fork in leftovers). SFX words on-image: ZAP
  only (shots 1 and 4).
- Upload: Sat 5 Dec 2026 00:00 WIB.
