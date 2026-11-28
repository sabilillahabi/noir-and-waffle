# Voice: Gemini TTS

- Model: gemini-3.8-flash-tts. Voice: Varo. Noir is the only speaking voice.
- Target pace: about 160-170 wpm. The Gemini TTS API has no numeric speaking-rate field, so set pace through the style prompt ("speaking rapidly", "brisk, clipped delivery") and measure the real wpm after synthesis. If a line comes back slow, re-time it with atempo (pitch-preserving) instead of re-recording.
- Source for the syntax below: Google Cloud, "Gemini TTS prompting guide" (Gemini 3.8 Flash TTS / Flash-Lite), updated 2026-11-20. Recheck the guide before changing the pipeline.

## Request shape

```json
{
  "contents": [{
    "role": "user",
    "parts": [{
      "text": "Wait... <short pause> did you hear that? <gasp> Someone's at the door.",
      "speechMetadata": {"style": "whispered, nervous"}
    }]
  }],
  "generationConfig": {
    "responseModalities": ["AUDIO"],
    "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Varo"}}}
  }
}
```

The guide shows the voice in a shortened form (`"voice": "Kore"`). In the Gemini API the voice sits at `speechConfig.voiceConfig.prebuiltVoiceConfig.voiceName`. Use that field.

## Controls (use all of them)

- Turn-level style: put sustained delivery in `speechMetadata.style`. One short string per line. Noir's four base styles: "deadpan", "smug", "mock-concerned", "sudden alarm". Reuse the exact same short string whenever a line needs that delivery, so the voice stays stable.
- Inline tags (angle brackets, in the text, at the exact spot): pauses `<short pause>` (~250 ms) and `<long pause>` (~1 s or more); breathing `<breath>`, `<heavy breath>`, `<exhales>`, `<pant>`, `<sigh>`; laughter `<laugh>`, `<chuckle>`, `<giggle>`, `<snicker>`, `<cackle>`; reactions `<gasp>`, `<cough>`, `<sneeze>`, `<throat-clearing>`, `<snort>`, `<tsk>`, `<argh>`; sounds `<sob>`, `<cry>`, `<whimper>`, `<groan>`, `<yawn>`, `<growl>`, `<grunt>`, `<grr>`, `<hiss>`, `<scream>`, `<shout>`, `<shriek>`, `<moan>`, `<cheer>`; delivery `<whispering>` / `<whispers>`, `<shouting>`, `<sarcasm>`, `<robotic>`, `<extremely fast>`. Stick to human vocalizations, not non-vocal sound effects.
- Emphasis: CAPITALIZE the word to stress it.
- Hesitation: ellipses (`...`), commas, dashes (`--`).
- Custom pronunciation: IPA between slashes, e.g. `/niːv/`.
- Backchannels (multi-speaker only, not used here): wrap listener reactions in pipes, e.g. `|oh hmm|`.

## Writing lines for the ear

- Short sentences. One idea each. Noir's lines are spoken, not read.
- Never put a long persona paragraph in `style`. Long style blocks are the main cause of voice drift. Design the persona once, then send only a short style string per line.
- Test a line with an empty `style` first. Add a style string only when the line needs a nudge.
- Never put age, gender, names, or permanent accent changes in `style`. Those are fixed by the voice, not the style.
- Strip every tag from the text before captions and metadata. Captions show the spoken words only.

## Punchlines and pauses

- The rescue punchline (e.g. "Glass or ceramic. Boring. Safe.") and any short one-word beats are delivered slowly for comic timing: atempo 1.0x (never lifted), and NEVER gap-compressed.
- Keep a real pause between one-word beats: about 0.5 s between "Boring." and "Safe.", and about 0.3 s before the first beat. Insert silence in the edit if the TTS read doesn't have it.
- Gap compression is allowed only on long explanation lines, never on punchlines, the hook warning, or the loop sigh.
- The overall pace target (about 160-170 wpm) is measured on explanation lines; punchlines are excluded from it.

## Fitting the time

- Never use atempo above 1.15x or gap compression just to hit a target duration. If the narration doesn't fit 35-50 s at a natural pace, shorten the script.
- Keep breathing room: about 0.2-0.3 s between lines.
