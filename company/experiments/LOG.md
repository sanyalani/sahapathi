# Experiment log (Strategy Office)

One entry per experiment. Pre-register hypothesis and bar before running.
Format: id, date, level (product/playbook/pack/marketing/company), hypothesis,
baseline, bar, result, codified-as (commit/file) or killed.

| ID | Date | Level | Hypothesis | Baseline | Bar | Result | Codified |
|---|---|---|---|---|---|---|---|
| EXP-000 | 2026-12-18 | company | Stranger agents can build a passing chapter from repo alone | n/a | ≥4/5 lint+sync pass, gloss ≥95% | pilot done (not counted): 13 stumbles, fixes shipped; official build 1 attempted 2026-12-19, NOT RUN (Codex unauthenticated, 401) — gate untouched, preflight codified | evals/exp-000-scoring.md |
| EXP-001 | 2026-12-18 | pack | Pattern glosses cut taps/1k words in Bengali Ch.2 by 20% | Ch.1 tap rate | −20% | not run yet | — |
| EXP-002 | 2026-12-18 | playbook | Ambiguity audit halves agent questions per build in 2 revisions | EXP-000 count | −50% | not run yet | — |
| EXP-003 | 2026-12-18 | product | Fresh-context gloss spot-check predicts human-audit errors | 100-gloss audit | threshold found | calibration set fixed 2026-12-19: agent census 122/126 (96.8%), human audit pending | evals/gloss-audit-2026-12-19.md |
| EXP-004 | 2026-12-18 | company | Half of founder escalations belong in CEO mandate | 30-day log | rights amended | logging | — |
