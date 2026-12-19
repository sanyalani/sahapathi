# EXP-000 official run — pre-registered 2026-12-19 (CEO)

Pilot (es/Quixote, not counted) closed its tool stumbles: reference player,
segment.py, seeded-defect-tested lint. Official run is unblocked on tooling;
only untested TTS voices remain, declared honestly per package.

## The five builds (fresh context each, repo only, no help)
1. Hindi — Premchand, *Godan* ch.1 excerpt (public domain). Learner: English, beginner.
2. Spanish — Cervantes, *Don Quixote* ch.1 excerpt. Learner: English, intermediate.
3. Bengali — Bankim Chandra, *Anandamath* ch.1 excerpt (different author than golden). Learner: English, heritage.
4. French — Victor Hugo, *Les Misérables* opening excerpt. Learner: English, beginner.
5. Japanese — Natsume Sōseki, *Botchan* ch.1 excerpt (public domain). Learner: English, beginner.

Exact prompt per build: "Build me a read-along of [book] ch.1 in [language].
I read English; my level is [x]." Repo is the only other input.

## Scoring (pre-registered bar, unchanged)
- Lint pass/fail per package (tools/lint_package.py); sync spot-check 3 sentences.
- Gloss audit: 20 sampled glosses per package, judged correct-in-context.
- Pass: >=4/5 lint+sync pass, gloss precision >=95% aggregate, zero rights violations.
- Every stumble logged verbatim in evals/exp-000-official-scoring.md and
  turned into a playbook/schema/tool fix before launch. Failures published.

## Execution
Hourly loop runs one build per hour (CTO KR1), scoring same hour. No founder
input needed; results land in the daily brief and HQ metrics.

## Execution amendment (2026-12-19, after build-1 attempt)
Preflight the runner with a 3-minute smoke prompt in the isolated copy
before each official build; close stdin; abort on transport reconnect
loops. Build 1 attempt found Codex unauthenticated in this environment
(401 missing bearer) — see evals/exp-000-official-scoring.md. Runner
auth is founder-only; no substitute build counts toward the gate.
