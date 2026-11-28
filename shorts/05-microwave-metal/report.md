# Short 05 — Production Report (v1)

**"Is It Safe to Microwave Metal?"** — 41.0 s, 1080x1920, 30 fps, H.264 + AAC, 18,675,262 B (17.8 MB), measured −13.99 LUFS / TP −1.51 dBTP / LRA 5.50. QA.md FULL PASS, no PARTIAL. Upload Sat 5 Dec 2026 00:00 WIB.

## Numbers

- Script: 98 words, 10 lines (H + F + 2-9). Narration 10/10, Varo, speech 35.36 s, pace 166.3 wpm (in band), narration ends 38.56 s.
- Drawings: 30 unique, 30 completed generations, 1 pose redo (K7b). Batch A 50 min, Batch B 4 h 29 min (23:21–03:50 WIB). Total generation time ≈ 5 h 19 min. Render ~90 s.
- Captions: 44 events, 2-4 words at a time, 80 px, off faces, safe zone.
- SFX: zap 1.0 s + 14.0 s (lands on Shot 4's K10 reuse), pop 26.5 s (lands just inside line06), boing 38.1 s (lands on line09's "again" at 38.17 s).

## Generation

- Batch A (2026-11-26 22:29–23:20 WIB, 50 min): 15 drawings, 15 generations, 0 redos, 0 Flow blocks. Verified 15/15 by me.
- Batch B (2026-11-26 23:21 – 2026-11-27 03:50 WIB, 4 h 29 min): 15 drawings, 15 completed generations, 1 pose redo (K7b). Most of the time was Flow "unusual activity" flag waits: K5e took 8 submissions (attempts 1-4 blocked after 20/30/60-min waits + reloads; attempts 5-7 by the bot-challenge specialist, all blocked instantly; attempt 8 generated after the post-specialist full reload). The specialist's report is STALE: it said the flag could not be cleared, but attempt 8 after the post-specialist reload DID generate K5e. K5b 2 attempts, K5c 3, K8b 3, K5f 2, K7b 2. Verified 15/15 by me.
- K7b attempt 1 FAILED verification — Waffle standing upright on his hind legs with both front paws raised against Noir; attempt 2 with a strengthened prompt passed (Waffle on all four legs, one front paw stretched toward the bowl). Only attempt 2 was downloaded.
- K8b/K8c verified vs noir_expressions.jpg: pure black fur, no realism drift. K2d verified different from K2 by SHA256 + side-by-side.

## Narration

