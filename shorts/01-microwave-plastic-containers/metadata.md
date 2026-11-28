# Metadata: Is It Safe to Microwave Plastic Containers?

## Title

Is It Safe to Microwave Plastic Containers?

## Description

Short answer: only if it says microwave-safe. Part of the Is It Actually Safe to...? series. Sources: USDA FSIS, "Microwave Ovens and Food Safety" (https://permanent.fdlp.gov/websites/fsisusdagov/www.fsis.usda.gov/wps/wcm/connect/b1539e27-362d-4a32-84f4-334aa0870b7a/Microwave_Ovens_and_Food_Safety.pdf-MOD=AJPERES.pdf); USDA FSIS, "Cooking Safely in the Microwave Oven" (https://www.govinfo.gov/content/pkg/GOVPUB-A110-PURL-gpo127402/pdf/GOVPUB-A110-PURL-gpo127402.pdf); FDA, "Microwave Ovens" (https://www.fda.gov/radiation-emitting-products/resources-you-radiation-emitting-products/microwave-ovens).

## Sources

- USDA FSIS, "Microwave Ovens and Food Safety" — only use cookware specially manufactured for microwave use; safe plastics are labeled; cold storage containers (margarine tubs, cottage cheese and yogurt cartons) are not approved for cooking and chemicals can migrate into food; heatproof glass and glass-ceramic are safe to use; food cooked in warped or melted packaging is not safe. https://permanent.fdlp.gov/websites/fsisusdagov/www.fsis.usda.gov/wps/wcm/connect/b1539e27-362d-4a32-84f4-334aa0870b7a/Microwave_Ovens_and_Food_Safety.pdf-MOD=AJPERES.pdf
- USDA FSIS, "Cooking Safely in the Microwave Oven" — plastic storage containers such as margarine tubs, take-out containers, whipped topping bowls, and other one-time use containers should not be used in microwave ovens; they can warp or melt, possibly causing harmful chemicals to migrate into the food. https://www.govinfo.gov/content/pkg/GOVPUB-A110-PURL-gpo127402/pdf/GOVPUB-A110-PURL-gpo127402.pdf
- FDA, "Microwave Ovens" — some plastic containers should not be used in a microwave oven because they can be melted by the heat of the food inside; use microwave safe cookware specially manufactured for use in the microwave oven. https://www.fda.gov/radiation-emitting-products/resources-you-radiation-emitting-products/microwave-ovens

## Audio log

| File | Source URL | License |
|------|------------|---------|
| microwave beep SFX (audio/sfx/sfx_beep_synth.wav, 1200 Hz sine, 0.4 s) | synthesized in code (numpy) | synthesized, original |
| boing SFX (audio/sfx/sfx_boing_synth.wav, sweep 270-100 Hz, 0.7 s) | synthesized in code (numpy) | synthesized, original |
| pop SFX (audio/sfx/sfx_pop_synth.wav, 700-180 Hz blip, 0.15 s) | synthesized in code (numpy) | synthesized, original |

No music bed in v2: "Playful Puppy Beats" is blocklisted in AUDIO.md (sourced from a youtube.com watch URL, not a verified Audio Library download) and `audio/music/` has no track committed by Bil, so this cut renders SFX only per AUDIO.md. Missing mood: a playful, upbeat bed.

Note (2026-11-26): the three YouTube-ripped SFX from the v1-v4 builds (beep, door, meow, 9 files incl. sources and trims) were deleted from audio/ per the AUDIO.md rule. This rebuild uses only synthesized SFX. The door and meow beats are not in the stop-motion script, so no replacement is needed. If a meow or door sound is ever needed, it must come from a file Bil downloads from the YouTube Audio Library and commits with a license note.

## Pinned comment

Which kitchen thing should Waffle test next? Tell us in the comments.

## Threads post

Waffle tried to microwave a yogurt tub. Again.

Quick rule from the USDA: if a plastic container doesn't say microwave-safe, keep it out of the microwave. Takeout boxes, butter tubs, yogurt cups were made for cold food. Heat can warp them and push chemicals into whatever you're reheating.

Glass or ceramic. Boring. Safe.

What's sitting in your microwave right now?

## v3 notes (2026-11-26)

- Final v3: loudness re-normalized to -14.08 LUFS / TP -1.03 dBTP (two-pass loudnorm + iterating volume correction with limiter).
- K8/K8b/K8c redone (Batch D): cartoon close-ups matching noir_expressions.jpg, pure black fur with blue-black pastel highlights. Same expressions and timing as v2.
- Captions: 130 px (cap height ~95 px = 4.9% of 1920, within the 4-5% spec in SHORTS_FORMAT.md at f8f726b). Opening question same 130 px style, 4 lines, inside the safe zone. On close-ups the captions sit below the chin.

## v4 notes (2026-11-26)

- Final v4: loudness -14.01 LUFS / TP -1.60 dBTP (two-pass loudnorm + iterating volume correction with limiter).
- New hook (SHORTS_FORMAT.md at d5057d7): opens on the tub warping and steaming (K10/K10b), then Waffle's shocked close-up (K9), with Noir's warning line "Stop. That tub is about to melt." (sudden alarm). Then cuts back to the wide shot of Waffle putting the tub in. Line 1 removed. No new drawings; the hook reuses the existing K10/K10b/K9 close-ups.
- Hook line: Varo, style "sudden alarm", 1.86 s, 226 wpm (a sharp shout, deliberate; no tempo lift). Episode pace 170 wpm, 99 words.
- Captions: 80 px (cap height ~58 px = 3.0% of 1920, per the 3% spec at d5057d7). Opening question same 80 px style, max 2 lines, top of the safe zone. On close-ups the captions sit below the chin.

## v5 notes (fix pass, 2026-11-28; prep done, assembly/QA/upload pending)

- Script trimmed 99 -> 88 words (v4 table counted line F as 12, but the line as written has 13; true v4 total is 100 script words). Cuts, all clean subsets of the v4 wording, no sourced fact and no punchline cut: F dropped "in your kitchen" (13->10); line 4 dropped "means it" (12->10); line 5 dropped "It means" (10->8); line 6 dropped "If it lost its shape," (14->9). Lines H, 2, 3, 7, 8, 9 unchanged. Foreshadow payoff intact: line F promises the container goes in the trash, line 6 delivers it ("Toss it.").
- Pace 167.0 wpm real on explanation lines 2-7 (61 words / 21.92 s), inside the 160-170 wpm band. Duration 38.3 s (115 slots), speech 33.71 s, narration ends 36.91 s, tail 1.42 s. Lead-in 0.5 s, inter-line gaps 0.30 s.
- Narration: 5 lines re-cut from the raw recordings (F 3.62 s / 0.993x, 4 3.60 s / 0.916x, 5 3.21 s / 1.15x clamped, 6 3.26 s / 0.999x, 8 4.50 s / 1.0x), 5 reused from v1 atempo115 (H 1.86 s / 1.0x, 2 2.87 s, 3 4.51 s, 7 4.47 s, 9 1.81 s), 0 re-recorded, 0 TTS calls, 0 TTS 429s. All rebuilt lines Whisper-verified word for word (line06's "safety." first misheard as "safe" by Whisper; per-0.1s RMS proved the "-ty" tail is present, then the span was extended 0.07 s and Whisper heard the full word). Levels -20.9 to -23.0 dB (healthy -18 to -25 dB band). No normalizer/loudnorm used in the rebuild.
- Line08 (punchline) rebuilt from the raw recording at 1.0x, never gap-compressed: 4.50 s, pauses 0.62 s before "Boring." and 0.62 s between "Boring." and "Safe." (both from the raw read, at/above the 0.3 s / 0.5 s targets; no silence inserted).
- SFX re-timed: beep 13.9 s (mid-K4e, on line 3's "lunch."), pop 23.7 s (mid-K5f, on line 6's "Toss it."), boing 36.6 s (on line 9's "again.", K1d). The v4 boing at 37.4 s landed on "and he's", not "again" — fixed in v5. All at -12 dB, synthesized, original.
- Caption check (the v4 PARTIAL): the "Glass or ceramic." event (30.30-32.24 s) still lands on K7b (slots 94-96) after the re-time, so it is lifted to MarginV 720 in assemble-stopmotion.py (CAPTION_LIFT dict) — the caption now sits above Waffle's muzzle (muzzle low-right ~y1500-1700; lifted caption ~y1100-1200, below Noir's chin). To be verified at full size at QA. No other event lifted. 39 caption events + opening question.
- Drawings: same 30, same order, same shot-to-line mapping as v4; only holds re-timed (longest single-framing run 14 slots = 4.67 s, longest hold K1d 6 slots = 2.0 s). No new drawings needed — no line was cut that a drawing depended on.
- No music bed (SFX only): audio/music/ is empty, "Playful Puppy Beats" blocklisted; missing mood is a playful, upbeat bed until Bil commits a track.
