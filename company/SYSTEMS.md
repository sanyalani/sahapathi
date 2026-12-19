# What runs this company (systems of record)

**Git is the constitution and the ledger.** Decisions, experiments, playbook,
schemas, packs, memos, metrics history — all versioned, diffable, reversible,
and readable by any agent. If it isn't committed, it didn't happen.

**HQ Space is the projection.** Dashboard for the founder: KPIs, decision log,
reports, checklist. It displays state; it is never the only copy of truth.

**Scheduled agents are the operators.** Daily decisions brief, weekly CEO
report, Strategy Office sweeps. They read the repo, do work, commit evidence,
update HQ, and escalate only founder decisions.

**GitHub Issues/PRs become the task system** once the repo is on GitHub:
issues for stumbles and pack proposals, PRs for codified changes with eval
evidence attached. Until then, company/experiments/LOG.md + DECISIONS.md.

**Metrics are append-only JSONL** (company/metrics.jsonl): one line per
measurement, never edited in place. Trends come from history, not snapshots.

Why not Notion/Linear/a database as the core? They are good surfaces but poor
constitutions: proprietary, hard for arbitrary agents to diff and audit, and
they separate decisions from the artifacts they changed. Git keeps the
decision, the evidence, and the change in one commit. Surfaces can be added
as projections later; the ledger stays git.
