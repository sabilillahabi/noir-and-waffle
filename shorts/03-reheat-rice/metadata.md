# Short 03 — Metadata

## Title

Is It Safe to Reheat Rice? (27 characters)

## Description

Waffle sniffs a bowl of rice that sat on the counter overnight. Noir
explains why reheating can't save it, and how to store and reheat rice
properly.

## Sources

- NHS, "Starchy foods and carbohydrates" — "the spores of some food poisoning bugs can survive cooking." / "If cooked rice or grains are left standing at room temperature, the spores can germinate. The bacteria multiply and produce toxins that make you be sick (vomit) and have diarrhoea. Reheating food will not get rid of these toxins." / "cool them within 1 hour of cooking and keep them refrigerated" / "throw away any rice and grains that have been left at room temperature overnight." / "refrigerate it within 1 hour and eat it within 24 hours." / "Rice should be reheated thoroughly, reaching a core temperature of 70C for 2 minutes (or equivalent) so it's steaming hot throughout." / "Rice should not be reheated more than once." https://www.nhs.uk/live-well/eat-well/food-types/starchy-foods-and-carbohydrates/
- UK FSA, SFBB Rice — "Rice can contain spores from a type of harmful bacteria. If cooked rice is left at room temperature, the bacteria could start growing again from the spores. These bacteria will multiply and may produce toxins (poisons) that cause food poisoning. Reheating will not get rid of these." / "chill down rice as quickly as possible, ideally within one hour." / "keep it in the fridge until it is used and use within one day." / "make sure it is very hot (steaming) all the way through. Do not reheat rice more than once." / "If cooked rice has not been kept very hot or properly chilled, throw the rice away." https://webarchive.nationalarchives.gov.uk/ukgwa/20201010091010mp_/http://www.food.gov.uk/sites/default/files/media/document/sfbb-chinese-rice.pdf
- USDA FSIS, "Leftovers and Food Safety" — "Leftovers can be kept in the refrigerator for 3 to 4 days." https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/leftovers-and-food-safety

Note: "Bacillus cereus" is not named in the script. The NHS and FSA
pages verified do not name it; the name comes from sources not on
BRIEF.md's allowed list. The script says "spores" and the sources back
it.

## Audio log

| File | Source | License |
|---|---|---|
| narration (Varo, gemini-3.8-flash-tts) | Gemini TTS | Generated |
| sfx_stink_synth.wav | synthesized, original | Original |
| sfx_pop_synth.wav | synthesized, original | Original |
| sfx_boing_synth.wav | synthesized, original | Original |

No music bed: audio/music/ has no Bil-committed track. Missing mood: a
playful, upbeat bed.

## Pinned comment

What leftover should Waffle reheat next? Tell us in the comments.

## Threads post

[Placeholder: Claude writes this.]

## v1 notes (prep, 2026-11-26)

- Script: 99 words, 10 lines (H + F + 2-9). Narration Varo, 9/10 lines
  recorded; line 07 (Bonus fact) hit a Gemini TTS 429 at 09:00 WIB and
  was NOT recorded — its duration (3.60 s) and word timings in
  timeline.json / word-times.json are ESTIMATED placeholders. Re-record
  line 07, trim + atempo 1.15x, Whisper it, and rebuild the timeline
  before assembly.
- Pace (with the line 07 estimate): 164 wpm, speech 36.14 s, narration
  ends 39.34 s, tail 1.66 s. Per-line atempo: lineH 1.0x (sudden alarm,
  184 wpm, no lift), lineF 1.15x, line02 1.0x (169 wpm), line03 1.0x
  (170 wpm), line04 0.85x (179 wpm, was 243 wpm at 1.15x), line05 1.15x,
  line06 1.15x, line08 gap-compressed to 0.15 s gaps + 1.15x (118 wpm),
  line09 1.15x. Line 09 sigh captioned "Ugh," (Short 01/02 precedent;
  Whisper heard "Huh,"). Line 08 word timings reconstructed by hand from
  the clean raw-Whisper timings (the gap-compressed audio confused
  Whisper); the script words and timings were verified against the raw
  recording.
- SFX: stink (new synthesized descending slide whistle, 1.0 s) at 1.0 s;
  pop + boing copied from Short 02 (both "synthesized, original") at
  26.5 s and 38.3 s.
- Drawings: 30 unique (Batch A 15, Batch B 15), same slot pattern as
  Short 02. Location: the Short 01 kitchen (Short 01 K1 as reference).
- Upload: Thu 3 Dec 2026 00:00 WIB.

## v1 notes (2026-11-26)

- Final: 41.0 s, 1080x1920, 30 fps, 20,872,742 B, -14.03 LUFS / TP -1.57 dBTP.
  44 caption events. Narration 99 words, 167.3 wpm, ends 38.71 s.
- Drawings: 30 unique, 32 completed generations (3 pose redos: K3b, K5c, K1d).
  Batch A 53 min, Batch B 2 h 25 min (Flow errors + "unusual activity" flag
  waits). QA.md all PASS except one PARTIAL (K5f caption crosses Waffle's
  forehead/right eye ~0.6 s).
- Audio fix: the first assembly was nearly inaudible for 0-32 s because the
  prep agent's gap-compressed line08 came out 20 dB too hot (mean -1.0 dB);
  I re-spliced line08 from the raw recording (no gain change) and rebuilt
  the timeline. Line07 was re-recorded after a TTS 429 (quota back).
- Quirks (accepted): pug face in the microwave window (K5b/K5c/K5e, reads as
  a reflection); K7/K7b similar framings; K6b paw large and central; K5g
  paws read as dusting; K2b eyes wider mid-speech; line 09 first word plays
  over K7d; last ~2 s silent (loop shot); no music bed (SFX only).
- Upload: Thu 3 Dec 2026 00:00 WIB.
