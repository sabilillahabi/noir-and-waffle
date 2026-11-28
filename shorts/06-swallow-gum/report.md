# Short 06 — Production Report (v1)

**"Is It Safe to Swallow Gum?"** — 41.0 s, 1080x1920, 30 fps, H.264 + AAC, 23,027,434 B (22.0 MB), measured −14.07 LUFS / TP −1.31 dBTP / LRA 4.80. QA.md all PASS except ONE PARTIAL (captions off faces, see below). Upload Sun 6 Dec 2026 00:00 WIB.

## Numbers

- Script: 98 words, 10 lines (H + F + 2-9). Narration 10/10, Varo, speech 35.354 s, pace 166.3 wpm (in band), narration ends 38.554 s.
- Drawings: 30 unique, 30 completed generations, 0 pose redos. Batch A 1 h 30 min, Batch B part 1 5 h 25 min, resume windows 2 h 04 min + 47 min + 15 min (0 drawings), Sat morning 49 min (4 drawings), late morning 17 min (2 drawings). Total generation time ≈ 11 h 07 min. Render ~58 s.
- Captions: 41 events, 2-4 words at a time, 80 px, safe zone.
- SFX: gulp 1.0 s + 14.0 s (lands on Shot 4's K10 reuse), pop 26.5 s (lands just inside line06), boing 38.2 s (lands on line09's "again" at 38.17 s).

## Generation

- Batch A (2026-11-27 04:05–05:35 WIB, 1 h 30 min): 15 drawings, 15 generations, 0 redos. Blocked submissions: K3 attempt 1, K3b attempt 1, K3c attempts 1-2, K4e attempt 1 — all cleared by waits + reloads. K3b's first download landed as a byte-identical duplicate of K3 (SHA 5d6c928d962b for both); re-downloaded ~05:38 WIB, genuine K3b SHA c294d3b91d0b. Verified 15/15 by me.
- Batch B part 1 (2026-11-27 05:39–11:04 WIB, 5 h 25 min): 9/15 drawings (K5, K5b, K6, K6b, K6d, K7, K7b, K7d, K8b), 0 redos. The run stopped at ~11:01 WIB when the browser itself died (Chrome launch failure, not Flow).
- Resume 11:05–13:09 WIB (2 h 04 min): 0 drawings — 7 consecutive blocks, even a full 60-min clean idle did not lift it.
- Evening 17:24–18:11 WIB (47 min): sign-in restored (Bil entered the noirandwaffles password himself via the secure entry card at 17:30 WIB; the saved sleketepasu login was NOT used). K5g blocked 5:32 PM (3%) and 5:58 PM (instantly at 0%, AFTER the 17:45 daily credit refresh — the refresh does NOT clear it), K5c blocked 6:10 PM (3%).
- Night probe 01:01–01:16 WIB Sat (15 min, Bil ordered "Coba sekarang"): session still signed in; K5g blocked 1:03 AM (3%) right after the 01:01 AM daily credit refresh, K5c blocked 1:15 AM (instantly at 0%). 12 consecutive blocks since the last success (K8b ~9:56 AM WIB Fri).
- Sat morning 08:01–08:50 WIB (49 min, cron short06-retry-saturday-morning): the old browser window was gone, session NOT still signed in — Bil entered the password himself again. The throttle HAD cleared: K5g ~08:15 (probe PASS), K5c ~08:24, K5e ~08:32, K5f ~08:41 — 4 generations in ~34 min — before it RE-ENGAGED on K8c at 08:49 WIB (blocked instantly at 0%). K1d not attempted (stop rule).
- Late morning 10:48–11:05 WIB (17 min, Bil ordered "Coba lagi sekarang"): session still signed in. The throttle had LIFTED again: K8c ~10:51 (attempt 4, PASS, 1 attempt, no block), K1d ~11:04 (attempt 3, PASS, 1 attempt, no block, 10-min spacing). Both downloaded at 1K Original and verified by me (SHA256 + side-by-side viewing vs K8/K1). Batch B now 15/15. Short 06 overall: 30/30 drawings done.
- NEW PATTERN (learned this Short): the Flow throttle clears overnight but only allows ~4 generations in a burst before re-engaging — future retries should attempt FEW drawings per run (2-3 max, widely spaced) rather than the whole remainder. The 17:00 WIB retry cron was removed once K8c + K1d were done.

