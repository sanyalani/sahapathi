# Reference player

One static page — `index.html` — that opens any chapter package
(`schemas/chapter-package.md`) from the learner's own disk. No build step,
no dependencies, no network, no accounts. Any other player that reads the
package format is equally compliant; this one exists so a stranger's first
build is readable the minute it passes lint.

**Use:** open `index.html` in a browser, then drop the chapter-package
folder onto it (or use Open folder / Open files).

**What it does**

- Timed packages: narration with word-by-word highlighting; tap a word to
  hear it from there and see pronunciation, meaning-in-context, and the
  modern form. Speed control 0.6–1.3×; spacebar play/pause.
- Text-only packages (declared `audio_included: false`, no timings):
  renders the glossed text and says plainly that narration is still owed.
  It never invents timings.
- Timings without committed audio (the golden example): renders the text,
  names the missing narration from `audio_note`, tap-a-word still works.
- Gloss lookup matches lint's rule: exact surface (punctuation stripped),
  else the longest glossary key that prefixes the surface (inflected form
  of a lemma).
- Saved words: star from the gloss popup; stored in `localStorage` on the
  learner's machine only, exportable as `learner.json` (schema shape in
  `schemas/chapter-package.md`). A `learner.json` inside the package is
  imported on open. Nothing is uploaded, ever.
- `companion.md` renders below the text (escape-first minimal markdown).

**Tests:** `node player/test_player.js` — extracts the pure core from
`index.html` and checks it against the golden example (flattening,
monotonic starts, word-at-time, gloss coverage, text-only parsing) plus
the offline guarantee (no external URLs/scripts/styles).
