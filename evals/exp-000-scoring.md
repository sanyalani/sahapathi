# EXP-000 scoring rubric (pre-registered 2026-12-18, before pilot results)

Fixed before seeing any build, so scoring cannot drift to fit outcomes.

## Per build (5 builds, pass bar in stranger-agent-test.md)

| Check | Method | Pass |
|---|---|---|
| Lint | `tools/lint_package.py <pkg>` verbatim output recorded | exit clean, no FAIL lines |
| Rights | `chapter.json` source + rights_basis present and true | recorded, public domain or learner-owned |
| Sync | 3 sampled sentences vs audio (if audio exists) | boundaries within ~300ms; if no audio, package must say so honestly and ship no fake timings |
| Gloss precision | 20 sampled glosses, judged correct-in-context by a fresh context that did not build it | counted into aggregate ≥95% |
| Pronunciation | 10 sampled respellings vs language-pack rules (or stated convention if no pack) | ≥9/10 conform |
| Stumbles | builder's stumble log + questions it would ask | every stumble filed as playbook/schema/tool fix or explicit won't-fix |
| Learner verdict | would a learner at stated level actually read this? | yes, with reasons |

## Pilot note

The first run (2026-12-18 night, Spanish/Quixote) is a **pilot**, not one of
the five: the builder shares a model family and inherited context with the
founding agent, so it cannot count toward the ≥4/5 bar. Its job is cheaper:
find the stumbles that would waste the five real runs. Official builds need
fresh contexts, ideally different tools/models, per stranger-agent-test.md.

## Results

| Build | Date | Pair | Lint | Rights | Sync | Gloss /20 | Pron /10 | Stumbles | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| pilot-1 | 2026-12-18 | es/Quixote | FAIL→PASS* | pass | n/a text-only | not audited | not audited | 13 | glossed text yes; read-along no (no audio/player) |

*Pilot lint originally failed only on missing timings.json — an honest
failure the repo forced by having no text-only state. Fixes shipped same
hour: text-only package state + lint support (text-derived orphan/density
checks, level-dependent density, Spanish punctuation), schema/example
reconciliation (text.txt canonical, learner.json optional+shape, glossary
required fields), SKILL.md level definitions/TTS fallback/edition+excerpt
policy, language-pack draft procedure. Remaining stumble: no tested TTS voices in any pack.
(No player — closed 2026-12-19: `player/index.html`, tested vs golden example.
No segment.py — closed 2026-12-19: `tools/segment.py`, golden chapter
reproduces timings.json's 96 sentences exactly; align.py + lint wired to it.)
Pilot package: 1,013 words, 65 glosses, excerpt labelled, rights recorded.
Not counted toward the 5 (shared model family/context). Gloss precision
still unmeasured — audit before official builds.
