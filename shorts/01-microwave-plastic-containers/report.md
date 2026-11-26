# Short #1 — Production Report (v2, stop-motion)

Title: "Is It Safe to Microwave Plastic Containers?" (43 chars)
Final: `output-sm/Noir and Waffle - Short 01 Microwave Plastic Containers - STOPMOTION v2.mp4`
41.0 s, 1080x1920, 30 fps, H.264 + AAC, 18,238,218 B (17.4 MB, under the 50 MB cap).
Loudness: -14.46 LUFS integrated, true peak -1.25 dBTP (measured on the muxed file).
Narration: Varo, 164 wpm, 98 words, 10 lines. Pace 164 wpm.
Drive folder: https://drive.google.com/drive/folders/1F6g9NQEMYA_3IAP0EgHD-x15Katy8oGh

## What changed in v2 (per the new rules, baseline cbffdb0)

- 3 close-up keyframes added with hub-and-spoke drawings: K8 (Noir's face,
  for "Nobody tested it" and the Foreshadow promise), K9 (Waffle's reaction
  when the tub warps), K10 (the tub warping inside the microwave), plus
  edits K8b (mouth open), K8c (glass bowl rim), K10b (tub clearly warped).
- 7 old drawings superseded (files kept, not in the cut): K2c, K4b, K4c,
  K4d, K5d, K6c, K7c. Unique drawings in the v2 cut: 30 (target 30-36).
- Captions rebuilt to the new spec (see the size note below).
- Music removed: "Playful Puppy Beats" is blocklisted in AUDIO.md and
  `audio/music/` has no Bil-committed track, so this cut is SFX only.
  Missing mood: a playful, upbeat bed.
- Threads post pasted into metadata.md (Bil's text, verbatim).
- First upload per the new BRIEF: Tuesday 1 December 2026, 00:00 WIB
  (supersedes the old Friday 02:00 slot).

## Drawings added and redo count

Batch C, Flow, 2026-11-26 11:07-11:26 WIB (19 minutes), Nano Banana 2.1,
9:16, all 5 reference files attached to every generation. 8 generations
for 6 drawings. All 6 verified by my own viewing against their pose lines
before assembly (see the redo log in shotlist.md).

| Drawing | Attempts | Notes |
|---------|----------|-------|
| K8 | 3 | Attempt 1: Flow "high demand" error, no image. Attempt 2: failed my pose check (face did not fill the frame, unplanned pug face in the microwave window). Attempt 3: PASS. |
| K8b | 1 | PASS. |
| K8c | 1 | PASS. |
| K9 | 1 | PASS (framing is a medium close-up, not a tight face close-up, but the face dominates and all pose elements are there; accepted). |
| K10 | 1 | PASS. |
| K10b | 1 | PASS. |

## Render time

First v2 build: 11:27:14-11:28 WIB (~1 min). Caption-fix rebuild:
11:29:51-11:30:45 WIB (~1 min). Both runs exit 0.

## Caption size — deviation from the spec (reported, not edited into the rule)

SHORTS_FORMAT.md says captions cap height about 7-8% of the frame height.
My first v2 render used DejaVu Sans Bold 190 px (cap height ~138 px =
7.2% of 1920). QA failed it: the word "microwaving" is ~1380 px wide at
190 px, wider than the 1000 px usable line, so libass clipped it at both
frame edges, and the 3-line blocks covered the characters' faces.
Measured with PIL: "microwaving" fits only up to ~135 px. The final uses
DejaVu Sans Bold 130 px (cap height ~95 px = 4.9% of 1920), the largest
size where every word fits inside the frame. No word clips, and the text
sits below Noir's chin in the close-ups. This deviates from the 7-8%
figure; the deviation is reported here per CLAUDE.md ("Who edits what":
Aboy does not edit rule files). A narrower font (e.g. DejaVu Sans
Condensed Bold) could get closer to 7-8% without clipping, if Bil wants
bigger captions.

## QA (QA.md, full checklist)

- Technical: duration 41.0 s (35-50) PASS; size 17.4 MB (<50) PASS;
  30 fps, 1080x1920, H.264 + AAC PASS; -14.46 LUFS, TP -1.25 dBTP PASS.
- Story/format: beat order Hook, Foreshadow, Short answer, Why, Solution,
  Bonus fact, Rescue, Loop PASS; foreshadow line F at 3.39 s with the
  payoff ("Warped or melted? Toss it.") at 23.37 s PASS; slapstick harmless
  (Waffle startled, no pain) PASS; Noir never claims a profession PASS;
  every claim attributed to USDA/FDA in metadata.md PASS; no CTA in the
  video PASS; framing changes at least every 5 s (longest single-framing
  stretch 4.67 s) PASS; 3 close-up keyframes (K8, K9, K10) PASS; loop
  works (Shot 8 returns to the hook setup) PASS.
- Text: title exact search wording, 43 chars PASS; captions 2-3 words at
  a time, bold white, thick black outline, inside the safe zone PASS;
  off the characters' faces: PARTIAL, see the known quirks below;
  no on-image text except comic SFX words (K4e "BEEP" twice, matches the
  beep SFX) PASS; spelling spot-checked against the script PASS; anti-slop
  PASS (script is Bil-approved).
- Sources/audio: every claim sourced in metadata.md PASS; music only from
  audio/music/ PASS (none present, SFX only, disclosed); every audio file
  logged with source + license in metadata.md PASS (3 synthesized SFX).
- Drawings: pose list in shotlist.md PASS; every drawing matched its line,
  redo count logged PASS; no drift (yellow-green eyes, white chest patch,
  bright red collar, Noir ~1.6x Waffle, visible oil pastel strokes, bright
  kitchen, no dark scenes) PASS.
- Audio throughout: per-0.5 s RMS verified, narration present 0.5-38.97 s
  with natural inter-line pauses; SFX at 14.8 s (beep), 25.3 s (pop),
  37.4 s (boing) all present in the mix.

## Known quirks (accepted, named up front)

- Caption overlaps Waffle's muzzle in the K7b wide shot during "glass or
  ceramic" (about 2 s). Waffle's face sits low in wide shots, where bottom
  captions go; moving the captions lower would put them into the Shorts
  bottom UI. His eyes stay visible.
- K9 framing is a medium close-up, not a tight face close-up (accepted
  at generation; the face dominates and all pose elements are there).
- Last ~2 s of the video are silent: narration ends at 38.97 s and the
  loop shot runs to 41.0 s (same as the v1 build).
- No music bed (SFX only). The playful/upbeat mood is missing until Bil
  commits a track to audio/music/.
- Carried over from v1: Waffle's face reflected in the microwave door
  (K2/K2d/K3/K4e); K4e "BEEP" twice (allowed); K1b kept K1's wide framing;
  K7d two bowls; K1d tub tipped on the floor; tiny unreadable display
  digits in K1/K4.

## Files delivered to Drive

- `Noir and Waffle - Short 01 Microwave Plastic Containers - STOPMOTION v2.mp4`
- `contact-sheet-stopmotion-v2.jpg` (30 drawings, schedule order)
- `metadata.md` (title, description, sources, audio log, pinned comment,
  Threads post)
