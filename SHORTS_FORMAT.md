# Shorts Format

- 9:16 vertical, 1080x1920, 30 fps, **28-40 seconds**. Duration follows the script; keep it tight to hit >85% APV. Never pad a Short to 42+ seconds.
- Word budget: **70-85 words** of narration. If a script runs longer, cut words; never speed up the voice above 1.15x to fit.
- Max file size 50 MB. H.264, preset veryfast, so renders stay quick.
- Drawings follow `STYLE.md` and `STOPMOTION.md`. Audio follows `AUDIO.md` (mandatory dry-comedy BGM, realistic SFX, zero cartoon boing/slide-whistle).

## Zero-silence start and structure

**NO 0.50 s dead-air lead-in.** Narration, BGM, and action start immediately at **0.00-0.05 s**.
**NO "Stick around..." foreshadow filler.** Beat 2 from v1 is permanently removed because it kills 0-5 s retention.

Beat order, in this order:
1. **Hook (0.0-2.0 s)**: Open at `0.00 s` on Waffle mid-mistake at peak visual tension (tub warping, phone overheating under a pillow, door-frame blank stare, checkout trap) paired with Noir's sharp warning or deadpan punchline (e.g. "Stop. That yogurt tub is about to melt into your lunch."). No greeting, no tagline, no calm wide establishing shot.
2. **Direct Answer & Stakes (2.0-8.0 s)**: Give the real answer and the concrete consequence immediately. No filler promises.
3. **Why & Slapstick (8.0-18.0 s)**: Explain the real mechanism using a named credible source while Waffle hits the harmless slapstick consequence on screen. Display a subtle source badge (`Source: USDA`, `Source: FTC`, etc.) when the source is named.
4. **Fix & Rescue (18.0-30.0 s)**: 1-2 concrete steps viewers can apply today, while Noir performs the fix on screen to save Waffle. Vary the punchline per episode (never repeat "Boring. Safe." in every Short).
5. **Natural Comment Trigger + Loop (30.0-38.0 s)**: Noir drops one dry, natural question that invites viewers to confess, debate, or react in the comments (e.g. "Be honest, how long has that rice been on your counter?" or "Tell me you don't sleep with your phone under the pillow."), then Waffle starts repeating the mistake to loop cleanly back into shot 1. Vary the loop line per episode (never repeat "...and he's doing it again." on every video).

- Noir talks directly to the viewer, looking at the camera.
- No title cards. No end cards.

## Engagement and CTA rules

- **NEVER** beg for likes, follows, or subscribes ("Like and subscribe!", "Follow for more!"). No on-screen CTA banners.
- **DO** end with one natural, dry-comedy comment trigger spoken by Noir (Beat 5) that fits the topic and sparks debate or relatable confessions.
- Pair it with a pinned comment that continues the conversation (drafted in `metadata.md`).

## Framing and motion

- Change framing or camera move every **2-3 seconds** (never let a static 3 FPS wide shot sit for 5+ seconds).
- Plan at least 3 close-up keyframes per Short: Noir's deadpan face for punchlines, Waffle's reaction, and the object/hazard/trigger itself.
- Use subtle punch-in zooms (1.0x to 1.06x) on key reveals and punchlines, smooth micro-pans on wide holds, and rhythmic cuts synced to speech beats and SFX. See `STYLE.md` and `STOPMOTION.md`.

## Loop

- The final shot must lead visually and rhythmically back into shot 1 so replays feel seamless. Plan the loop in `shotlist.md`.

## Title

- **NEVER** use rigid SEO titles like "Is It Safe to...?" on Shorts.
- Use a warning, consequence, or contrast hook under 60 characters (e.g. "Don't make this plastic mistake!", "Never reheat rice like this", "Why doorways erase your memory").
- No hashtags in the title unless explicitly tested; keep hashtags in the description.

## Safe-zone, cover frame, and captions

YouTube Shorts UI and the channel profile grid crop the top and bottom edges and place buttons on the right. Every text element MUST stay inside the verified safe zone on 1080x1920:

- **Top hook text (`Style: Q`)**:
  - `Alignment = 8` (top-center), **`MarginV = 280`** (never `110`, which gets sliced off on the channel grid), `MarginL = 80`, `MarginR = 80`.
  - Max 2 short lines, 68-76 px bold editorial sans, high contrast (white with thick dark outline or subtle dark editorial backing pill).
  - Show from `0.00 s` to `2.50 s` only so it serves as a clean, uncropped grid cover without cluttering the rest of the video.
  - Keep frame `0.00 s` visually clean in the top band (`y = 260-460`) so the hook text never collides with faces.
- **Spoken captions (`Style: Cap`)**:
  - Burned-in, 2-4 words at a time, spoken words only (strip every TTS tag).
  - `Alignment = 2` (bottom-center), **`MarginV = 460`** (clear of Shorts bottom title/description UI), **`MarginL = 60`**, **`MarginR = 160`** (clear of right-side like/comment/share buttons).
  - Font size ~76-80 px bold white with thick black outline. Highlight 1 key danger/fact word per important beat in a warm editorial accent color (e.g. amber `#FFD166` or coral red `#FF5A5F`) so the pacing reads like modern adult edutainment.
  - Keep captions off characters' faces; use `CAPTION_LIFT` to safe upper-mid band (`MarginV = 1350`, i.e. `y ~ 570` from top, well below top UI) only when a close-up fills the lower frame.
- **Source badge (`Style: Src`)**:
  - Small, clean editorial tag (e.g. `Source: USDA` or `Source: FTC`) at top-left or upper-safe band (`y ~ 280-320`, `MarginL = 60`) for 2-3 seconds when Noir cites an official source. Signals credibility to adult viewers and OCR algorithms.

## Pinned comment and Threads

- Every Short gets a pinned comment tied to Noir's Beat 5 question or asking what habit Waffle should ruin next. Draft it in `metadata.md`.
- The Threads post is written in the director chat and pasted into `metadata.md`.
