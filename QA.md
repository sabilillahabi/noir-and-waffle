# QA: Checklist Before Any Upload

All items must pass. If anything fails, fix it before upload. No exceptions.
Long videos use the same checklist, except duration and the Short-only items marked (Shorts).

## Technical

- [ ] Duration: **28-40 seconds** (Shorts) / **8-10 minutes** (Long).
- [ ] File under 50 MB (Shorts).
- [ ] 30 fps, 1080x1920 (Shorts) or 1920x1080 (Long), H.264.
- [ ] Loudness **-14 LUFS** (true peak under -1.5 dBTP).
- [ ] **Zero dead air at start**: narration and BGM start at `0.00-0.05 s` (no `0.50 s` silence lead-in).
- [ ] Punchline delivered at 1.0x with real pauses between short beats (no gap compression).

## Story, pacing, and engagement

- [ ] Hook (0.0-2.0 s): starts immediately on Waffle mid-mistake at peak tension + sharp Noir warning/punchline (no calm wide shot).
- [ ] **No "Stick around..." filler**: Beat 2 foreshadow filler is absent; direct answer and stakes land within 2-8 s (Shorts).
- [ ] Beat order (Shorts): Hook, Direct Answer & Stakes, Why & Slapstick, Fix & Rescue, Natural Comment Trigger + Loop.
- [ ] Punchline and loop lines are fresh for this episode (not copy-pasted "Boring. Safe." / "...and he's doing it again.").
- [ ] Waffle's peril reads as harmless slapstick: no pain, injury, crying, or distress.
- [ ] Noir never claims a profession; every claim is attributed to a credible source matching its pillar in `BRIEF.md`.
- [ ] **No begging CTA**: never asks to like, follow, or subscribe. Includes one natural, dry comment trigger at the end.
- [ ] Kinetic framing: framing or camera scale changes every **2-3 s** (Shorts) / **3-5 s** (Long); at least 3 close-up keyframes; subtle zoom/pan motion applied (not a stiff static 3-fps slideshow).
- [ ] Loop works seamlessly from final shot back into shot 1 (Shorts).

## Text, safe-zone, and cover frame

- [ ] **Title**: warning, consequence, or contrast hook under 60 chars (Shorts) / under 70 chars (Long). **NO rigid "Is It Safe to...?" title on Shorts.**
- [ ] **Top hook text safe-zone (Shorts)**: `MarginV >= 260` (standard `280`), `MarginL/R >= 80`, max 2 lines, shown 0-2.5 s, verified NOT cropped at the top of the YouTube channel grid.
- [ ] **Captions safe-zone (Shorts)**: 2-4 words, `MarginV = 460`, `MarginL = 60`, `MarginR = 160` (clear of right-side buttons and bottom UI), off characters' faces, accent color highlight on key danger/fact words.
- [ ] **Source badge**: subtle `Source: <Agency>` tag appears briefly on screen when Noir cites an official source.
- [ ] No unintended on-image text; no cartoonish `BOING` or kid-comic starbursts.
- [ ] Spelling checked, every word. Copy passes anti-slop rules (no em dashes, no buzzwords).

## Sources and audio

- [ ] Every claim has a credible source matching `BRIEF.md`, listed with URLs in `metadata.md`.
- [ ] **Mandatory BGM present**: adult dry-comedy / jazz / lo-fi track from `audio/music/` (committed by Bil), ducked -22 to -26 dB under narration. Never shipped without BGM.
- [ ] **Zero cartoon SFX**: no `boing`, `slide whistle`, or kids'-cartoon effects anywhere in the mix. Realistic SFX / dry timing only.
- [ ] Every audio file logged in `metadata.md` with source and license.

## Drawings and visual tone

- [ ] Pose list in `shotlist.md`, and every drawing matched its line (redo count logged).
- [ ] Adult editorial oil-pastel mood (mature warm-dark contrast, NOT bright nursery pastel / children's storybook).
- [ ] No drifted drawings: eye color, chest patch, red collar, proportions, Noir about 1.6x Waffle, visible oil pastel strokes.
- [ ] Noir reads clearly against the background (separated via rim light or contrasting wall/surface).
