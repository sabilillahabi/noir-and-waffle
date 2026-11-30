# Short 03 — Metadata

## Title

Is It Safe to Reheat Rice? (27 characters)

## Description

Waffle sniffs a bowl of rice that sat on the counter overnight. Noir
explains why reheating can't save it, and how to store and reheat rice
properly. Part of the Is It Actually Safe to...? series. Sources: NHS,
"Starchy foods and carbohydrates"
(https://www.nhs.uk/live-well/eat-well/food-types/starchy-foods-and-carbohydrates/);
UK FSA, SFBB Rice
(https://webarchive.nationalarchives.gov.uk/ukgwa/20201010091010mp_/http://www.food.gov.uk/sites/default/files/media/document/sfbb-chinese-rice.pdf);
USDA FSIS, "Leftovers and Food Safety"
(https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/leftovers-and-food-safety).

## Sources

- NHS, "Starchy foods and carbohydrates" — "the spores of some food poisoning bugs can survive cooking." / "If cooked rice or grains are left standing at room temperature, the spores can germinate. The bacteria multiply and produce toxins that make you be sick (vomit) and have diarrhoea. Reheating food will not get rid of these toxins." / "cool them within 1 hour of cooking and keep them refrigerated" / "throw away any rice and grains that have been left at room temperature overnight." / "refrigerate it within 1 hour and eat it within 24 hours." / "Rice should be reheated thoroughly, reaching a core temperature of 70C for 2 minutes (or equivalent) so it's steaming hot throughout." / "Rice should not be reheated more than once." https://www.nhs.uk/live-well/eat-well/food-types/starchy-foods-and-carbohydrates/
- UK FSA, SFBB Rice — "Rice can contain spores from a type of harmful bacteria. If cooked rice is left at room temperature, the bacteria could start growing again from the spores. These bacteria will multiply and may produce toxins (poisons) that cause food poisoning. Reheating will not get rid of these." / "chill down rice as quickly as possible, ideally within one hour." / "keep it in the fridge until it is used and use within one day." / "make sure it is very hot (steaming) all the way through. Do not reheat rice more than once." / "If cooked rice has not been kept very hot or properly chilled, throw the rice away." https://webarchive.nationalarchives.gov.uk/ukgwa/20201010091010mp_/http://www.food.gov.uk/sites/default/files/media/document/sfbb-chinese-rice.pdf
- USDA FSIS, "Leftovers and Food Safety" — "Leftovers can be kept in the refrigerator for 3 to 4 days." https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/leftovers-and-food-safety

Note: "Bacillus cereus" is not named in the script. The NHS and FSA
pages verified do not name it; the name comes from sources not on
BRIEF.md's allowed list. The script says "spores" and the sources back
it.

## Audio log

| File | Source | License |
|---|---|---|
| narration (Varo, gemini-3.8-flash-tts) | Gemini TTS | Generated |
| sfx_stink_synth.wav | synthesized, original | Original |
| sfx_pop_synth.wav | synthesized, original | Original |
| sfx_boing_synth.wav | synthesized, original | Original |

No music bed: audio/music/ has no Bil-committed track. Missing mood: a
playful, upbeat bed.

## Pinned comment

What leftover should Waffle reheat next? Tell us in the comments.

## Threads post

Waffle found rice that sat on the counter all night.

The NHS says throw that out. Rice spores can survive cooking, and if cooked rice sits at room temperature, bacteria grow and make toxins. Reheating won't remove them.

Cool it within an hour, keep it in the fridge, reheat until steaming hot, and only once.

How long does leftover rice last at your place?

## v1 notes (prep, 2026-11-26)

- Script: 99 words, 10 lines (H + F + 2-9). Narration Varo, 9/10 lines
  recorded; line 07 (Bonus fact) hit a Gemini TTS 429 at 09:00 WIB and
  was NOT recorded — its duration (3.60 s) and word timings in
  timeline.json / word-times.json are ESTIMATED placeholders. Re-record
  line 07, trim + atempo 1.15x, Whisper it, and rebuild the timeline
  before assembly.
- Pace (with the line 07 estimate): 164 wpm, speech 36.14 s, narration
  ends 39.34 s, tail 1.66 s. Per-line atempo: lineH 1.0x (sudden alarm,
  184 wpm, no lift), lineF 1.15x, line02 1.0x (169 wpm), line03 1.0x
  (170 wpm), line04 0.85x (179 wpm, was 243 wpm at 1.15x), line05 1.15x,
  line06 1.15x, line08 gap-compressed to 0.15 s gaps + 1.15x (118 wpm),
  line09 1.15x. Line 09 sigh captioned "Ugh," (Short 01/02 precedent;
  Whisper heard "Huh,"). Line 08 word timings reconstructed by hand from
  the clean raw-Whisper timings (the gap-compressed audio confused
  Whisper); the script words and timings were verified against the raw
  recording.
- SFX: stink (new synthesized descending slide whistle, 1.0 s) at 1.0 s;
  pop + boing copied from Short 02 (both "synthesized, original") at
  26.5 s and 38.3 s.
- Drawings: 30 unique (Batch A 15, Batch B 15), same slot pattern as
  Short 02. Location: the Short 01 kitchen (Short 01 K1 as reference).
- Upload: Thu 3 Dec 2026 00:00 WIB.

## v1 notes (2026-11-26)

- Final: 41.0 s, 1080x1920, 30 fps, 20,872,742 B, -14.03 LUFS / TP -1.57 dBTP.
  44 caption events. Narration 99 words, 167.3 wpm, ends 38.71 s.
- Drawings: 30 unique, 32 completed generations (3 pose redos: K3b, K5c, K1d).
  Batch A 53 min, Batch B 2 h 25 min (Flow errors + "unusual activity" flag
  waits). QA.md all PASS except one PARTIAL (K5f caption crosses Waffle's
  forehead/right eye ~0.6 s).
- Audio fix: the first assembly was nearly inaudible for 0-32 s because the
  prep agent's gap-compressed line08 came out 20 dB too hot (mean -1.0 dB);
  I re-spliced line08 from the raw recording (no gain change) and rebuilt
  the timeline. Line07 was re-recorded after a TTS 429 (quota back).
- Quirks (accepted): pug face in the microwave window (K5b/K5c/K5e, reads as
  a reflection); K7/K7b similar framings; K6b paw large and central; K5g
  paws read as dusting; K2b eyes wider mid-speech; line 09 first word plays
  over K7d; last ~2 s silent (loop shot); no music bed (SFX only).
- Upload: Thu 3 Dec 2026 00:00 WIB.

## v2 notes (fix pass, prep 2026-11-28)

- Script trimmed 99 -> 89 words (budget 80-90, SHORTS_FORMAT.md 5fb6f63).
  Cuts (filler/repeats only, no sourced fact, punchline untouched): line F
  dropped "here"; line 2 dropped "it", "was", "and"; line 3 dropped "wake
  up and"; line 5 dropped "it", "it's"; line 7 dropped "Most". Every
  trimmed line is a subset of the original words in the same order.
- Narration rebuilt at a natural pace, all REAL (no estimated flags).
  6 lines re-cut from the raw recordings at Whisper word boundaries
  (F, 02, 03, 05, 07, 08); 4 lines reuse the v1 atempo115 files
  (H, 04, 06, 09). No re-recording, no TTS 429s. No normalizer/loudnorm/
  gain change anywhere in the re-cuts (the v1 lesson: gap compression
  through a normalizer made line08 20 dB too hot).
- Per-line atempo + duration + pace: lineH 1.0x, 2.28 s, 184 wpm (sudden
  alarm, no lift); lineF 1.12x, 3.28 s, 164 wpm; line02 1.15x, 2.98 s,
  161 wpm (two long pauses tightened to 0.25 s); line03 1.10x, 5.48 s,
  164 wpm; line04 0.85x, 4.00 s, 180 wpm (v1 file); line05 1.15x, 3.95 s,
  121 wpm (inherently slow words; scripted short pause tightened 0.60 s
  to 0.40 s — allowed, long explanation line); line06 1.15x, 3.64 s,
  165 wpm (v1 file); line07 1.05x, 3.28 s, 165 wpm; line08 1.0x, 3.70 s,
  97 wpm (punchline, never lifted, never gap-compressed); line09 1.15x,
  1.75 s (v1 file).
- Pace: 160.1 wpm on explanation lines (71 words in 26.62 s; punchline
  and hook excluded per VOICE.md). Overall 89 words in 34.34 s = 155.5 wpm.
- Punchline line08 pause structure (from the raw recording, 1.0x):
  "Fridge rice, steaming hot." (rice->steaming gap tightened 0.60 s to
  0.20 s), 0.30 s silence before "Boring.", 0.46 s between "Boring." and
  "Safe." (raw already ~0.5 s, kept). Word times: hot. ends 1.68 s,
  Boring. 1.98-2.75 s, Safe. 3.21-3.69 s.
- Levels (volumedetect, all in the healthy -18 to -25 dB band): lineF
  -21.7 dB, line02 -21.8 dB, line03 -20.6 dB, line05 -20.8 dB, line07
  -21.0 dB, line08 -19.8 dB (max peaks -1.3 to -2.9 dB, no clipping).
- Whisper verification: every rebuilt line Whisper-verified word-for-word
  (6/6 lines, all script words present in order). Whisper mishearings
  corrected by hand against the known script words: "bolster"->"bowl"
  (lineF), phantom "it's" x2 dropped (line02, Whisper fills cut gaps),
  "tox"->"toxins," + phantom "and" dropped (line03), "Three heated"->
  "Reheat" (line05), phantom "It's" dropped (line07), "right,"->"rice,"
  (line08). Word timings are COMPUTED from the splice layout (exact),
  cross-checked against Whisper's boundaries (within ~0.1 s).
- Line03 gap fix (caught in prep): the 0.42 s pause after "toxins," was
  first placed between "reheating" and "can't" (Whisper heard a phantom
  "and" there and truncated "toxins," to "tox"). Rebuilt with the pause
  in the right place; re-verified (no phantom "and", "toxin." heard full).
  Duration unchanged (5.48 s).
- Duration: 39.0 s (117 slots), narration ends 37.54 s, tail 1.46 s.
  Schedule re-timed in assemble-stopmotion.py + shotlist.md (same 30
  drawings, same order; longest same-framing run 4.67 s, longest hold
  2.0 s).
- SFX (re-timed): stink 1.0 s (unchanged); pop 25.5 s (was 26.5 s — lands
  mid-K5f, 25.0-26.33 s, just before "bin." ends at 25.81 s); boing
  37.1 s (was 38.3 s — lands on line09's "again" at 37.09 s).
- Caption "Overnight rice goes" lands 24.27-25.23 s in v2 (was 26.40-
  27.36 s in v1). It spans K5e (slots 67-72) into K5f (slots 73-77, first
  0.23 s). Parent to check the v1 PARTIAL at QA (caption crossed Waffle's
  forehead/right eye ~0.6 s in K5f in v1).
- Caption fix (parent, at QA, 2026-11-28): the v2 re-time moved BOTH line-6
  events ("Overnight rice goes" 24.27-25.23 s and "in the bin." 25.23-25.81 s)
  onto the K5f top-down shot, where they crossed Waffle's forehead and right
  eye for ~1.5 s — worse than the v1 PARTIAL. Fixed in
  assemble-stopmotion.py with a per-event MarginV lift (720 instead of 420)
  for those two events only; verified at full size, both captions now sit
  over the floor tiles, clear of Waffle's face. v1 PARTIAL now FIXED.
- Batch C redraws DONE (Flow, 2026-11-28, all 4 on the first attempt, no
  throttle flag): K2b, K2d (edits of K2), K5c, K5e (edits of K5), all as
  hub-and-spoke edits of Short 03's own wide keyframe K1 (wood kitchen),
  same poses, 5-chip attach (Short 03 K1 + 4 model sheets). Verified by the
  parent: SHA differs from v1, wood kitchen in all 4, poses match shotlist.md.
  v1 white-kitchen files backed up in frames-sm/v1-white-kitchen/.
- No music bed: audio/music/ is empty (SFX only, missing playful/upbeat bed).
- Upload: Thu 3 Dec 2026 00:00 WIB (v2 as "Noir and Waffle - Short 03
  Reheat Rice - STOPMOTION.mp4" v2; v1 file stays in the Drive folder).

## v3 notes (click fix, Bil's order 2026-11-29)

- Problem: v2 had audible "tep"/click pops at the end of Noir's lines.
  Cause (same as Short 04): re-cut TTS lines keep the lip-smack/click
  after the last word, sitting alone before the inserted silence; some
  splices cut mid-sound with no fade.
- Fix (no re-recording, no timing changes beyond a few ms): every
  narration line trimmed to 30-50 ms after the last word's energy ends;
  12 ms fade-in/out at every line edge and every internal splice joint;
  ffmpeg adeclick on the narration before mixing; SFX re-mixed and
  re-normalized to -14 LUFS. Video unchanged (same video-only.mp4, same
  30 drawings as v2, CAPTION_LIFT for the two line-6 events untouched).
  Tools: pipeline/click_scan.py (broadband tail scan),
  pipeline/fix-narration-clicks.py, pipeline/verify_lines_whisper.py,
  pipeline/final_gap_scan.py, pipeline/rebuild_audio.py.
- Clicks found and removed: 1 (lineH tail burst at file 2.19-2.23 s /
  mix ~2.69-2.73 s, peak -20.6 dBFS, after a near-silence gap at
  2.165-2.185 s; cut at 2.185 s). The fix script's HF method removed 0;
  the burst was found by the broadband scan. Broadband scan also flagged
  line04/line09 tails, but per-5 ms envelopes show both are continuous
  word decays, not isolated smacks — no additional trims. Full record:
  narration/atempo115/v3-click-fix-report.json. v2 line wavs backed up
  in narration/atempo115_v2/.
- Two lines RESTORED from the v2 backup after the fix pass damaged them
  (caught by a v2-vs-v3 Whisper comparison, same audio, same model):
  line02 — the adeclick/fade pass ate the /s/ of "fast" (v3 heard "fat",
  v2 heard "fast"); restored byte-identical, re-verified "fast".
  lineF — the fix-script trim at 3.23 s clipped the last word "today"
  (Whisper word end 3.27 s; v3 heard no "today", v2 heard it); restored
  the v2 3.284 s file, re-verified "today". The 3.22-3.27 s energy is the
  word itself, not a click.
- Word check: all 10 lines Whisper-verified after the fix. The remaining
  "mismatches" are the same pre-existing Whisper mishears the v2 prep
  already documented ("bolster" for "bowl here", "Three heated" for
  "Reheat", "It's" before "leftovers", "right" for "rice", "toxin" for
  "toxins") — the v2 and v3 audio hear identically, so no word was lost.
- Final v3: 39.0 s, 1080x1920, 30 fps, 20,062,076 B, -14.02 LUFS /
  TP -1.40 dBTP. Gap scan on the final mp4: the removed lineH burst is
  gone; the only remaining gap energy is word decays and the boing SFX.
- CORRECTION (2026-11-30, found during the v4 work): the v3 "12 ms fade
  at every internal splice joint" did NOT happen — the fix script's
  joint-fading path only handles Shorts 02/04's sequential-segment
  format and skips Short 03's per-word overlapping segments
  (v3-click-fix-report.json shows "joints_faded": false for all 10
  lines). The internal splice joints were never faded in v3, which is
  why Bil still heard hard cuts at 13.4/14.2/29.5/32.6 s. Fixed in v4.
- Drive: v3 MP4 "Noir and Waffle - Short 03 Reheat Rice - STOPMOTION
  v3.mp4", ID 1Lv0GFGJVrzpVFRmKObe7D8VWq5PLUJ3X. Upload slot Thu 3 Dec
  2026 00:00 WIB (unchanged). v2 file stays in the folder.

## v4 notes (hard-cut fix, Bil's review order 2026-11-30)

- Problem: Bil heard hard cuts with no fade at ~13.4 s, 14.2 s, 29.5 s,
  32.6 s in v3. Root cause (measured): the v3 fix never faded the
  internal splice joints (see the v3 correction above). The 4 cuts map
  to internal re-cut joints: line03 "they"->"make" (dropped "wake up
  and", mix 13.36), line03 "toxins,"->"reheating" (0.42 s pause splice,
  mix 14.15, jump 0.096 in the line wav), line07 "day."->"Leftovers"
  (sentence junction, mix 29.44, onset jump 0.060), line08
  "rice,"->"steaming" (gap tightened 0.60->0.20 s, mix 32.57, onset
  jump 0.286). A full joint measurement found 15 hard joints (>0.05)
  across all 10 lines, not just the 4 Bil named.
- Fix (pipeline/fade_joints.py, pipeline/measure_joints.py): a
  per-sample numpy gain envelope (NOT chained ffmpeg afades, which
  cannot make a dip): 12 ms fade-out at every word end + 12 ms fade-in
  at every next word start, for ALL 80 internal joints in all 10 lines,
  plus the line edges. NO adeclick (v3 lesson: it eats word-final
  fricatives), no trim, no re-recording. Durations unchanged (timeline,
  captions, video-only.mp4 untouched).
- Key refinement (found by A/B against the v3 mix from Drive): a fade
  ending exactly at the word end leaves the word's own steep slope in
  the last 2 ms, which the AAC mix scales back up to a 0.1+ jump. So
  each fade-out ramps over [word end - 15 ms, word end - 3 ms] and ends
  3 ms BEFORE the word end — the +-2 ms window around the cut is pure
  silence. The word loses only its last 3 ms of already-decaying tail.
- Results (mix A/B, same joints, v3 file downloaded from Drive):
  Bil's 4 joints: they->make 0.021/0.009 -> 0.006/0.0; toxins,->reheating
  0.198/0.009 -> 0.047/0.0; day.->Leftovers 0.035/0.170 -> 0.003/0.0;
  rice,->steaming 0.002/0.489 -> 0.001/0.0. Max mix jump across ALL
  joints: v3 0.489 -> v4 0.122 (line09 he's->sniffing, a 0 ms-gap
  contiguous-phrase onset, cut 4x from 0.463; not one Bil named).
  Line-wav joint scan after the fix: 0 hard joints. Inter-line gap
  scan: clean except the expected boing tail after line09.
- Whisper v3-vs-v4 (same model): no word lost. line04/06/07 exact
  MATCH; line05/lineF identical pre-existing mishears; line07 and
  line09 CLEANER than v3 (phantom "It's" and "Andy's" gone). Two
  Whisper flips are measurement artifacts, not damage (proven by RMS):
  line02 hears "fat"/"ends" but the /s/ of "fast" is intact at -15 dB
  for 40 ms (only its final 6 ms is dipped ~5 dB); line03 hears a
  phantom "would" in a gap that is byte-identical digital silence
  (-180 dB) in both versions. line08 "Fridge-dry" is the same
  pre-existing "rice" mishear class as v3's "Fridge right". v3 line
  wavs backed up in narration/atempo115_v3/.
- Final v4: 39.0 s, 1080x1920, 30 fps, 20,004,638 B, -14.04 LUFS /
  TP -1.49 dBTP. Video unchanged from v3 (same video-only.mp4).
- Drive: v4 MP4 "Noir and Waffle - Short 03 Reheat Rice - STOPMOTION
  v4.mp4", ID 1--jgaeEoPfwO2DeE9FB5A8CejsWfuvBp (size verified
  20,004,638 B = local). Upload slot Thu 3 Dec 2026 00:00 WIB — upload
  v4, not v3. v2/v3 files stay in the folder.
