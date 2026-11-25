# Audio

## Music

- Music comes only from `audio/music/`, committed by Bil from YouTube Studio's Audio Library, each file with a license note in `audio/music/README.md`.
- Never download music from youtube.com watch URLs or any third-party upload, even if it claims to be "Audio Library" or "royalty-free".
- If `audio/music/` has no suitable track, render with SFX only and no music bed, and tell Bil which mood is missing.

## SFX

- NEVER rip audio from YouTube videos or any site without a clear license.
- Simple SFX (beep, boing, pop, whoosh, ding, thud, zap) are synthesized in code (ffmpeg/numpy), stored in `audio/sfx/`, and logged as "synthesized, original". Reuse an existing synthesized file before making a new one.
- Other SFX (meow, door, crowd, etc.) come only from files Bil commits to `audio/sfx/` from the YouTube Audio Library, with a license note in `audio/sfx/README.md`.
- Pixabay downloads are blocked for automated agents (Cloudflare). Pixabay files are only used if Bil downloads and commits them with the URL and license.
- Log every track and every SFX in the video's `metadata.md` with its source and license. No audio file ships unlogged.
- If any track gets a Content ID claim, replace it and add it to the blocklist below.

## Blocklist

- "Playful Puppy Beats" (sourced from a youtube.com watch URL, not a verified Audio Library download). Do not use.

## Mix

- Loudness normalized to -14 LUFS (two-pass loudnorm).
- Noir's voice always sits above the music. Duck the music under his lines.
