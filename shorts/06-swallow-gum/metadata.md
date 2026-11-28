# Short 06 — Metadata

## Title

Is It Safe to Swallow Gum? (26 characters)

## Description

Waffle gulps a wad of gum on a park bench. Noir explains why one piece
usually passes straight through, why the seven-year story is a myth,
and what to do instead.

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

[Placeholder: Claude writes this.]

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

## v1 FINAL (2026-11-28 ~11:10 WIB)

- FINAL: 41.0 s, 1080x1920, 30 fps, 23,027,434 B (22.0 MB), measured −14.07 LUFS / TP −1.31 dBTP / LRA 4.80. QA.md all PASS except ONE PARTIAL (captions off faces): "once can clump" (19.31–20.79 s, 1.48 s) crosses Waffle's eyes + muzzle in K5c; "And xylitol can" (31.39–32.23 s, 0.84 s) brushes Waffle's chin in K9. Moving captions lower would hit the Shorts bottom UI (same class as Short 01 v4's K7b and Short 03's K5f PARTIALs).
- Narration 10/10 REAL: 166.3 wpm, speech 35.354 s, narration ends 38.554 s. LineH mean −12.6 dB HOT (a shout) but did NOT dominate the mix. Boing at 38.2 s (lands on line09's "again" at 38.17 s).
- Drawings 30/30, 0 pose redos. Total generation ≈ 11 h 07 min (mostly Flow throttle waits; 12 consecutive blocks Fri, then the throttle cleared overnight and allowed ~4 per burst: 4 Sat morning + 2 late morning). STAGING QUIRK: K5c/K5e both characters on the ground in front of the bench, K5g Noir on the ground / Waffle on the bench, vs K5/K5b both ON the bench — visible jumps at slots 61, 73, 81; pose lines met; Bil's keep-or-regenerate call needed.
- Drive folder "NW Short 06 - Swallow Gum" ID 1pkyluTUOn-gxxWAwxNn64RmMQlsNcVEn. Upload Sun 6 Dec 2026 00:00 WIB.
