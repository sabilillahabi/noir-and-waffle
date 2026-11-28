# Short 02 — Metadata

## Title

Is It Safe to Charge Your Phone Overnight? (42 characters)

## Description

Waffle charges his phone under his pillow. Noir explains why the heat
is the problem, and where the phone should go instead.

## Sources

- Apple Support, "Charge and maintain your iPhone battery" — "iPhone automatically stops charging when the battery is fully charged, so it's safe to keep your iPhone connected to a charger overnight." / "A battery warms up as it charges, which can reduce its lifespan." / "Avoid using or charging your device in ambient temperatures higher than 95° F (35° C), which can permanently reduce battery lifespan." https://support.apple.com/en-us/105105
- US Fire Administration, "Lithium-Ion Batteries: Everyday Convenience, Hidden Fire Risks" — "Heat buildup: Charging on soft surfaces or blocking ventilation increases fire risk." / "Charge safely. Place devices on solid, flat surfaces." / "Use only original or certified replacement chargers and charging cables. Avoid low-cost knockoffs that lack important safety features." https://www.usfa.fema.gov/blog/lithium-ion-batteries/
- UK Electrical Safety First (advice quoted on the UK fire service advice page) — "DO NOT PLACE YOUR CHARGING MOBILE PHONE UNDER YOUR PILLOW AT NIGHT — the pillow will stop air from circulating around your battery to keep it cool, the build-up of heat can damage your battery and can cause it to start a fire." https://tancgc.gov.uk/eng/your-safety/in-your-home/electrical-safety/
- County Durham and Darlington Fire and Rescue Service, charging habits advice — "check charging cables and devices for any signs of damage." https://www.ddfire.gov.uk/news/charging-habits-and-household-routines-could-be-putting-you-risk

## Audio log

| File | Source | License |
|---|---|---|
| narration (Varo, gemini-3.8-flash-tts) | Gemini TTS | Generated |
| sfx_sizzle_synth.wav | synthesized, original | Original |
| sfx_pop_synth.wav | synthesized, original | Original |
| sfx_boing_synth.wav | synthesized, original | Original |

No music bed: audio/music/ has no Bil-committed track. Missing mood: a
playful, upbeat bed.

## Pinned comment

What charging habit should Waffle test next? Tell us in the comments.

## Threads post

Waffle charges his phone under his pillow every night.

Apple says leaving an iPhone on the charger overnight is fine. The pillow is the problem. It traps heat, and the US Fire Administration says charging on soft surfaces raises fire risk.

Hard surface. Original or certified charger. Toss frayed cables.

Where does your phone sleep?

## v1 notes (2026-11-26)

- Final: 41.0 s, 1080x1920, 30 fps, 18,027,001 B, -14.03 LUFS / TP -1.16 dBTP.
  42 caption events. Narration 97 words, 170 wpm, ends 38.42 s.
- Drawings: 30 unique, 31 generations (1 redo: K2). Batch A 47 min,
  Batch B 52 min. QA.md full PASS, no PARTIAL.
- Quirks (accepted): crayon/pastel sticks on the rug in the wide shots;
  K2 phone beside the pillow not under it; K4 phone at the foot of the
  pillow with faint heat lines; K5b eyes wider than the half-closed ideal;
  K5g phone on the nightstand not clearly visible; line 7 "95 degrees"
  without the unit in the narration (source is 95°F, cited here);
  last ~2 s silent (loop shot); no music bed (SFX only).
- Upload: Tue 2 Dec 2026 00:00 WIB.

## v2 notes (2026-11-28, fix pass A0+A — PREP only, assembly + QA not yet run)

- New: 40.0 s (120 slots), 1080x1920, 30 fps. Narration 90 words,
  pace 164.7 wpm real (explanation lines 2-7: 64 words / 23.32 s;
  punchline excluded per VOICE.md). Speech 35.28 s, narration ends
  38.48 s, tail 1.52 s.
- Cuts (97 -> 90 words, -7; no sourced fact, no punchline cut):
  line F -3 ("in this bedroom"); line 3 -2 ("up", "that");
  line 4 -2 ("A nightstand,") — kept "Not the bed." as the USFA-rule
  contrast. Lines H, 2, 5, 6, 7, 8, 9 unchanged.
- Narration: 0 re-recordings, 0 TTS calls (no 429s). Lines H, F, 2-8
  re-cut from the v1 raw recordings at Whisper word boundaries
  (RMS-refined splice points, silence inserted at phrase breaks);
  line09 reused byte-identical from Short 01 v4. All 9 rebuilt lines
  Whisper-verified word-for-word.
- Per-line durations / atempo: H 2.37 s / 1.0x; F 3.61 s / 1.15x;
  02 4.43 s / 1.07x; 03 4.82 s / 0.81x; 04 2.83 s / 0.91x;
  05 4.42 s / 1.15x (capped); 06 3.35 s / 1.06x; 07 3.47 s / 1.15x
  (capped); 08 4.17 s / 1.0x; 09 1.81 s / reused. No gap compression
  anywhere (v1's line08 gap compression removed).
- Line08 punchline ("Nightstand. Proper charger. Boring. Safe."):
  4.17 s at 1.0x, never lifted, never gap-compressed. Real pauses
  kept from the read: 0.48 s before "Boring.", 0.48 s between
  "Boring." and "Safe." (targets ~0.3 s / ~0.5 s).
- SFX (all synthesized, original; -12 dB): sizzle 1.0 s (unchanged,
  hook); pop 25.3 s (was 26.5 s — lands mid-K5f, cable into bin);
  boing 38.1 s (was 37.4 s — now lands on line09's "again" at
  38.09 s; v1's 37.4 s was a Short 01 carryover that landed on
  "and he's").
- Drawings: no new drawings needed — no cut line had a drawing
  depending on it. Same 30 drawings, same order, same shot->line
  mapping as v1; holds re-allocated to the new line windows
  (shot 1: 8 slots, shot 2: 14, shot 3: 13, shot 4: 15, shot 5: 33,
  shot 6: 13, shot 7: 14, shot 8: 10). Longest hold K1d 6 slots
  (2.0 s, loop tail).
- Loudness: -14 LUFS two-pass loudnorm + iterating volume correction
  (measure the muxed file; correction loop alternates filenames).
  Target to verify at assembly: -14 LUFS, TP under -1.0 dBTP.
- audio/music/ still empty: SFX only, missing playful/upbeat bed
  (same as v1).
