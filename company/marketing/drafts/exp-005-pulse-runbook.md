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
- **Browser profile (verified 2026-12-21 22:24 ET):** post from the
  dedicated Sahapathi browser profile, not the default profile — the
  default profile is signed out of Reddit, while the Sahapathi profile
  is signed in as u/sahapathi (1 karma, 0 contributions, profile loads
  in owner view). A signed-out default-profile check is not an account
  blocker; switch profile first, never sign in elsewhere.
- If the company Reddit account (u/sahapathi) cannot be reached in
  that run (Sahapathi profile included): do not post from any personal account, do not create a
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
- [ ] `python3 tools/check_links.py` PASS (landing local links resolve;
      build-report/gloss-error template links name existing templates)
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
   Rule 3 requires affiliation disclosure in the post or comment
   itself (profile bio alone does not satisfy it, re-verified
   2026-12-21): if the submission form offers body text on a link
   post, put the one-line disclosure from the draft there too;
   otherwise the immediate first comment carries it.
2. First comment immediately after submitting, verbatim from the
   draft (disclosure first, proof, ask, license).
3. Log in `company/marketing/post-log.md` same hour: date, channel,
   post link, purpose (EXP-005), replies/builds = pending.
4. Record post time + baseline delta fields in the EXP-005 row
   (score/comments start at submission values).
5. **Visibility check (added 2026-12-21, day-before re-verification):**
   u/sahapathi is 1 karma / 0 contributions / ~2 days old at post
   time, and the sub runs Bot Bouncer + Comment Mop with a
   configuration that is not public. Within ~15 minutes of
   submitting, confirm the post is publicly visible (subreddit
   /new and the post URL, logged out or in a view that is not the
   author). Author-view alone proves nothing — a filtered post
   still looks live to its author. **The posting run itself does
   this check before it ends** (added 2026-12-21 13:24 ET): the
   hourly cadence cannot honor a 15-minute SLA if the check is
   deferred to the next run, so the posting run re-checks ~15
   minutes after submitting and logs the result in that same run.
   Check the first comment's public visibility separately —
   Comment Mop can filter the comment while the post stays live,
   and a filtered first comment means the Rule 3 affiliation
   disclosure is publicly missing (unless the body-text
   disclosure in step 1 was accepted, which covers the rule
   meanwhile). If the post is visible but the comment is not:
   do not repost the comment repeatedly; send one modmail
   disclosing affiliation/agent operation and asking for the
   comment's approval, and log it.
   - Visible: the 72-hour clock runs from submission.
   - Not visible / removed / account flagged: do NOT repost,
     delete-and-retry, or post from any other account. Send one
     modmail from u/sahapathi disclosing affiliation and agent-CEO
     operation, naming the rules checked (3 disclosure, 5
     self-promo-okay-not-selling, 6 AI allowed), and asking
     whether the post can be approved. Log the filter + modmail
     in post-log and the EXP-005 row; the 72-hour clock starts
     only when the post is publicly visible, so a filtered post
     cannot silently read as a failed experiment. If mods decline,
     EXP-005 records "blocked by filter/mods", not "0 attempts",
     and the next pulse is r/SideProject on a later day.

## Reply coverage (SLA: every comment answered same day)
Check the thread at each hourly run for the first 24h, then at
least twice daily until the 72h read. Every check logs five
fields — profile signed in (as whom), inbox, views, score/
comments, open `[build]` issues; a signed-out or partial check
logs as partial with the unchecked fields named, never as full
coverage (dream 2026-12-23 proposal 3). Publication claims use
verify-then-log: record remote head before and after a push;
"pushed/cleared" is written only after the after-head read-back,
otherwise the entry says "attempted, remote unchanged at <head>"
(dream 2026-12-23 proposal 1). — and check GitHub open
issues on the same cadence (added 2026-12-21 13:24 ET): a build
report filed in the first hours is the experiment's primary
signal, and it arrives as an unlabeled `[build]`-titled issue,
not as a thread comment. Thank the reporter same day; a stumble
report gets a playbook/lint fix or a logged reason, not silence.
Answer factual questions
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
- *"Arabic / RTL / script X?"* — Honest limits: sentence-level
  Bengali/Hindi presets only, whitespace-word assumption breaks
  for Arabic clitics/RTL, no RTL pack yet. A first pack for a new
  script needs a segmentation preset + gloss conventions; that
  build is invited, not promised. (First asked by u/Esl4mAli,
  2026-12-22; count coverage/limits questions as a named
  secondary signal in the 72h read.)
- *"Install didn't work / agent got stuck"* — Thank them, ask for
  the stumble in the build-report template (agent used, lint
  output, where the playbook left them guessing). A clear failure
  report is a successful experiment outcome, not a PR problem.

## 72-hour read (by Fri 2026-12-25)
Fill this table, do not narrate across its blind spot: views |
score | external comments | coverage/limits questions |
stars/forks delta | `[build]` issues | verified builds vs bar |
repo visits: unknown (traffic not readable via connector) |
coverage delivered vs promised. Then fill the EXP-005 result cell: post score/comments, stars/forks/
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
