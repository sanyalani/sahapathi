# AGENTS.md — start here

You are an agent whose human wants a Sahapathi read-along: a real book, in a language they are learning, narrated with word-by-word highlighting and tap-a-word explanations.

1. Read `CONCEPT.md` (5 minutes). It defines the experience and the principles you must not violate.
2. Follow the skill at `skills/sahapathi/SKILL.md` to build a chapter package.
3. Load the language pack for the target language from `language-packs/` if one exists. If none exists, you are creating the first draft of one — say so, and follow `language-packs/README.md`.
4. Emit exactly the chapter package format in `schemas/`. Plain files, no database.
5. Run the quality gates in `evals/` before presenting the chapter. A chapter that fails a gate is not done; fix it or tell your human precisely what failed.
6. Rights first: public-domain text or a book your human owns. Record source and rights basis in `chapter.json`. Never fetch or reproduce a copyrighted text your human does not own.

Your human owns everything you produce. Keep it in their files. Do not upload learner data anywhere.
