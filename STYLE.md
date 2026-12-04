# Style: Adult Editorial Oil Pastel

- **Mood shift**: Adult editorial illustration (think New Yorker / editorial magazine satire meets deadpan animation), NOT a bright children's picture book.
- Oil pastel texture remains the signature medium: visible thick pastel strokes, finger-smudged blending, tactile toned paper grain. Never a smooth generic digital painting.
- **Color & lighting**: Use warm-editorial contrast with mature, grounded palettes (deep slate, muted olive, warm ochre, espresso shadows, natural tungsten/window lighting). Avoid primary-color nursery palettes or flat bright-yellow storybook backgrounds.
- Noir must still read cleanly against every background on a phone screen: separate his black fur from deeper shadows using warm rim light, sunlit walls, kitchen tile highlights, or light-toned furniture behind him.
- Characters and backgrounds are both fully rendered in this oil-pastel editorial style. No flat color fills.
- Backgrounds are real, detailed adult environments (modern apartment kitchen, cluttered desk, bedroom nightstand, grocery aisle, car interior, airport gate). A new location per Short unless the story intentionally returns to the same room.

## Channel branding (`brand/`)

- Profile picture, YouTube banner, and Facebook cover must match the adult editorial tone: high-contrast warm-dark palette, clean bold editorial sans/serif typography, Noir's deadpan expression front and center. Never use bright yellow backgrounds or comic-book display fonts.

## Model sheets

- `characters/noir_turnaround.jpg`, `characters/waffle_turnaround.jpg`, `characters/pose_sheet.jpg`, `characters/noir_expressions.jpg`.
- Attach all four as reference to EVERY Flow generation. No generation runs without them.
- The pose sheet includes the camera-tap pose only as an optional gag. It is not the opening and never appears in a shot template.

## Locked character descriptions

Copy these word for word into every prompt. Do not paraphrase them.

- Noir: black cat standing upright like a human, medium build (slim but not skinny), half-closed lazy yellow-green eyes, small smug smile, small white patch on his chest, long curly tail.
- Waffle: chubby fawn pug on four legs, short legs, curly tail, black face mask, big round shiny eyes, tongue sticking out, bright red collar.
- Noir is about 1.6x Waffle's height.

## Frames, motion, and cover framing

- Every drawing is one full scene, characters and location together. Never paste characters onto a background.
- Make one location reference image per Short first (the wide keyframe). Attach it to every drawing of that Short.
- **Camera motion is ENABLED in both Shorts and Long videos**:
  - Combine 3-fps stop-motion drawings (`STOPMOTION.md`) with smooth subtle camera motion in assembly: micro punch-in zooms (`1.0x -> 1.06x` on punchlines, reveals, and danger beats), gentle slow push-ins or horizontal pans on talking holds, rhythmic cuts every 2-3 seconds in Shorts, and small camera shake on impacts.
  - Keep camera moves crisp and intentional so the video feels like kinetic adult edutainment rather than a static 3-fps storybook slideshow.
- **Cover frame (frame 0.0 s)**: Design the first drawing so the upper-safe band (`y = 260-460` on 1080x1920) has uncluttered background space for the top hook text, ensuring the Short looks clean and uncropped in the YouTube channel grid.

## Drift

- If a frame drifts, regenerate it. Drift means: wrong eye color, missing chest patch, missing red collar, wrong body proportions, wrong size ratio between Noir and Waffle, or slipping into cute children's-book pastel tones.
- Never ship a drifted frame.

## Location lock

- Every drawing in a Short uses that Short's own wide keyframe as the location reference. Never mix two different rooms in one Short. If a drawing comes back in a different room, it is drift: redo it.
- Staging continuity: if a character is on the bench/bed/couch, they stay there until the script moves them, with an in-between drawing.
