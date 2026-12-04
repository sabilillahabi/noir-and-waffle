# Audio

## Zero-silence start

- **NO 0.50 s dead-air lead-in.** Narration, BGM, and opening SFX start immediately at `0.00-0.05 s`.

## Music (mandatory)

- **Every Short and Long video MUST include a subtle background music bed** from `audio/music/`. Never ship a dry narration-only render.
- **Tone**: Adult dry comedy / editorial edutainment only (upright-bass sneaky jazz, lo-fi chill groove, subtle marimba/pizzicato editorial bed, warm understated acoustic). Never use hyperactive kids' cartoon loops, nursery xylophones, or silly circus tracks.
- Music comes only from `audio/music/`, committed by Bil from YouTube Studio's Audio Library (or verified royalty-free source), each file with a license note in `audio/music/README.md`.
- Never download music from youtube.com watch URLs or any third-party upload, even if it claims to be "Audio Library" or "royalty-free".
- If `audio/music/` is empty or lacks a suitable track, **stop and tell Bil** before final render so a licensed track can be committed. Do not ship a silent-music video.

## SFX (realistic + dry timing only)

- **FORBIDDEN (kids' cartoon SFX)**: `boing`, `slide whistle`, `cartoon spring`, `silly honk`, `waa-waa`, or rubbery slapstick pops. Delete or stop referencing any cartoon SFX from new renders.
- **Use instead**:
  - Realistic everyday foley/SFX matching the scene (microwave hum and ding, electrical crackle/buzz, sizzling pan, ceramic clink, receipt printer, door click, phone vibration, car chime).
  - Dry comedic timing accents (clean short whoosh on punch-in zoom, subtle low thud, crisp UI tick for source badge, or a brief BGM drop-out for a deadpan beat).
- NEVER rip audio from YouTube videos or any site without a clear license.
- Simple clean SFX (microwave beep/ding, subtle thud, clean whoosh, UI tick, static buzz) may be synthesized in code (ffmpeg/numpy), stored in `audio/sfx/`, and logged as "synthesized, original". Reuse an existing approved file before making a new one.
- Realistic foley SFX (door, ceramic, sizzle, crowd, meow, pant) come from files Bil commits to `audio/sfx/` from the YouTube Audio Library, with a license note in `audio/sfx/README.md`.
- Pixabay downloads are blocked for automated agents (Cloudflare). Pixabay files are only used if Bil downloads and commits them with the URL and license.
- Log every track and every SFX in the video's `metadata.md` with its source and license. No audio file ships unlogged.
- If any track gets a Content ID claim, replace it and add it to the blocklist below.

## Blocklist

- "Playful Puppy Beats" (sourced from a youtube.com watch URL, not a verified Audio Library download). Do not use.
- `sfx_boing_synth.wav` and any `boing` / `slide_whistle` / `cartoon_spring` SFX (triggers children's-cartoon classification and hurts adult retention). Do not use in Short 07+ or any Long video.

## Mix

- Loudness normalized to **-14 LUFS** (two-pass linear loudnorm, true peak under -1.5 dBTP).
- Noir's voice always sits cleanly above the music. Duck the BGM to **-22 dB to -26 dB** relative to narration while Noir speaks, and let it breathe subtly (+3 to +4 dB) on short visual beats or drop cleanly for a deadpan pause.
- Every narration splice, line edge, and SFX end gets a 10-20 ms fade to prevent clicks.
