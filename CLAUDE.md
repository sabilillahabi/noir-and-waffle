# CLAUDE.md

House rules for working in this repo.

- Before every task: git pull, read all rule files and lessons.md, confirm the commit hash.
- Keep replies to Bil short.
- Explain things to Bil in casual Indonesian (gua/elu). All files, prompts, scripts, and code comments are in English.
- Never print API keys, tokens, or secrets anywhere, including in logs, file contents, and chat.
- One heavy render at a time. Never run two video renders or two large builds in parallel.
- Free tools only. No paid billing, no paid API tiers, no subscriptions.
- Do not copy code from any old repo. Write fresh, for this channel.
- Follow `BRIEF.md` for the channel, `SHORTS_FORMAT.md` for the Short format, `STOPMOTION.md` for how drawings are made, `STYLE.md` for the look, `VOICE.md` for narration, `AUDIO.md` for sound, `LONG_FORMAT.md` for long videos, `QA.md` before any upload, and `PUBLISH.md` for posting.
- A video is not done until `QA.md` passes in full.

## Who edits what

- Rule files are owned by Claude (Bil's director chat): `CLAUDE.md`, `BRIEF.md`, `SHORTS_FORMAT.md`, `LONG_FORMAT.md`, `STOPMOTION.md`, `STYLE.md`, `VOICE.md`, `AUDIO.md`, `QA.md`, `topics.md`, `README.md`, and the templates in `shorts/_template/`.
- Muse (Aboy) executes production and does NOT edit rule files. If a rule looks wrong or blocks production, report it to Bil instead of changing it.
- Muse may append to `lessons.md` (one line per lesson) and owns everything inside production folders (`shorts/NN-*`, `longs/NN-*`), `pipeline/`, and `audio/sfx/` synthesized files.
- Music in `audio/music/` and licensed SFX are committed by Bil only.

## Production folders

- Each Short lives in `shorts/NN-slug/` (e.g. `shorts/01-microwave-plastic-containers/`), each long in `longs/NN-slug/`.
- Commit the text files there: `script.md`, `shotlist.md` (with the pose list), `metadata.md`, and the production report.
- Do not commit heavy media (MP4, generated frames, contact sheets). Those go to the video's Drive folder.

## Flow organization (Google Flow)

- A main collection named "Noir & Waffle" holds everything for this channel.
- Every video gets its own collection BEFORE any image is generated, named "NW Short 01 - <topic>", "NW Short 02 - <topic>", ... and "NW Long 01 - <topic>", ...
- Model sheets and brand images go in "NW Characters & Brand".
- Test generations go in "NW Tests".
- If Flow can't nest collections, keep them all at top level with the "NW" prefix so they sort together.
- Never leave Noir & Waffle images loose outside a collection.

## Google Drive organization

- A main folder "Noir & Waffle" holds everything for this channel. Create it once if it doesn't exist; never create duplicates.
- Inside it: subfolders "Shorts", "Longs", "Characters & Brand" and "Tests".
- Every video gets its own folder BEFORE any upload, using the same name as its Flow collection: "Noir & Waffle/Shorts/NW Short 01 - <topic>/", "Noir & Waffle/Longs/NW Long 01 - <topic>/".
- Upload the final MP4, thumbnail(s), contact sheet and metadata.md into that video's folder. Never upload loose files to the Drive root or the main folder.
- After uploading, reply with the folder link.
