# Audio

- Music from the YouTube Audio Library first. It is cleared for YouTube, and a claim can be disputed with the library entry.
- Pixabay is allowed, mainly for SFX. Music from Pixabay is a second choice, not the default.

## SFX

- NEVER rip audio from YouTube videos or any site without a clear license. The YouTube-ripped beep and boing from the stop-motion test were deleted from the repo and must never be published.
- Simple SFX (beep, boing, pop, whoosh, ding, thud) are synthesized in code (ffmpeg/numpy), stored in `audio/sfx/`, and logged as "synthesized, original".
- Other SFX come only from `audio/sfx/` files that Bil downloads from the YouTube Audio Library and commits with a license note.
- Log every track and every SFX in the Short's `metadata.md`, with its source URL and license. No audio file ships unlogged.
- If a Pixabay track gets a Content ID claim, replace it and add it to the blocklist below. Do not use a blocklisted track again.

## Blocklist

- (empty)

## Mix

- Loudness normalized to -14 LUFS.
- Noir's voice always sits above the music. Duck the music under his lines.
