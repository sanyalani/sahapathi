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
| EXP-005 | 2026-12-20 | marketing | A disclosed r/coolgithubprojects link post (Tue-Thu 13:00-16:00 UTC, draft ready, rules verified on-platform) sends builder-wedge strangers who attempt a build, not just upvote | 2026-12-20 03:24 ET: 0 stars, 0 forks, 0 open issues, 0 public posts, 0 stranger builds (GitHub read-back; repo traffic not readable via connector, not claimed) | >=1 verified stranger build report attributed to the post within 72h of posting; secondary: any build attempt (pass or fail) or substantive comment thread | POSTED Tue 2026-12-22 10:19 ET: https://www.reddit.com/r/coolgithubprojects/comments/1yr2tl4/sahapathi_your_agent_turns_a_book_you_own_into_a/ (first comment 10:20 ET, disclosure verbatim; visibility ~10:36 ET in /new, 1 comment, no filter notice, author-view caveat in DECISIONS). Baseline at post: 0 open issues, 0 builds. Owed push of required found-via template still blocked (remote 0b17a12) — attribution by timing + found-via where present. 72h read by Fri 2026-12-25 10:19 ET. 72h read: post score/comments, stars/forks/issues delta, build reports by found-via source, verified builds. If 0 attempts: do not repeat same post — next pulse r/SideProject, different angle; if comments but 0 attempts, friction is README/install, fix that before more posting | company/marketing/drafts/r-coolgithubprojects.md, build-report found-via field |
