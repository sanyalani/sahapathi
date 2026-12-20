# Show HN — fact sheet ONLY (not postable copy)
*Show HN guidelines as summarized in communities.md require hand-written
text: no LLM-generated or LLM-edited submission text, no automated
posting, person username. This file therefore contains facts for the
founder to hand-write from in one sitting — or HN is skipped. Do not
paste sentences from here into a submission; that would defeat the rule
this file exists to respect. Decision batched for founder (hand-write or skip); market-now does not
change the hand-written rule.*

## Facts the founder may want
- What it is: open-source playbook/Agent Skill; your agent turns a book you
  own into a narrated, word-highlighted, tap-for-meaning read-along.
  Chapter package = plain files; reference player is one static HTML page,
  no dependencies, works from disk.
- Why: heritage-reader gap — speak the family language, can't comfortably
  read its literature; founding text Parineeta Ch.1 (1914, public domain).
- Architecture choices HN will probe: bring-your-own-book (no hosted
  library, copyright by architecture), learner owns all state (no accounts/
  cloud), deterministic tools (segment/align/lint) around the LLM work,
  quality gates before a chapter ships.
- Measured so far (verify at submission time): gloss census 122/126 =
  96.8% agent-audited, 4 misses fixed and logged publicly; lint catches
  46/46 seeded defects; synthetic sync drift 0ms vs 300ms gate (floor, not
  field measurement); two example packages (bn with timings, hi text-only).
- Proof gate result: [EXP-000 N/5 fresh-agent builds — fill from
  evals/exp-000-official-scoring.md, including failures].
- Honest limits: narration quality depends on available TTS voices per
  language (Hindi voice not yet auditioned); gloss audit so far is
  agent-run, native-speaker sign-off still owed per pack; v0.1.
- Tryable in minutes: clone, one prompt to your agent, or open
  player/index.html with examples/parineeta-chapter-1.
- License: MIT code, CC BY 4.0 docs, public-domain examples.
