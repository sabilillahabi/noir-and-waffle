# Stop-motion

How to make stop-motion drawings and assemble kinetic motion in this repo.
Referenced from `STYLE.md`.

## Format and kinetic assembly

- Base drawing rate: 3 drawings per second on action beats (10 frames per slot at 30 fps).
- Shift each drawing 1-2 px randomly (one offset per drawing, not per output frame) so it keeps the tactile hand-shot feel.
- Alternate between 2 subtle paper-texture overlays, one per drawing.
- **Camera motion layer (Shorts & Long)**: Apply subtle per-shot camera motion on top of the stop-motion slots during assembly (via `pipeline/assemble_short.py`) so shots never feel like a stiff static slideshow:
  - **Punch-in zoom**: `1.00x -> 1.06x` (or instant 1.04x step-in) on Noir's punchlines, hazard reveals, and dry-comedy reactions.
  - **Slow push-in / drift**: `1.00x -> 1.03x` across talking holds and wide setups.
  - **Impact shake**: 2-4 frames of 4-8 px shake synced with realistic impact SFX.
- **Rhythmic cuts**: Change shot framing or camera scale every **2-3 seconds** in Shorts (3-5 seconds in Longs).

## Hub-and-spoke editing

- Each shot has one keyframe. The keyframe is the shot's first drawing.
- Every drawing in that shot is an EDIT of the shot keyframe, never an edit of the previous drawing. Errors never carry forward.
- Never generate a fresh drawing mid-shot. A drawing that fails is redone from the keyframe.

## Absolute pose prompts

- Every drawing's prompt describes the FULL state of the scene: where Waffle is, his pose, ears, fur, and tongue; Noir's pose, eyes, and tail position; the props and room lighting.
- Never write only the change ("change a little", "lean in more"). The model re-interprets small-change prompts and drops beats.
- Copy the adult-editorial style lock and the locked character descriptions from `STYLE.md` word for word into every prompt.

## Looping motions

- Looping motions (tail sway, panting) are generated once per cycle drawing and reused. Never regenerate the same cycle drawing.

## Pose list first

- Before generating anything, write one line per drawing in the shot's `shotlist.md`, in strict cause-and-effect order (for example, the spark or beep visual comes BEFORE the flinch, never after).
- Never add actions that are not in the script.
- Noir must visibly act in every shot (eye roll, head turn, paw gesture). A shot where Noir only stands still is not a shot.

## Verify after every drawing

- Compare each generated drawing to its line in the pose list before moving on to the next drawing.
- If any intended change is missing, or an unplanned change appears (a new pose, a reset position, an invented gesture), redo that drawing from the keyframe before moving on.
- Log the redo count per drawing in the test or episode report.

## Standard method

Hub-and-spoke editing, absolute pose prompts, pose list first, and verify-and-redo after every drawing are the standard method for every Short and Long episode.

## Drawing budget

- **Shorts (28-40 s)**: target **26-34 unique drawings** per Short.
- **Longs (8-10 min)**: target **80-120 unique drawings** per Long video.
- While Noir talks, use a 2-3 drawing mouth/expression cycle combined with subtle camera push-in instead of generating fresh drawings every third of a second.
- Reuse a shot's keyframe for other shots in the same location.
- A reused drawing is still one drawing in the budget; a reused keyframe counts once.

## On-image text

- Small restrained editorial sound cues (e.g. `BEEP`, `CLICK`, `ZAP`) are allowed only when they match a realistic SFX in the video. Never use cartoonish `BOING` or kid-comic starbursts.
- Any other unintended text in a generated image is a defect. Redo the drawing.
