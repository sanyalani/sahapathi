# Decision log

- **2026-12-18 — Name: Sahapathi.** সহপাঠী, co-reader. The agent is a fellow student, not a teacher.
- **2026-12-18 — Bring-your-own-book.** No hosted library, ever. Copyright solved by architecture.
- **2026-12-18 — The chapter package is the product.** Player and agents are replaceable; the format and quality bar are the asset.
- **2026-12-18 — No hosted app/accounts/streaks.** Learner state lives in learner files.
- **2026-12-18 — Launch gate:** no public launch before the stranger-agent test and one generality proof pass.
- **2026-12-18 — Licenses:** code MIT; concept/playbook/docs CC BY 4.0.
- **2026-12-18 — Founder approved the name Sahapathi and end-to-end CEO mandate.** CEO runs repo, product, marketing, expansion; founder retains launch/spending/external-commitment approval.
- **2026-12-18 — Gloss-density guardrail is level-dependent.** Founding chapter glosses ~18% of tokens (prefix-matched) for a heritage reader and works; the ~5% guardrail applies to beginners. Lint warns, humans judge.
- **2026-12-18 — Example audio not committed to git.** Packages declare `audio_included: false`; narration ships via releases or regeneration.
- **2026-12-18 — Founder cadence:** daily decisions brief + weekly CEO report.
- **2026-12-18 — Strategy Office established** for recursive self-improvement within the charter; mission changes remain founder decisions.
- **2026-12-18 — Everything on GitHub, public, CEO-managed.** Founder created sanyalani/sahapathi; founding snapshot pushed (7dc0a41, 37 files, listing the 7 local commits). Founder directed public visibility and end-to-end CEO operation, superseding private-until-gate. Launch *announcement* still waits for stranger-agent proof; the repo itself is public and managed in the open.
- **2026-12-18 — Text-only is a legitimate package state** (EXP-000 pilot): declared `audio_included: false`, no timings, narration owed and named. Never fake timings. Lint passes with warning.
- **2026-12-18 — EXP-000 pilot run** (Spanish/Quixote, not counted toward the 5): concept/schema/gloss craft transferred; build pipeline (TTS guidance, player, segment.py, pack-draft procedure) did not. 13 stumbles logged in evals/exp-000-scoring.md; doc+lint fixes shipped same hour.
- **2026-12-19 — Reference player shipped** (`player/index.html`, CTO KR2): one static page, no dependencies/network, opens any package folder from disk; timed highlighting, tap-a-word, honest text-only and missing-audio states, saved words local + learner.json export/import. Closes EXP-000 pilot's top remaining stumble (no player). Remaining pilot stumbles: no segment.py, no tested TTS voices in any pack.
- **2026-12-19 — segment.py shipped** (`tools/segment.py`, CTO KR2): deterministic script-aware segmentation (bn/hi/es/en/fr/de presets), stable IDs, word-for-word invariant verified on write and by `--check`; align.py shares the splitter and lint fails on text.json/text.txt divergence. Golden example now ships text.json. Closes the EXP-000 pilot's last tool stumble; only untested TTS voices remain. align/lint/segment tool trio complete — official EXP-000 builds are unblocked on tooling.
- **2026-12-19 — One repo for now; split company from product when community contributions start** (or at launch). Founder decision. Boundary stays clean: company/ folder moves intact when split triggers.