- The TTS quota was flaky all night: lines got through in small windows, then 429'd again. Line03 + line07 recorded 2026-11-27 00:54 WIB; line04 03:51 WIB (raw 134.6 wpm, atempo 1.15x clamped — the 1.23x factor would exceed the 1.15 cap); line02 03:53 WIB (1.13x, 3.31 s, -21.2 dB); line06 04:00 WIB (1.06x, 4.04 s, -20.7 dB). All 10 lines Whisper-verified word-for-word. Levels: lineH mean -14.7 dB (hot — a shout, same class as Short 04 lineH at -16.5 dB); the rest -19.8 to -24.8 dB.
- Timeline rebuilt 3 times as lines landed (line04 4.70 s, line02 3.31 s, line06 4.04 s shifted later starts by +0.04 s each). Final: pace 166.3 wpm, speech 35.36 s, narration ends 38.56 s. No estimated lines remain.
- Boing moved 36.5 s → 38.1 s (lands on line09's "again" at 38.13 s). Zap 14.0 s and pop 26.5 s re-checked against the final timeline, unchanged.
- LESSON (Short 04, repeated): the word-times.json had MIXED formats (prep agent's {"words": [...]} vs bare lists) — normalized the whole file to {"lineId": {"words": [{"w","s","e"}]}} before assembly.

## Assembly + QA

- Assembly exit 0 in ~90 s. Loudness correction: -13.78 → -13.98 → -13.99 LUFS / TP -1.51 dBTP.
- Per-second RMS of the muxed file verified: narration present 0-38 s at -13 to -28 dB (natural inter-line pauses at 4/18/20/32 s), 39-40 s silent (loop tail). 38 s reads -12.0 dB — the boing SFX + "again" landing together; TP -1.51 dBTP, no clipping.
- QA frames viewed (0.5/1.5/3.5/7.8/13.9/20.5/26.5/34.5/37.5/40.0 s): hook opens on the sparking fork + ZAP + "Stop."; foreshadow at 3.02 s; captions 2-4 words, off faces, safe zone; only on-image text is the comic "ZAP" (matches the SFX); framing changes at least every 5 s; 3+ close-up keyframes. The f20.5 s frame has no caption — a 0.9 s inter-phrase gap inside line04 ("bowl." ends 20.24 s, "That" starts 21.18 s), not a missing caption (same class as Short 02's f34.5 and Short 03's f34.5).
- QA.md FULL PASS, no PARTIAL.

## Quirks (accepted)

- Pug face in the microwave window in K1 is Waffle's reflection in the glass (same accepted quirk as Short 01).
- K4 has a small yellow "ZAP" in the faint starburst (allowed, matches the SFX).
- No music bed: audio/music/ has no Bil-committed track. Missing mood: a playful, upbeat bed.

## Sources

- FDA "Microwave Ovens" + USDA FSIS "Microwave Ovens and Food Safety" fact-sheet PDF (the USDA web page 403'd, the PDF was verified instead). Line 3 keeps "can damage" per USDA. Line 6 states the foil exception exactly as the USDA frames it. No numbers anywhere.

## Drive

- Folder "NW Short 05 - Microwave Metal" — https://drive.google.com/drive/folders/1CLqMA3tzbZXbOuPsq8Hy-Pq_yA2nwyI6
- MP4 + contact-sheet-stopmotion.jpg + metadata.md uploaded (verify byte-exact before sending the report).

---

## v2 (fix pass, 2026-11-28)

- Script: 88 words (98 -> 88, -10). Cuts: F "right now"; line 3 "and" before "sparks"; line 4 "That is the whole fix." (12 -> 7 words); line 5 "too"; line 7 "even". No sourced fact, punchline untouched. Word-count correction: v1 line 4 is 5 words ("That is the whole fix."), not 4, so the true v1 total was 98 and v2 is 88.
- Narration: 5 re-cut (F, 03, 04, 05, 08), 1 re-recorded (07 — the splice junction misheard "spark has" as "sparkling as", so a fresh read was recorded instead), 4 reused (H, 02, 06, 09 from Short 01). 0 TTS 429s. All 6 rebuilt lines Whisper-verified word-for-word, levels mean -20.0 to -23.6 dB. LineH still -14.7 dB hot (a shout, unchanged from v1). Line08 rebuilt from raw at 1.0x, never gap-compressed: 5.44 s, pauses 0.58/0.64 s between the first three beats, 0.86 s before "Boring.", 0.68 s between "Boring." and "Safe.".
- Pace: 162.9 wpm real on explanation lines 2-7 (57 words / 20.99 s). Duration 39.0 s (117 slots), speech 34.13 s, narration ends 37.33 s, tail 1.67 s. LineF 179.8 wpm (fast foreshadow at the 0.85x floor), line04 153.8 wpm (slow, at the 1.15x ceiling) — both short lines, aggregate pace in band, same pattern as Short 03 v2.
- Cut-point bug caught in prep: the first v2 cut kept fragments of dropped words (line07 "even" 0.11 s + 0.13 s, lineF "right" 0.05 s) because the RMS-refine window crossed into neighbouring words — Whisper heard "even". Fixed by clamping cut starts to [prev word end, word start] and ends to [word end, next word start].
- Drawings: same 30, same order. Batch C redos (Flow, 2026-11-28 16:18-16:44 WIB, Environment 1, 0 blocks, 0 retries): K6, K6b, K7, K7b, K7d all regenerated in the WHITE kitchen (Short 05's own K1), same poses, verified by me by SHA256 (all 5 differ from v1) + side-by-side viewing. v1 wood-kitchen files backed up in frames-sm/v1-wood-kitchen/.
- SFX re-timed: zap 1.0 s + 12.0 s (was 14.0 s; lands on Shot 4's K10 close-up, slots 35-37), pop 23.3 s (was 26.5 s; just inside line06 at 22.96 s, on K5e), boing 36.9 s (was 38.1 s; lands on line09's "again" at 36.94 s).
- Assembly: exit 0 in ~85 s. Loudness correction: -13.77 -> -13.99 LUFS / TP -1.41 dBTP. Final: 39.0 s, 1080x1920, 30 fps, H.264+AAC, 17,964,971 B (17.1 MB), -14.03 LUFS / TP -1.41 dBTP / LRA 3.80, 39 caption events.
- QA: per-second RMS narration 0-37 s at -10.6 to -24.7 dB, 38 s silent loop tail; 36 s -10.6 dB = boing + "again", no clipping. QA frames viewed at 0.5/2.5/5.5/8.5/12.5/16.5/20.5/24.5/28.5/31.5/33.5/35.5/37.5 s: hook opens on the sparking fork + ZAP + "Stop."; foreshadow at 3.02 s; "Boring." below Noir's chin on the close-up; the four no-caption frames are real gaps verified against captions.ass (12.5 s = 0.54 s pause in line03 after "microwaves."; 20.5 s = 0.67 s pause in line05; 28.5 s = 0.62 s pause in line07 before "Arcing."; 31.5 s = 0.64 s punchline pause between "No fork." and "No sparks."). Only on-image text is the comic "ZAP" (matches the SFX). QA.md FULL PASS, no PARTIAL.
- Threads post pasted verbatim into metadata.md (starts "Waffle put a fork in the microwave.").
- Drive: v2 MP4 + contact-sheet-v2.jpg uploaded to the folder; metadata.md updated in place.
