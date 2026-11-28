# Short #1 — Production Report (v4, stop-motion)

Title: "Is It Safe to Microwave Plastic Containers?" (43 chars)
Final: `output-sm/Noir and Waffle - Short 01 Microwave Plastic Containers - STOPMOTION v4.mp4`
41.0 s, 1080x1920, 30 fps, H.264 + AAC, 18,975,182 B (18.1 MB, under the 50 MB cap).
Loudness: -14.01 LUFS integrated, true peak -1.60 dBTP (measured on the muxed file).
Narration: Varo, 170 wpm, 99 words, 10 lines (hook line H + foreshadow F + lines 2-9).
Drive folder: https://drive.google.com/drive/folders/1F6g9NQEMYA_3IAP0EgHD-x15Katy8oGh

## What changed in v4 (Bil's final fixes, baseline d5057d7)

- New hook (SHORTS_FORMAT.md at d5057d7): opens on the most dramatic
  visual, the tub warping and steaming inside the microwave (K10/K10b),
  then cuts to Waffle's shocked close-up (K9), with Noir's first line a
  sharp warning: "Stop. That tub is about to melt." (sudden alarm). Then
  cuts back to the wide shot of Waffle putting the tub in, and continues
  the current script. Line 1 ("He's microwaving a yogurt tub. Again.")
  removed. No new drawings: the hook reuses the existing K10/K10b/K9
  close-ups. The foreshadow line stays right after the hook (starts
  3.39 s, inside the 2-4 s window).
- Hook line recorded 2026-11-26 ~12:36 WIB: Varo, gemini-3.8-flash-tts,
  style "sudden alarm". Two takes; both came out fast (the alarm delivery
  rushes). Take 2 used at 1.0x, no tempo lift: 1.86 s, 226 wpm, a sharp
  shout with a clear 0.4 s pause after "Stop." (Whisper word timings
  verified: every word distinct). A 1.15x lift would have pushed it to
  260 wpm. Episode pace 170 wpm (99 words, 35.03 s speech).
- Captions: 80 px (cap height ~58 px = 3.0% of 1920, per the 3% spec at
  d5057d7). Opening question same 80 px style, max 2 lines ("Is It Safe
  to Microwave" / "Plastic Containers?"), top of the safe zone. On
  close-ups the captions sit below the chin, never over Noir's mouth or
  eyes (verified at 7.8 s and 21.5 s).
- Schedule reworked (still 123 slots, 41.0 s): hook 6 slots, the rest
  shifted +6, with 6 slots trimmed from the long holds (K8 5→4, K8b
  6→5, K5e 6→5, K5g 6→5, K1d 8→6). Same 30 unique drawings, same
  narration timing for F and lines 2-9.
- Loudness: -14.01 LUFS / TP -1.60 dBTP (two-pass loudnorm + iterating
  volume correction; the raw mix was louder this time so the correction
  went down: -0.31 dB, then -0.01 dB). LRA reads 3.80 (v3 was 12.60);
  LRA is not a QA item, and the per-0.5 s RMS confirms all 10 lines and
  all 3 SFX are present at the same levels as v3.
- No music bed (SFX only): audio/music/ still has no Bil-committed track.
  Missing mood: a playful, upbeat bed.

## Build

- Assemble script: build_ass (Cap + Q styles now 80 px, Q 2 lines),
  render_video (v4 schedule), build_audio (lineH replaces line01;
  SFX timings unchanged: beep 14.8 s, pop 25.3 s, boing 37.4 s),
  loudnorm_and_mux (iterating correction + limiter). Build run
  12:41-12:42 WIB.
- Loudnorm: raw mix -33.45 LUFS; normalized wav -13.69 LUFS; correction
  round 0 -0.31 dB, round 1 -0.01 dB; final muxed file -14.01 LUFS /
  TP -1.60 dBTP / LRA 3.80.
- Audio check (per-0.5 s RMS): narration present 0.5-38.97 s, natural
  inter-line pauses (gaps at 2.5 s after the hook line, 16.5 s, 31.0 s);
  last ~2 s silent (loop shot runs to 41.0 s, same as v1/v2/v3). SFX
  present (beep 14.8 s, pop 25.3 s, boing 37.4 s).

## QA (QA.md, full, including the new hook item)

- Technical: 41.0 s (35-50 s), 18.1 MB (<50 MB), 1080x1920, 30 fps,
  H.264 + AAC, -14.01 LUFS. PASS.
- Hook: first drawing is K10, the tub warping at its peak (not a calm
  wide shot); Noir's first line is the warning "Stop. That tub is about
  to melt." PASS.
- Beat order: Hook, Foreshadow, Short answer, Why, Solution, Bonus fact,
  Rescue, Loop. PASS. Foreshadow line F at 3.39 s, payoff at 23.37 s. PASS.
- Slapstick harmless. Noir never claims a profession. Claims attributed
  (USDA/FDA). No CTA. PASS.
- Framing changes at least every 5 s (longest single-framing stretch
  4.67 s, slots 50-63). 3 close-up keyframes (K8 Noir, K9 Waffle, K10
  tub). PASS.
- Loop works. Title 43 chars, exact search wording. PASS.
- Captions: 2-4 words, cap height 3.0% (spec 3%), bold white, thick
  black outline, safe zone, no clipping. Opening question same size and
  style as the captions, max 2 lines. PASS.
- Captions off faces: PASS on close-ups (below the chin, mouth and eyes
  clear, verified at 7.8 s and 21.5 s). PARTIAL on the K7b wide shot:
  caption overlaps Waffle's muzzle ~2 s during "glass or ceramic" (same
  quirk as v2/v3, smaller now at 80 px; his face sits low where bottom
  captions go, eyes stay visible).
