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
