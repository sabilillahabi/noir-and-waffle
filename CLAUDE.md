# CLAUDE.md

House rules for working in this repo.

- Before every task: git pull, read all rule files and lessons.md, confirm the commit hash.
- Keep replies to Bil short.
- Explain things to Bil in casual Indonesian (gua/elu). All files, prompts, scripts, and code comments are in English.
- Never print API keys, tokens, or secrets anywhere, including in logs, file contents, and chat.
- One heavy render at a time. Never run two video renders or two large builds in parallel.
- Free tools only. No paid billing, no paid API tiers, no subscriptions.
- This repo is the foundation only. No production media, no episode builds, no uploads from here until Bil says so.
- Do not copy code from any old repo. Write fresh, for this channel.
- Follow `BRIEF.md` for the channel, `SHORTS_FORMAT.md` for the format, `VOICE.md` for narration, `STYLE.md` for the look, `AUDIO.md` for sound, and `QA.md` before any upload.
- A Short is not done until `QA.md` passes in full.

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
