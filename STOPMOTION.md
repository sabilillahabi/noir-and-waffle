# Stop-motion

How to make a stop-motion Short (or a stop-motion test) in this repo.
Referenced from `STYLE.md`. The rules here override the general
still-motion guidance in `STYLE.md` wherever they differ.

## Format

- 3 drawings per second. Output 1080x1920 at 30 fps: each drawing is held
  10 frames.
- Shift each drawing 1-2 px randomly (one offset per drawing, not per
  output frame) so it feels re-shot by hand.
- Alternate between 2 subtle paper-texture overlays, one per drawing.

## Hub-and-spoke editing

- Each shot has one keyframe. The keyframe is the shot's first drawing.
- Every drawing in that shot is an EDIT of the shot keyframe, never an
  edit of the previous drawing. Errors never carry forward.
- Never generate a fresh drawing mid-shot. A drawing that fails is redone
  from the keyframe.

## Absolute pose prompts

- Every drawing's prompt describes the FULL state of the scene: where
  Waffle is, his pose, ears, fur, and tongue; Noir's pose, eyes, and tail
  position; the microwave and the kitchen.
- Never write only the change ("change a little", "lean in more"). The
  model re-interprets small-change prompts and drops beats.
- Copy the style lock and the locked character descriptions from
  `STYLE.md` word for word into every prompt, as usual.

## Looping motions

- Looping motions (tail sway, panting) are generated once per cycle
  drawing and reused. Never regenerate the same cycle drawing.

## Pose list first

- Before generating anything, write one line per drawing in the shot's
  `shotlist.md`, in strict cause-and-effect order (for example, the beep
  visual comes BEFORE the flinch, never after).
- Never add actions that are not in the script.
- Noir must visibly act in every shot (eye roll, head turn, paw gesture).
  A shot where Noir only stands still is not a shot.

## Verify after every drawing

- Compare each generated drawing to its line in the pose list before
  moving on to the next drawing.
- If any intended change is missing, or an unplanned change appears (a
  new pose, a reset position, an invented gesture), redo that drawing
  from the keyframe before moving on.
- Log the redo count per drawing in the test or episode report.

## Standard method

Hub-and-spoke editing, absolute pose prompts, pose list first, and
verify-and-redo after every drawing are the standard method for every
Short, not just for tests. Every Short is produced this way.

## Drawing budget

- Target 30-36 unique drawings per Short.
- A drawing's base hold is 10 frames (1/3 s). Use holds (the same
  drawing across several slots) and cycles for the rest of the runtime.
- While Noir talks, use a 2-3 drawing mouth/expression cycle instead of
  new drawings.
- Reuse a shot's keyframe for other shots in the same location.
- A reused drawing is still one drawing in the budget; a reused keyframe
  counts once.

## On-image text

- Small comic sound-effect words (BEEP, BOING, POP, ZAP) are allowed
  when they match an SFX in the Short.
- Any other text in a generated image is a defect. Redo the drawing.
  This covers labels, signs, button text, and comic words that do not
  match an SFX.
