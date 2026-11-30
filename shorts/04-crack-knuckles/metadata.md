# Short 04 — Metadata

## Title

Is It Safe to Crack Your Knuckles? (32 characters)

## Description

Waffle cracks his paw knuckles on the couch. Noir explains what that
pop really is, when to stop, and how to keep those paws busy instead.
Part of the Is It Actually Safe to...? series. Sources: MPFT NHS,
"Supported Self Management"
(https://www.mpft.nhs.uk/services/musculoskeletal/supported-self-management);
Norfolk and Waveney Community Health NHS, "Osteoarthritis of the Knee"
(https://norfolkandwaveneycommunityhealth.nhs.uk/msk/self-help/knee/osteoarthritis-of-the-knee/);
NHS, "Joint pain" (https://www.nhs.uk/conditions/joint-pain/).

## Sources

- MPFT NHS (Midlands Partnership University NHS Foundation Trust),
  "Supported Self Management" — "Crepitus: Is grating, crackling or
  popping sounds and sensations heard or felt under the skin and joints.
  It is a normal sensation and does not cause any damage to joints and
  on its own, does not require any treatment." / "Locking: A person is
  unable to move a joint, meaning it gets stuck in that position for a
  period of time. Locking is very different to clicking, cracking,
  grinding and popping of joints (see Crepitus)."
  https://www.mpft.nhs.uk/services/musculoskeletal/supported-self-management
- Norfolk and Waveney Community Health NHS, "Osteoarthritis of the
  Knee" — "Clicks, pops, clunks and grinds are very normal in all joints
  and in the vast majority of cases is nothing to worry about." / "Noises
  are often gas bubbles popping in the joint or friction between the
  moving surfaces." / "your knees, along with all of your joints, are
  strong, robust and designed to last you a lifetime."
  https://norfolkandwaveneycommunityhealth.nhs.uk/msk/self-help/knee/osteoarthritis-of-the-knee/
- NHS, "Joint pain" — "See a GP if: joint pain is stopping you doing
  normal activities or affecting your sleep; the pain or swelling is
  getting worse or keeps coming back; the pain has not improved after
  treating it at home for 2 weeks."
  https://www.nhs.uk/conditions/joint-pain/

Note: "arthritis" is not named in the script. The NHS pages verified do
not link knuckle cracking to arthritis; they say the popping is normal
and does not damage joints. The 20-minute refractory period and the
60-year one-hand experiment are not used: no page on BRIEF.md's allowed
list states them. The Norfolk NHS page is about knee osteoarthritis, but
the gas-bubbles sentence is a general statement about all joints.

## Audio log

| File | Source | License |
|---|---|---|
| narration (Varo, gemini-3.8-flash-tts) | Gemini TTS | Generated |
| sfx_crack_synth.wav | synthesized, original | Original |
| sfx_pop_synth.wav | synthesized, original | Original |
| sfx_boing_synth.wav | synthesized, original | Original |

No music bed: audio/music/ has no Bil-committed track. Missing mood: a
playful, upbeat bed.

## Pinned comment

What should Waffle crack next? Tell us in the comments.

## Threads post

Waffle cracks his knuckles all day.

The NHS says it's mostly harmless if it doesn't hurt. That pop is just gas bubbles in the joint. Nothing is breaking.

Pain or swelling? Stop cracking and get it checked by a doctor.

What do your knuckles sound like?

## v3 notes (click fix, Bil's order 2026-11-29)

- Problem: v2 had audible "tep"/click pops at the end of Noir's lines.
  Bil measured 4 on v2 (~2.4 s, ~10.3 s, ~26.4 s, ~33.3 s). Cause: re-cut
  TTS lines keep the lip-smack/click after the last word, sitting alone
  before the inserted silence; some splices cut mid-sound with no fade.
- Fix (no re-recording, no timing changes beyond a few ms): every
  narration line trimmed to 30-50 ms after the last word's energy ends;
  12 ms fade-in/out at every line edge and every internal splice joint;
  ffmpeg adeclick on the narration before mixing; SFX re-mixed and
  re-normalized to -14 LUFS. Video unchanged (same video-only.mp4 and
  30 drawings as v2). Tools: pipeline/click_scan.py (broadband tail
  scan), pipeline/fix-narration-clicks.py, pipeline/trim_tail.py,
  pipeline/final_gap_scan.py, pipeline/rebuild_audio.py.
- Clicks found and removed: 13 total. The 4 Bil named: lineH tail burst
  at mix 2.32 s + the loud lip-smack 1.69-1.76 s (peak -4.3 dBFS) after
  "crack."; line02 tail burst at 10.22 s after "hurt."; line06 tail burst
  at 26.34 s after "checked."; line08 tail burst at 33.35 s after "Safe."
  Plus 9 more found by scan: line03 (tail burst 14.83 s + a fragment of
  the dropped sentence "The joint is fine." — Whisper hears "the" in the
  4.19-4.37 s segment alone, cut at the word end 4.20 s), line05 (21.57 s),
  line07 (3 bursts 29.07-29.14 s), line04 (isolated burst 1.985-2.035 s
  after "stop.", peak -25.2 dBFS), line09 (tail bump after "again.").
  Full record: narration/atempo115/v3-click-fix-report.json. v2 line wavs
  backed up in narration/atempo115_v2/; pre-trim v3 files in
  narration/atempo115_v3a/.
- Word check: all 10 lines Whisper-verified after the fix (6 exact
  matches; lineH "paw" heard as "puddle's", line07 "Crepitus" as
  "Crepetus", lineF drops the unstressed article "A" — all Whisper
  quirks, the audio is intact; line03 "breaking." verified whole after
  the 4.20 s cut).
- Final v3: 37.0 s, 1080x1920, 30 fps, 17,350,642 B, -14.03 LUFS /
  TP -1.85 dBTP. Gap scan on the final mp4: all 4 named clicks gone;
  the only remaining gap energy is the word-final fricatives (/s/ of
  "Crepitus.", /f/ of "Safe.") and the boing SFX — no isolated
  transients left.
- Drive: v3 MP4 "Noir and Waffle - Short 04 Crack Your Knuckles -
  STOPMOTION v3.mp4", ID 10xC2Xc9O_KiGMsDEiBqP-dCzKQzqd2Y5. Upload slot
  Fri 4 Dec 2026 00:00 WIB (unchanged). v2 file stays in the folder.

## v2 notes (fix pass A0+A, 2026-11-28)

- Script: 86 words (was 97, -11). Cut: line F "There's"; line 3 "The joint
  is fine."; line 4 "That's the whole rule."; line 6 "That's different."
  No sourced fact, no punchline cut. Lines H, 2, 5, 7, 8, 9 unchanged.
- Narration: 5 lines re-cut from the v1 raw recordings (F, 03, 04, 06, 08),
  5 lines reuse v1 (H, 02, 05, 07, 09). 0 re-recordings, 0 TTS calls
  (no 429s). All 5 rebuilt lines Whisper-verified word-for-word (the
  lineF phantom "It's" is Whisper LM hallucination — the final file has
  digital silence 1.15-1.25 s, no /t/ or /s/ sound; see script.md).
- Per-line durations / atempo: H 1.91 s / 1.0x; F 3.63 s / 0.87x;
  02 3.65 s / 1.09x (reuse); 03 4.38 s / 0.80x; 04 2.16 s / 0.92x;
  05 4.00 s / 1.06x (reuse); 06 4.35 s / 0.83x; 07 2.54 s / 1.11x (reuse);
  08 3.85 s / 1.0x; 09 1.86 s / 1.15x (reuse). No gap compression
  anywhere (v1's line08 gap compression removed).
- Line08 punchline ("Squishy toy for the paws. Boring. Safe."): 3.85 s at
  1.0x, never lifted, never gap-compressed. Real pauses kept from the
  read: 0.60 s before "Boring.", 0.42 s between "Boring." and "Safe."
  (targets ~0.3 s / ~0.5 s).
- Pace: 162.2 wpm real on explanation lines 2-7 (57 words / 21.08 s).
  Speech 32.33 s, narration ends 35.53 s, video 37.0 s (111 slots).
- Levels (volumedetect, final files): H -16.5 dB (v1 shout); F -20.6;
  02 -23.3; 03 -21.0; 04 -22.3; 05 -23.9; 06 -21.8; 07 -23.6; 08 -23.9;
  09 -25.5 dB (sigh line, accepted as-is in v1). All rebuilt lines in
  the healthy -18 to -25 dB band.
- Drawings: no new drawings needed — no cut line had a drawing
  depending on it. Same 30 drawings, same order, same shot->line
  mapping as v1; holds re-allocated to the new line windows
  (shot 1: 6 slots, shot 2: 19, shot 3: 9, shot 4: 14, shot 5: 29,
  shot 6: 13, shot 7: 12, shot 8: 9). Longest same-framing run 11 slots
  (3.67 s, K5g+K6+K6b); longest hold K1d 6 slots (2.0 s, loop tail).
- SFX (all synthesized, original; -12 dB): crack 1.0 s (unchanged,
  hook); pop 24.3 s (was 26.5 s — lands on line06's "stuck?" at
  24.01-24.51 s); boing 35.3 s (was 37.4 s — lands on line09's "again"
  at 35.23-35.39 s).
- Loudness: -14 LUFS two-pass loudnorm + iterating volume correction
  (measure the muxed file; correction loop alternates filenames).
  Target to verify at assembly: -14 LUFS, TP under -1.0 dBTP.
- audio/music/ still empty: SFX only, missing playful/upbeat bed
  (same as v1).

## v1 notes (prep, 2026-11-26)

- Script: 97 words, 10 lines (H + F + 2-9). Narration Varo, 4/10 lines
  recorded; lines 02 and 05 hit Gemini TTS 429s at ~19:56 WIB and were
  NOT recorded; lines 06, 07, 08, 09 were not attempted (prep stopped
  per the 429 rule). Re-record lines 02, 05, 06, 07, 08, 09, trim +
  atempo, Whisper them, and rebuild timeline.json + word-times.json
  before assembly. Timeline.json is PARTIAL (6 lines estimated at
  165 wpm); estimated pace 172.5 wpm, narration ends ~36.94 s.
- FINAL v1 (delivered 2026-11-27 ~01:00 WIB): 41.0 s, 1080x1920, 30 fps, 17,510,133 B (16.7 MB), -14.11 LUFS / TP -1.27 dBTP / LRA 5.50. 97 words, pace 168.5 wpm (in band), narration ends 37.73 s. QA.md FULL PASS, no PARTIAL.
- Narration 10/10: lines 02, 05, 06, 07, 08 re-recorded 2026-11-26 ~22:05 WIB; line09 recorded 2026-11-27 00:52 WIB after Bil ordered a retry and the quota recovered (trim [0.00, 2.13] + atempo 1.15x -> 1.86 s, mean -25.5 dB, Whisper-verified). Per-line atempo: lineH 1.0x (219 wpm, sudden alarm, no lift); lineF 0.9x (173 wpm); line03 0.85x (183 wpm); line04 1.0x (170 wpm); line02 1.09x (165 wpm); line05 1.06x (165 wpm); line06 0.89x (165 wpm); line07 1.11x (165 wpm); line08 gap-compressed + 1.15x (163 wpm); line09 1.15x (162 wpm). Individual lines 02 (148 wpm) and 06 (154 wpm) sit below the band, but the overall pace is in band — left as-is deliberately.
- SFX: crack (new synthesized snap + low thump, 0.30 s) at 1.0 s; pop at 26.5 s (lands on line06 "stuck?"); boing moved from 36.5 s to 37.4 s (lands on line09's "again" at 37.43 s). All "synthesized, original".
- Drawings: 30 unique, 31 generations, 2 pose redos (K2d, K8c). Batch A 1 h 07 min, Batch B 52 min. Location: a NEW bright living room (couch, rug, window, bookshelf). SFX words on-image: CRACK only (shots 1 and 4).
- Accepted quirks: K8's white chest patch NOT visible (tight framing, accepted per Short 01 Batch D K8c precedent); K4 both characters wide-eyed; K2b eyes wide while talking; line09 mean -25.5 dB (a touch quiet — the sigh/loop line).
- Upload: Fri 4 Dec 2026 00:00 WIB.
