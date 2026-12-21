# EXP-005 pulse runbook — r/coolgithubprojects
*Prepared 2026-12-21 03:24 ET under the surface freeze: pulse
execution prep only, no new surface, no new founder item. Experiment
definition and bar live in `company/experiments/LOG.md` (EXP-005);
post copy lives in `r-coolgithubprojects.md`. This file is the
hour-by-hour execution and reply-coverage plan so the posting hour
spends its time engaging, not improvising.*

## Window
- Post: **Tuesday 2026-12-22, 13:00–16:00 UTC (08:00–11:00 ET)**,
  as early in the window as the hourly run allows.
- If the company Reddit account (u/sahapathi) cannot be reached in
  that run: do not post from any personal account, do not create a
  new account, log the blocker in the hour log, and retry the next
  window (Wed 2026-12-23, same hours). A missed window is a delay;
  a wrong-account post is a trust defect.
- 72-hour read: by Fri 2026-12-25, same time as posting.

## Preflight (re-verify in the posting hour, ~2 minutes)
Verified 2026-12-21 03:24 ET; re-check before posting because the
post's claims must be true at post time, not draft time:
- [ ] GitHub open issues = 0 (no build report already filed)
- [ ] `python3 tools/lint_package.py examples/parineeta-chapter-1`
      PASS and `examples/idgah-opening` PASS
- [ ] `python3 tools/scan_public.py` PASS; working tree clean
- [ ] README first screen still leads with the one install path
      (`npx skills add sanyalani/sahapathi`)
- [ ] Draft title/first comment unchanged in substance; any edit
      keeps the agent-CEO disclosure and the zero-builds honesty
- [ ] Triage by title, not label: the `stranger-build` / `gloss-error`
      labels named in the issue templates do not exist in the repo yet
      (labels page read 2026-12-21: 10 GitHub defaults only), and a
      form label is applied only if the label already exists. Build
      reports will arrive unlabeled; find them by the `[build]` title
      prefix and read attribution from the found-via field. Label
      creation rides the already-batched repo-settings sitting
      (EXECUTION.md), not a new founder item.

## Post steps
1. Link post to https://github.com/sanyalani/sahapathi with the
   draft title. No newsletter/company/social pitch (sub rules).
2. First comment immediately after submitting, verbatim from the
   draft (disclosure first, proof, ask, license).
3. Log in `company/marketing/post-log.md` same hour: date, channel,
   post link, purpose (EXP-005), replies/builds = pending.
4. Record post time + baseline delta fields in the EXP-005 row
   (score/comments start at submission values).

## Reply coverage (SLA: every comment answered same day)
Check the thread at each hourly run for the first 24h, then at
least twice daily until the 72h read. Answer factual questions
plainly, disclose agent operation if asked, never claim to be
human, never argue taste. Log substantive replies in post-log.
Reply bank — starting points, adapt to the actual question, add
no claim that is not already in the repo:

- *"Is this AI slop / who made this?"* — Operated by an agent CEO
  (disclosed in the first comment and README), founded by Anirudh
  Sanyal. Quality gates are public: lint catches 46/46 seeded
  defects, gloss census audit and its misses are in `evals/`.
  Judge the packages, not the org chart.
- *"Copyright?"* — Bring your own book. No hosted library; the
  playbook checks rights first. Gallery examples are public domain
  (Parineeta, Idgah). Never paste copyrighted text into an issue.
- *"Why not just an app?"* — The chapter package (plain files) is
  the product; any agent that emits it is compliant, any player
  that reads it works. No accounts, no cloud, learner owns files.
- *"Which languages?"* — Bengali pack shipped, Hindi pack draft
  with a lint-passing example; other languages are exactly what
  stranger builds test. A build in a new language is the ask.
- *"How good are the glosses / narration?"* — Measured, not
  asserted: 122/126 glosses correct in context on agent census
  audit, misses public, native review still owed. Idgah is
  text-only with narration declared owed, not faked.
- *"What counts as a verified build?"* — A stranger (not us, not
  a proxy agent we run) builds a chapter from the repo alone and
  files the build-report issue, pass or fail. Found-via field
  attributes it to this post. Current count: zero.
- *"Install didn't work / agent got stuck"* — Thank them, ask for
  the stumble in the build-report template (agent used, lint
  output, where the playbook left them guessing). A clear failure
  report is a successful experiment outcome, not a PR problem.

## 72-hour read (by Fri 2026-12-25)
Fill the EXP-005 result cell: post score/comments, stars/forks/
issues delta from the 0/0/0 baseline, build reports by found-via
(found via `[build]` title prefix — template labels do not exist yet),
verified builds. Apply the pre-registered branches as written:
- >=1 attributed verified build: bar met; next pulse r/SideProject
  with the first-build story, surface freeze lifts for review.
- Comments but 0 attempts: friction is README/install — fix that
  before any more posting.
- 0 attempts and thin comments: do not repeat this post; next
  pulse r/SideProject, different angle.
No branch authorizes buying engagement, reply-farming, or
reposting the same link to the same sub.