## Narration

- The TTS quota was flaky all day Fri 2026-11-27: lines got through in small windows, then 429'd again. LineH recorded ~05:40 WIB (1.0x, 209 wpm sudden-alarm shout, 1.76 s, mean −12.6 dB HOT — watch at assembly); lineF ~11:05 WIB (raw 136.8 wpm, atempo 1.15x CLAMPED, 3.06 s, mean −23.0 dB; Whisper split "seven-year" into two tokens, merged by hand); line04 + line07 ~13:10 WIB (line04 raw 189.3 wpm, atempo 0.87 → 3.67 s, mean −21.8 dB; line07 raw 141.2 wpm, atempo 1.15x CLAMPED, 4.48 s, mean −23.6 dB); line09 reused from Short 01 (identical line, 1.81 s). Lines 02, 03, 05, 06, 08 recorded ~17:00 WIB after the quota recovered (no 429s in that pass). All 10 lines Whisper-verified word-for-word.
- Timeline rebuilt REAL: pace 166.3 wpm, speech 35.354 s, narration ends 38.554 s. No estimated lines remain.
- Boing moved 38.4 s → 38.2 s (lands on line09's "again" at 38.17 s). Gulp 1.0 s + 14.0 s and pop 26.5 s re-checked against the final timeline, unchanged.

## Assembly + QA

- Assembly exit 0 in ~58 s. Final measured −14.07 LUFS / TP −1.31 dBTP / LRA 4.80.
- Per-second RMS of the muxed file verified: narration present 0–38 s at −10.6 to −27.9 dB (natural inter-line pauses at 3/5/8/12/16/22/28 s), 39–40 s silent (loop tail). 38 s reads −8.0 dB — the boing SFX + "again" landing together; TP −1.31 dBTP, no clipping. LineH's hot level (−12.6 dB mean) did NOT dominate the mix.
- QA frames viewed (0.5/1.5/3.5/7.8/13.9/15.3/20.5/26.5/31.5/34.5/37.5/40.0 s): hook opens on Waffle gulping + GULP starburst + "Stop."; foreshadow at 2.56 s; captions 2–4 words, safe zone; only on-image text is the comic "GULP" (matches the SFX); framing changes at least every 5 s; 3+ close-up keyframes (K9, K8, K8b, K8c, K10/K10b); loop works (K1d loop tail, 39–40 s silent).
- QA.md all PASS except ONE PARTIAL (captions off faces): "once can clump" (19.31–20.79 s, 1.48 s) crosses Waffle's eyes + muzzle in K5c; "And xylitol can" (31.39–32.23 s, 0.84 s) brushes Waffle's chin in K9. Moving captions lower would hit the Shorts bottom UI (same class as Short 01 v4's K7b PARTIAL and Short 03's K5f PARTIAL).

## Quirks (accepted)

- STAGING: in K5c/K5e both characters stand on the GROUND in front of the bench, and in K5g Noir is on the ground while Waffle is on the bench — vs K5/K5b where both stand ON the bench. Visible staging jumps at slots 61, 73, 81. Pose lines met; Bil's keep-or-regenerate call needed.
- K4's faint GULP starburst carries "GULP" (allowed, matches the SFX).
- No music bed: audio/music/ has no Bil-committed track. Missing mood: a playful, upbeat bed.

## Sources

- Hull University Teaching Hospitals NHS Trust "Swallowed Objects" + MedlinePlus "Bezoar" + NHS North West London ICB (gum bezoar in the 19th century) + FDA "Paws Off Xylitol". Honest limitation: no allowed-list page states the seven-year figure verbatim (Mayo Clinic does, but it is NOT on BRIEF.md's list, so NOT cited); the myth-bust rests on the NHS leaflet's "passes through the digestive system without harm / passed in the stool", which directly contradicts a seven-year stay. No other numbers are used.

## Drive

- Folder "NW Short 06 - Swallow Gum" — https://drive.google.com/drive/folders/1pkyluTUOn-gxxWAwxNn64RmMQlsNcVEn
- MP4 + contact-sheet-stopmotion.jpg + metadata.md uploaded (verify byte-exact before sending the report).
