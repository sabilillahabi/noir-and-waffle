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

## v2 fix-pass PREP (2026-11-28)

- Script trimmed 98 to 89 words (line 2 "straight", line 3 "in there"
  + "just", line 4 "whole", line 5 "up" + "it", line 6 "first", line 7
  "real"). No sourced fact, no punchline cut. Every trimmed line is a
  clean subset of the v1 wording.
- Narration rebuilt from the raw recordings: lines 02-08 re-cut at
  Whisper word boundaries; lineH + lineF reused from v1; line09 reused
  from Short 01 v4. 0 re-recorded, 0 TTS 429s. Pace 161.0 wpm real on
  explanation lines 2-7 (63 words / 23.47 s). Line08 at 1.0x, never
  gap-compressed, pauses 0.56 s before "Boring." and 0.38 s between
  "Boring." and "Safe." (from the raw read). All rebuilt lines in the
  -18 to -25 dB mean band (line03 -25.1 dB after +1 dB flat gain, same
  as v1). Whisper hallucinated the dropped words in the splice
  silences — RMS in those gaps is -26 to -45 dB, no speech there.
- New duration 38.0 s (114 slots), speech 33.34 s, narration ends
  36.54 s, tail 1.46 s. Same 30 drawings, same order; schedule
  re-allocated (longest same-framing run 13 slots = 4.33 s).
- SFX re-timed: gulp 1.0 s + 13.0 s, pop 24.6 s (line06 "swallow"),
  boing 36.2 s (line09 "again" at 36.16 s).
- Batch C redraw prompts in flow-prompts.md (K5c/K5e/K5g, edits of K5,
  both characters ON the bench, same poses). Parent runs Flow.
- Caption fix: "once can clump" needs NO lift in v2 (moved onto the
  on-bench K5b, default position verified clear at full size).
  "And xylitol can" lifted to the TOP (MarginV 1500, CAPTION_LIFT):
  the K9 close-up fills the frame; 720 covers the mouth, 420 grazes
  the chin — only the top is clear. Verify both at QA at full size.
- Threads post pasted verbatim from Bil's order. Metadata.md has the
  v2 notes. Assembly + QA + Drive v2 + commit + report: parent's job.

---

## v2 (fix pass, 2026-11-28)

- Script: 89 words (98 -> 89, -9). Cuts: line 2 "straight"; line 3 "in there" + "just"; line 4 "whole"; line 5 "up" + "it"; line 6 "first"; line 7 "real". Filler only, no sourced fact, no punchline. Every trimmed line is a clean subset of the v1 wording.
- Narration: 7 re-cut from raw (02, 03, 04, 05, 06, 07, 08), 0 re-recorded, 0 missing, 0 TTS 429s. LineH + lineF reused from v1; line09 reused from Short 01 v4. All rebuilt lines Whisper-verified word-for-word; Whisper word timings match computed word-times within ~0.05 s. Whisper hallucinated the dropped words in the 0.15 s splice silences ("for"/"whole"/"up"/"first"/"real") — proven absent: RMS in those gaps is -26 to -45 dB (10 ms pad tails only, no speech). Same class as the v1 "Just" hallucination (re-confirmed: the 0.00-0.04 s "Just" region is -52/-61 dB, near-silence). Line08 rebuilt from raw at 1.0x, never gap-compressed: 3.25 s, pauses 0.58 s before "Boring.", 0.40 s between "Boring." and "Safe." (same family as Short 04 v2's 0.60/0.42, which passed QA). All rebuilt lines in the healthy -18 to -25 dB band. LineH still -12.6 dB hot (a shout, as v1). Line03 kept its +1 dB flat gain (same as v1).
- Pace: 161.0 wpm real on explanation lines 2-7 (63 words / 23.47 s). Duration 38.0 s (114 slots), speech 33.34 s, narration ends 36.54 s, tail 1.46 s.
- Drawings: same 30, same order. Batch C redos (Flow, 2026-11-28 16:39-16:55 WIB, Environment 1, 0 blocks): K5c, K5e, K5g all regenerated as hub-and-spoke edits of Short 06's own K5, same poses, BOTH characters ON the bench, verified by me by SHA256 (all 3 differ from v1) + side-by-side viewing. K5c took 2 attempts (attempt 1 had Noir on the ground, discarded, not downloaded). v1 ground-level files backed up in frames-sm/v1-ground-level/.
- SFX re-timed: gulp 1.0 s + 13.0 s (was 14.0 s; lands on line03's "pushes it through", 12.41-13.24 s, on Shot 4's K10 reuse), pop 24.6 s (was 26.5 s; lands on line06's "swallow", 24.41-24.83 s, on K5f), boing 36.2 s (was 38.2 s; lands on line09's "again" at 36.16 s).
- Caption fix (evidence-based, two different answers): "once can clump" (17.61-19.01 s) needs NO lift — the re-time moved it off the ground-level v1 K5c onto the on-bench K5b (slots 53-56), where the default MarginV 420 sits over the bench seat, below both characters' paws, clear of both faces (verified at full size on K5b at 18.0 s and 18.8 s). "And xylitol can" (28.68-29.92 s, K9 + K6d) lifted to the TOP, MarginV 1500 (CAPTION_LIFT in assemble-stopmotion.py): full-size simulations showed MarginV 720 puts the text over Waffle's mouth and nose (worse than default), MarginV 420 grazes the chin/collar, and only the top (over trees/starburst) is clear of the face. Verified at full size at 29.0 s and 29.5 s — the caption sits at the top, clear of Waffle's face. The v1 PARTIAL is FIXED.
- Assembly: exit 0 in ~100 s. Loudness correction: -13.90 LUFS, delta -0.10 dB (within the script's 0.1 LU convergence band). Final: 38.0 s, 1080x1920, 30 fps, H.264+AAC, 22,676,914 B (21.6 MB), -13.92 LUFS / TP -1.32 dBTP / LRA 5.40, 39 caption events.
- QA: per-second RMS narration 0-36 s at -8.6 to -25.7 dB, 37 s silent loop tail; 36 s -8.6 dB = boing + "again", no clipping. QA frames viewed at 0.5/2.5/5.5/8.5/12.5/15.5/18.0/18.5/19.3/21.5/23.0/24.5/25.5/29.0/29.5/31.5/33.0/34.5/36.5 s: hook opens on Waffle swallowing + GULP + "Stop."; foreshadow at 2.56 s; the three new drawings confirmed IN the video (K5c at 19.3 s, K5e at 23.0 s, K5g at 25.5 s — all both characters ON the bench, no more jumps); the no-caption frames are real gaps verified against captions.ass (2.5 s = before lineF starts; 15.5 s = 0.77 s pause in line04 after "bin."; 33.0 s = 0.58 s punchline pause before "Boring."; 34.5 s = 0.30 s inter-line gap; 36.5 s = after the last caption ends). Only on-image text is the comic "GULP" (matches the SFX). QA.md FULL PASS, no PARTIAL.
- Threads post pasted verbatim into metadata.md (starts "Waffle swallowed his gum.").
- Drive: v2 MP4 + contact-sheet-v2.jpg uploaded to the folder; metadata.md updated in place.