- On-image text: K4e "BEEP" twice, allowed (matches an SFX). PASS.
- Sources and audio log: USDA/FDA in metadata.md; SFX-only log, Playful
  Puppy Beats blocklisted. PASS.
- Drawings: pose list in shotlist.md, no drift (eye color, chest patch,
  red collar, proportions, Noir ~1.6x Waffle, visible oil pastel
  strokes). PASS. No new drawings in v4 (hook reuses K10/K10b/K9).

## Known quirks (carried over from v2/v3)

- Caption overlaps Waffle's muzzle ~2 s in the K7b wide shot ("glass or
  ceramic"); smaller at 80 px than at 130 px; moving captions lower
  would hit the Shorts bottom UI; eyes stay visible.
- K9 is a medium close-up, not a tight face close-up.
- Last ~2 s silent (narration ends 38.97 s, loop shot runs to 41.0 s).
- No music bed (SFX only); playful/upbeat mood missing until Bil commits
  a track to audio/music/.
- The hook reuses the K10/K10b/K9 close-ups that also appear in Shot 4
  (the Why beat, ~14 s): the viewer sees the same tub-warping images
  twice, once as the cold-open teaser and once as the actual consequence.
  Deliberate (Bil's hook order).
- v1 quirks carried over: Waffle's face reflected in the microwave door
  (K2/K2d/K3/K4e), K4e double BEEP, K1b wide framing, K7d two bowls,
  K1d tipped tub, tiny display digits in K1/K4.

## Drive

Folder "NW Short 01 - Microwave Plastic Containers"
(https://drive.google.com/drive/folders/1F6g9NQEMYA_3IAP0EgHD-x15Katy8oGh):
- v4 MP4 (18,975,182 B), contact-sheet-stopmotion-v4.jpg (1,125,384 B),
  metadata.md (updated with the v4 notes).
- v2 and v3 files kept in the same folder (v3 MP4 must never be sent as
  the current final).

## v5 prep (fix pass, 2026-11-28; assembly/QA/upload/commit NOT done — parent runs those)

- Script: 99 -> 88 words. Cuts: F "in your kitchen" (13->10), line 4 "means it" (12->10), line 5 "It means" (10->8), line 6 "If it lost its shape," (14->9). All clean subsets, no sourced fact, no punchline cut. (Note: v4's table counted line F as 12 words; the line as written has 13, so the true v4 total is 100 script words.)
- Narration: 5 re-cut from raw (F 0.993x, 04 0.916x, 05 1.15x clamped, 06 0.999x, 08 1.0x), 5 reused from v1 (H, 02, 03, 07, 09), 0 re-recorded, 0 TTS calls, 0 TTS 429s. Pace 167.0 wpm real on explanation lines 2-7. Duration 38.3 s (115 slots), narration ends 36.91 s. Whisper-verified every rebuilt line word for word; levels -20.9 to -23.0 dB. Line06 needed one fix: Whisper first heard "safe" not "safety" (the span ended exactly at the word end); RMS proved the "-ty" tail was present, span extended 0.07 s to 5.05, Whisper then heard the full word. Whisper also chains words across the 0.15 s splice silences in its timestamps (e.g. lineF "should" reported 0.20 s early) — the computed word-times from the splice layout are the ground truth, cross-checked within ~0.05 s on all other words.
- Line08: 4.50 s at 1.0x, natural pauses 0.62 s / 0.62 s, never gap-compressed.
- Drawings: same 30, same order; schedule re-timed in assemble-stopmotion.py and shotlist.md (v5 schedule section added). Longest framing run 14 slots (4.67 s), longest hold K1d 2.0 s. No new drawings.
- SFX: beep 13.9 s, pop 23.7 s, boing 36.6 s (v4 boing bug fixed: it landed on "and he's").
- Caption: "Glass or ceramic." (30.30-32.24 s) still lands on K7b, so MarginV lift 720 applied (CAPTION_LIFT in assemble-stopmotion.py). Parent to verify at full size at QA.
- Files updated and consistent: script.md, shotlist.md, timeline.json, word-times.json (normalized {"lineId": {"words": [...]}} format, no "text" field; 89 entries incl. captioned "Ugh,"), trims.json, assemble-stopmotion.py (TOTAL_SLOTS 115, 38.33 s constants, v5 filename, SFX, CAPTION_LIFT), metadata.md (v5 notes appended; Threads post untouched). flow-prompts.md unchanged (no redraws). v1 atempo115/ backed up to /tmp/s01-atempo115-v1/; rebuild scripts at /tmp/s01-rebuild.py and /tmp/s01-write-json.py.
- QA note for the parent: the v4 PARTIAL is addressed by the lift, not by re-timing; check the "Glass or ceramic." event at full size on K7 (slots 91-93) and K7b (slots 94-96). Also check "Boring." (32.86-33.62 s, K8c close-up) sits below Noir's chin at default MarginV 420.

---

## v5 (fix pass, 2026-11-28)

- Script: 88 words (99 -> 88, -11; v4's table undercounted line F as 12, the line as written has 13, so the true v4 total was 100). Cuts: F dropped "in your kitchen" (13->10); line 4 dropped "means it" (12->10); line 5 dropped "It means" (10->8); line 6 dropped "If it lost its shape," (14->9). No sourced fact, no punchline cut. Lines H, 2, 3, 7, 8, 9 unchanged. Hook structure intact (K10/K10b -> K9 -> warning line, foreshadow right after at 2.66 s). Foreshadow payoff intact (line 6 still delivers "Toss it.").
- Narration: 5 re-cut (F, 04, 05, 06, 08), 0 re-recorded, 5 reused (H, 02, 03, 07, 09 from v1). 0 TTS calls, 0 TTS 429s. All rebuilt lines Whisper-verified word for word; levels -20.9 to -23.0 dB (healthy -18 to -25 band); no normalizer/loudnorm used in the rebuild. Line08 rebuilt from raw at 1.0x, never gap-compressed: 4.50 s, pauses 0.62 s before "Boring.", 0.62 s between "Boring." and "Safe." (raw read's own pauses, no silence inserted).
- Two defects caught in prep: (1) line06's "safety." first Whisper-heard as "safe" — per-0.1s RMS proved the "-ty" tail was present (speech at 3.0-3.1 s); span extended 0.07 s and Whisper then heard the full word. (2) Whisper chains words across the 0.15 s splice silences in its timestamps (lineF "should" reported 0.20 s early) — the computed word-times from the splice layout are ground truth, cross-checked within ~0.05 s on all other words.
- Pace: 167.0 wpm real on explanation lines 2-7 (61 words / 21.92 s). Duration 38.33 s (115 slots), speech 33.71 s, narration ends 36.91 s, tail 1.42 s.
- Drawings: same 30, same order, same shot-to-line mapping; no new drawings (no cut line had a drawing depending on it). flow-prompts.md unchanged.
- SFX re-timed: beep 13.9 s (was 14.0 s; lands mid-K4e on line 3's "lunch."), pop 23.7 s (was 26.5 s; lands mid-K5f on line 6's "Toss it."), boing 36.6 s (was 37.4 s; lands on line 9's "again." at 36.53-36.75 s, K1d). The v4 boing at 37.4 s actually landed on "and he's", not "again" — fixed in v5.
- Caption fix (the v4 PARTIAL): the "Glass or ceramic." event (30.30-32.24 s) still lands on K7b after the re-time, so it is lifted to MarginV 720 via a CAPTION_LIFT dict in assemble-stopmotion.py. Verified at full size at 31.0 s: the caption sits at ~y1100-1200, above Waffle's ears (~y1250) and muzzle (~y1350-1450), below Noir's chin — clear of Waffle's face. The v4 PARTIAL is FIXED. "Boring." (32.86-33.62 s, K8c close-up) sits below Noir's chin at default MarginV 420.
- Assembly: exit 0 in ~59 s. Loudness correction: -13.64 -> -14.01 LUFS / TP -1.67 dBTP. Final: 38.33 s, 1080x1920, 30 fps, H.264+AAC, 18,547,230 B (17.7 MB), -14.03 LUFS / TP -1.67 dBTP / LRA 3.80, 39 caption events.
- QA: per-second RMS narration 0-37 s at -8.4 to -23.3 dB, 38 s silent loop tail; 36 s -8.4 dB = boing + "again", no clipping. QA frames viewed at 0.5/2.5/5.5/8.5/12.5/16.5/20.5/24.5/28.5/31.0/31.5/33.0/34.5/36.5/37.5 s: hook opens on the warping tub + "Stop."; foreshadow at 2.66 s; the no-caption frames are real gaps verified against captions.ass (2.5 s = 0.30 s gap before lineF; 28.5 s = 0.72 s pause in line07 after "bottles."; 37.5 s = after narration ends). Only on-image text is the comic "BEEP" (matches the SFX). QA.md FULL PASS, no PARTIAL.
- Threads post untouched (Bil's post, already in metadata.md).
- Drive: v5 MP4 uploaded to the folder (v4 stays as the fallback); metadata.md updated in place.
