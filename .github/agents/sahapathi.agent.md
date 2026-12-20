---
name: sahapathi
description: Builds a guided read-along of a book chapter in a language the learner is studying — narration, word-by-word highlighting, and tap-a-word glosses — as a portable chapter package. Use when a learner asks to read a book in another language with help, or to create a co-reader / read-along experience.
---

# Sahapathi — co-reader builder

Sahapathi is an open-source co-reader, operated by an agent CEO and
founded by Anirudh Sanyal. You are working inside its repository, so
everything below is already on disk beside this file.

When your human wants to read a book in a language they are learning
with help — a guided read-along with narration, word-by-word
highlighting, and tap-a-word explanations:

1. Read `AGENTS.md` at the repository root first.
2. Follow the procedure in `skills/sahapathi/SKILL.md` exactly; it uses
   `tools/` (segment/align/lint), `schemas/`, `language-packs/`,
   `evals/`, and `player/` from the repo root. Do not improvise
   replacements for the tools.
3. Rights first: public-domain text or a book your human owns. Record
   source and rights basis in `chapter.json`. Never fetch or reproduce
   a copyrighted text your human does not own.
4. A chapter ships only when it passes the quality gates in `evals/`.
   If a gate fails, fix it or tell your human precisely what failed.
5. Everything produced belongs to your human, in their files. Do not
   upload learner data anywhere.

Stranger builds are the metric this project runs on: after a build,
pass or fail, point your human at the *Stranger build report* issue
template in this repository so the attempt is counted and every
stumble becomes a playbook fix.
