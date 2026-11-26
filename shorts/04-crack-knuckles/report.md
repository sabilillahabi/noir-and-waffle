# Short #04 — "Is It Safe to Crack Your Knuckles?" — Production Report

**Delivered:** 2026-11-27 ~01:00 WIB. Upload: Fri 4 Dec 2026 00:00 WIB (Bil uploads himself).

## Final

- `output-sm/Noir and Waffle - Short 04 Crack Your Knuckles - STOPMOTION.mp4`
- **41.0 s, 1080x1920, 30 fps, H.264 + AAC, 17,510,133 B (16.7 MB)**
- **-14.11 LUFS / TP -1.27 dBTP / LRA 5.50** (measured on the muxed file)
- 97 words, pace 168.5 wpm (in band 160-170), narration ends 37.73 s
- 42 caption events, 80 px (3% cap height), opening question same size, max 2 lines

## Generation

- **30 unique drawings, 31 completed generations, 2 pose redos (K2d, K8c)**
- Batch A: 19:56-21:04 WIB (1 h 07 min), 15 drawings, 15 generations, 5 failed/blocked submissions (K1 2x "Something went wrong", K10 1x same, K10b 2x "unusual activity" flag — all cleared by reload/waits). K2d FAILED twice: Batch A file byte-identical to K2; redo 1 changed only Noir's paws. Redo 2 PASSED ~21:11 WIB (Waffle's head genuinely turned toward Noir, verified by SHA + side-by-side).
- Batch B: 21:12-22:04 WIB (52 min), 15 drawings, 16 generations, 1 pose redo (K8c attempt 1 was a near-identical re-render of K8; attempt 2 PASSED with the floral couch cushion along the bottom edge), no Flow blocks.
- Total generation time: ~1 h 59 min.
- All 30 drawings verified by me via contact sheets (Batch A 15/15, Batch B 15/15).

## Narration

- Varo, 10/10 lines. Lines 02, 05, 06, 07, 08 re-recorded 2026-11-26 ~22:05 WIB after the quota briefly recovered; line09 recorded 2026-11-27 00:52 WIB after Bil ordered a retry ("Coba lagi sekarang") and the quota recovered again.
- Line09: trim [0.00, 2.13] + atempo 1.15x -> 1.86 s, mean -25.5 dB (a touch quiet — the sigh/loop line), Whisper-verified "And he's cracking it again".
- LESSON: ffmpeg -ss/-to as OUTPUT options do NOT apply atempo (line06's first pass came out at trim duration and cut "checked.") — use atrim inside the filter chain.
- LESSON: the word-times.json had MIXED formats (prep agent's {"words": [...]} vs my bare lists) — the assemble script crashed on `wt[lid]["words"]`. Normalized the whole file to {"lineId": {"words": [{"w","s","e"}]}} before assembly.
- Boing SFX moved from 36.5 s to 37.4 s (lands on line09's "again" at 37.43 s).
- Individual lines 02 (148 wpm) and 06 (154 wpm) sit below the 160-170 band, but the overall pace is in band — left as-is deliberately.

## Audio verification (the Short 03 lesson)

- Per-second RMS of the muxed file: narration present 0-38 s at -9 to -23 dB, 39-40 s silent (loop tail). No dead zones.
- 37 s reads -9.0 dB — the boing SFX + "again" landing together. TP -1.27 dBTP, no clipping.

## QA (QA.md)

- **FULL PASS, no PARTIAL.** Hook opens on the most dramatic visual (Waffle cracking his paw knuckles, CRACK starburst) + Noir's warning "Stop. That paw is about to crack." Foreshadow at 2.71 s (2-4 s window) with payoff at line 8 (squishy toy). Beat order correct. Captions 2-4 words, off faces, inside the safe zone. No on-image text except the comic "CRACK" word (matches the SFX). Framing changes at least every 5 s; 3+ close-up keyframes (K9 Waffle startled, K8 Noir face, K10 knuckles). No CTA. Sources cited in metadata.md (NHS only).

## Accepted quirks

- K8's white chest patch NOT visible (tight framing cuts at upper chest — accepted per Short 01 Batch D K8c precedent; the face matches noir_expressions.jpg, no realism drift).
- K4 both characters wide-eyed (expressive reaction, fitting the moment).
- K2b eyes wide while talking (accepted per Short 03 K8b).
- Line09 mean -25.5 dB (0.5 dB below the -18 to -25 dB band — the sigh/loop line, quiet is the delivery).

## Sources

- MPFT NHS "Supported Self Management" (crepitus normal, no damage, no treatment needed)
- Norfolk and Waveney Community Health NHS "Osteoarthritis of the Knee" (clicks/pops/clunks/grinds normal in all joints; gas bubbles popping)
- NHS "Joint pain" (see a GP if pain/swelling worsens or keeps coming back)
- "Arthritis" deliberately NOT named — no allowed source links cracking to arthritis. Bonus fact is "Crepitus".

## Drive

- Folder: "NW Short 04 - Crack Your Knuckles" — https://drive.google.com/drive/folders/1WjSOPklI_8BB6ZeYk9wPX0zgzEa0RtlT
- MP4, contact-sheet-stopmotion.jpg, metadata.md uploaded and verified byte-exact.

## GitHub

- Text files (script.md, shotlist.md, flow-prompts.md, assemble-stopmotion.py, metadata.md, report.md, narration/atempo115/timeline.json + word-times.json + trims.json) — commit pending Bil's approval (same as Short 02 and Short 03, whose commits are also still pending).
