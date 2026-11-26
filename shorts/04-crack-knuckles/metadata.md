# Short 04 — Metadata

## Title

Is It Safe to Crack Your Knuckles? (32 characters)

## Description

Waffle cracks his paw knuckles on the couch. Noir explains what that
pop really is, when to stop, and how to keep those paws busy instead.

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

[Placeholder: Claude writes this.]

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
