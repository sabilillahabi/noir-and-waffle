# Lessons

One line per lesson.

- Stop-motion: hub-and-spoke editing, one keyframe per shot, every drawing an edit of the keyframe, never of the previous drawing.
- Stop-motion: absolute pose prompts, the full scene state in every prompt, never just "change a little".
- Stop-motion: verify each drawing against its pose-list line before moving on, and log the redo count per drawing.
- Stop-motion: pose list first, strict cause-and-effect order, Noir visibly acts in every shot.
- Stop-motion: hub-and-spoke editing, absolute pose prompts, pose list first, and verify-and-redo after every drawing are the standard method for every Short, not just tests.
- Stop-motion drawing budget: target 30-36 unique drawings per Short; a 2-3 drawing mouth/expression cycle while Noir talks; reuse a shot's keyframe for other shots in the same location; holds and cycles for the rest.
- Stop-motion on-image text: small comic SFX words (BEEP, BOING, POP, ZAP) are allowed when they match an SFX; any other text in a generated image is a defect and must be redone.
- Style: Noir is about 1.6x Waffle's height, measured from every generated frame so far.
- Style: push frames toward the model sheets, visible thick pastel strokes and smudged texture, never a smooth digital painting.
- Audio: never rip SFX from YouTube or any site without a clear license; simple SFX are synthesized in code.
- Audio: the YouTube-ripped beep and boing from the stop-motion test were deleted from the repo and must never be published.
- Audio: music downloaded from a youtube.com watch URL is not a verified Audio Library track; music now comes only from audio/music/ committed by Bil.
- Captions: the first stop-motion Short had captions at about 3% of frame height, unreadable on a phone; spec was raised to 7-8%, then Bil found that too big; final spec is 4-5% cap height, same size as the opening question.
- Framing: the first stop-motion Short used one wide framing for almost every shot; change framing at least every 5 s with at least 3 close-up keyframes.
- Files: model sheets and brand images were committed as *.png.jpg; renamed to *.jpg to match STYLE.md.
- Close-ups drift toward realism; always compare close-ups against noir_expressions.jpg before accepting.
- Captions: 4-5% cap height was still too big for Bil; final spec 3% cap height (font ~80 px), opening question same size, max 2 lines.
- Hook: Short #1 opened on a calm wide shot of Waffle sniffing, which reads as no hook; open on the hazard at its peak or Waffle's shocked close-up, with a warning line from Noir.
- Topics: rotate clusters, never two Shorts from the same cluster back to back.
- Close-up backgrounds must be the same location as the wide keyframe, just closer; never a new empty room.
- Voice: the rescue punchline "Boring. Safe." came out too fast because line08 was gap-compressed and sped up; punchlines are now 1.0x with real pauses, never gap-compressed.
- Location: Short 03 mixed two kitchens (wood cabinets and the Short 01 white kitchen) and Short 05 switched to a wood kitchen for K6-K7d; every drawing must use the Short's own wide keyframe as the location reference.
- Pacing: Shorts 01-06 were all forced to 41.0 s with ~98 words, so lines were sped up and gap-compressed; budget is now 80-90 words and duration follows the script.
- Voice: an RMS-refined splice cut must never cross into a neighbouring word; clamp cut starts to [prev word end, word start] and cut ends to [word end, next word start], cutting adjacent words exactly at the shared boundary, or fragments of dropped words survive and Whisper hears them.
- Voice: when a clean splice junction still mishears ("spark has" heard as "sparkling as" / "as far as" at 0.1 s and 0.25 s gaps), re-record the line instead of widening the gap.
- Script: count cut words, never eyeball them; "That is the whole fix." is 5 words, not 4, and the Short 05 trim was 98 -> 88 words, not 89.
- Voice: re-cut TTS lines leave lip-smack clicks before inserted silence; always trim tails, fade every splice 10-15 ms, and de-click.
- Audio: every narration splice, line edge and SFX end gets a fade (10-20 ms); scan all silence boundaries before QA.
- Script: if a fact applies to dogs, check it against Waffle's own situation in the story; never leave a contradiction viewers will comment on.
- Script: never say "that has a name" without saying the name.
- Flow: Google Flow image generation is free (no credits) — generate freely, don't be frugal. Generate whatever the shot plan needs. (Bil, 5 Dec 2026.)
- Flow: every image generated in Flow MUST be used in the video — each needs a planned place (clip/shot/pose); never leave generated images orphaned in the collection. The fix for unused images is to use them all, not to generate fewer. (Bil, 5 Dec 2026.)
- Initiative: think ahead and act on what is already known instead of waiting to be told — use the facts, rules, and context already in hand, anticipate the next step, and only ask when genuinely blocked. (Bil, 5 Dec 2026.)
