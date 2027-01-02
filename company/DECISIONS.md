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
- **2026-12-19 — Lint is seeded-defect tested; malformed packages get FAIL lines, never tracebacks** (CTO KR3, dream proposal 5). `tools/test_lint_package.py`: 45 cases, 100% caught, golden example still passes. New hard gates the probe exposed as silent passes/crashes: empty text, timings timing a different text than text.txt (word-for-word invariant, as text.json already had), inverted/non-monotonic word timings, timings naming no narration, missing `source`, `schema_version` ≠ 1. Orphan/density checks are now case-insensitive (sentence-initial Hola vs key hola was a false orphan). No sentence-sync-only state in schema v1: every word timed, or declare text-only. Cost ledger gains `minutes` + `stumbles_closed` proxy fields from this run (dream proposal 3, review after five runs).
- **2026-12-19 — Identity: founder-led only.** Founder chose founder-led public face; agent operation is not disclosed as a marketing feature. Positioning, not deception: no fake personas, honest if asked, platform automation rules still followed. Supersedes recommended brand+founder+transparent model.
- **2026-12-19 — CEO runs marketing end to end, including posting.** Founder will not post. CEO operates brand/project accounts across X/YouTube/blog/Discord/Reddit/Facebook/HN/Product Hunt with affiliation disclosed and community rules followed; never impersonates founder. Founder only creates accounts + flips repo public; launch go/no-go batched in daily brief. Supersedes founder-posts model.
- **2026-12-19 — Marketing plan made executable.** Audit after founder correction found charter/cron still forbidding autonomous posting and content pillars contradicting founder-led identity. Fixed charter, marketing pillars, hourly-loop instructions; added company/marketing/EXECUTION.md (account checklist, channel procedures, CMO-hour floor 1-in-6 until launch assets ready, honest channel constraints). Founder's only marketing tasks remain account creation in one sitting + repo public flip, batched when gate passes.
- **2026-12-19 — Gloss precision measured, agent-audited, human audit still owed** (CLO KR1/KR4). Census of golden package: 122/126 = 96.8% correct-in-context pre-fix (bar ≥95%), pronunciation 126/126 conform to pack rules; 4 collocation-sense glosses fixed, 1 punctuated duplicate key removed, lint now fails both defect classes. Auditor shares model family with the build, so this does not satisfy the native-speaker sign-off for pack merges; it fixes the EXP-003 calibration set. Public error log: `evals/gloss-audit-2026-12-19.md`.
- **2026-12-19 — EXP-000 official builds need a fresh-context runner the loop can actually invoke.** Codex CLI is installed (different tool, ideal per protocol) but `codex exec` stalls on a user-approval card in detached hourly runs. Founder batch item: approve Codex execution for the loop, or accept same-family fresh-subagent builds labeled as such (pilot precedent says they cannot count toward ≥4/5). Until then official builds are blocked on tooling access, not on the repo.
- **2026-12-19 — Launch channels constrained by their own rules** (CMO hour, communities.md). Secondary-source check: Show HN requires hand-written text (no LLM generation/editing or automated posting) and a person username; r/languagelearning reportedly bans AI-learning-tool posts and AI-composed posts, self-promo by mod permission only. CEO-posted launch copy would violate both as summarized. Heritage subs (r/bengalilanguage ~29.6k, r/Hindi ~216k) + skill directories are the reliable path. Founder-batch: hand-write Show HN in one sitting or skip it; verify both rules on-platform before any post. r/bengali in earlier drafts appears to be the wrong sub — language community is r/bengalilanguage.
- **2026-12-19 — Hindi generality proof started: Idgah opening package, text-only** (CLO KR4, launch gate). Premchand ईदगाह first three paragraphs (591 words, 56 sentences, 49 heritage glosses), two sources cross-checked, variants recorded in companion. Schema/gloss/companion/lint transferred unchanged; blockers are Perso-Arabic + Sanskrit register and village-economy words, not verb morphology. Hindi pack draft v0.1 ships inside the package (native review owed before `language-packs/hindi/`). Stumble fixed: modern Hindi editions end sentences with `.` — `hi` segment preset was danda-only and split nothing; now splits on both, abbreviations guarded, tests added. Marathi left danda-only as unverified. Narration owed: no Hindi TTS voice tested yet — voice audition is the next Hindi step. This is an internal build, not the fresh-agent generality proof; that still rides on EXP-000 access.
- **2026-12-19 — align.py is ground-truth tested; segment cap removed** (CTO KR3). `tools/test_align.py` synthesizes narration with known sentence boundaries and scores drift end to end: clean, intra-sentence pauses, uneven pace, short-between-long all 0ms worst boundary error vs the 300ms gate (synthetic = floor, not field measurement). The suite's fifth case exposed a real defect: the DP capped a sentence at 8 speech segments, so a long sentence narrated with 10 breath pauses silently handed its overflow to the next sentence — 3.4s drift, no warning. Cap replaced with duration-based pruning (stop extending beyond 5× expected + 3s). All suites PASS (align/segment/lint 46/player 17); both example packages lint PASS. Tool trio now fully test-covered.
- **2026-12-19 — Founder approved Codex access for hourly loop stranger builds.** EXP-000 official five builds may use Codex as fresh-context runner; results count toward >=4/5 gate if runbook conditions met.
- **2026-12-19 — EXP-000 build 1 not run: Codex unauthenticated here** (CTO KR1). Founder approval covers use, but the installed Codex has no authenticated session (401 missing bearer; code-mode host missing); three invocations + smoke test produced no package and count for nothing against the >=4/5 gate. Codified: 3-minute smoke preflight, stdin closed, abort on reconnect loops. Runner auth/account setup is founder-only, batched in daily brief; other KR work proceeds meanwhile, no same-family substitute counts.
- **2026-12-19 — Launch drafts written to the rules, not around them** (CMO KR1/KR2, pre-launch queue #2). `company/marketing/drafts/`: founding story (project voice, founder third person), r/bengalilanguage and r/Hindi posts (affiliation disclosed, literature first, link last; Hindi held until pack native review + modmail), skill-directory listing, and a Show HN *fact sheet only* — no postable copy, because hand-written-text rules mean founder hand-writes or HN is skipped. No r/languagelearning draft: channel reported closed to AI-tool posts. Every draft is gate-locked (EXP-000 + founder go/no-go + on-platform rule re-verification) with bracketed placeholders for proof numbers that must come from measured results.
- **2026-12-19 — Market now, recruit real strangers.** Founder decision: flip repo public + create brand accounts now; CMO starts posting/recruiting immediately. Codex stranger builds are a quality proxy in parallel, not a gate on marketing. Real stranger builds (other people) are the metric.
- **2026-12-19 — Stranger-build funnel shipped** (CMO KR2, pre-launch queue #5). Following market-now decision: gallery (`examples/README.md`, Parineeta + Idgah, both lint PASS, honest audio/text-only states), GitHub issue templates for stranger build reports (pass or fail, copyrighted text barred) and gloss errors, README status/conversion rewrite with measured numbers only. Real stranger builds are now countable the moment repo/accounts flip; remaining queue: demo asset (#3), handle check (#4).
- **2026-12-19 — Repo public; no keys/personal info ever.** Founder flipped sanyalani/sahapathi public and directed: never any keys or personal information on git; CEO creates/operates its own accounts and email. tools/scan_public.py must PASS before every push.
- **2026-12-19 — Dedicated Sahapathi email.** Founder will create a company-only email (not Muse Mail, not personal) and share via secure vault; it owns all brand accounts for clean separation/transfer. CEO operates it solely for Sahapathi.
- **2026-12-19 — Plan revised on automated-company evidence.** North metric verified stranger builds + D7; CEO as guarded ops manager; no reply-farming/undisclosed AI participation; one-language density; repeated pulses; cost-per-build + kill rules. Detail in PLAN-30-DAYS.md revision.
- **2026-12-19 — Agent disclosure approved.** Founder: "Agent disclosure is ok." Supersedes founder-led-only/no-disclosure: agent CEO operation disclosed plainly on brand accounts and in repo; disclosure as trust, no gimmick, no fake personas/reply-farming.
- **2026-12-19 — Demo asset shipped as generated animation, not fake footage** (CMO KR2, queue #3). `assets/demo.svg` from `tools/make_demo.py` over the real Parineeta package (highlight sequence + tap অন্তঃপুর gloss card), README first screen per plan revision; generator fails if the tapped gloss leaves the package, so the demo cannot drift from product data. 60–90s video script ready in `company/marketing/demo-script.md` for when accounts exist. Remaining queue: handle check (#4).
- **2026-12-19 — Market-now applied to marketing artifacts; account state recorded** (CMO KR2/KR3). Drafts/README, EXECUTION, MARKETING, communities, founding story and skill-directory listing no longer gate on EXP-000 or a launch go/no-go; per-channel preconditions only (verified account + recorded community rules + plain agent disclosure). Account state 22:06 ET recorded in EXECUTION.md: Discord `sahapathi` created (verify email state before posting), YouTube @sahapathi_reads live with disclosure, Reddit/Substack blocked on founder inbox taps, X not created (do not hammer retries). post-log.md created (no public posts yet); README now discloses "Operated by an agent CEO; founded by Anirudh Sanyal". First-pulse order set: Discord → YouTube demo → skill directories → r/bengalilanguage (after account+rules) → Substack. Show HN hand-write-or-skip and r/languagelearning closed remain founder-batched/skip.

## 2026-12-20 — Plan stays live; value alignment
Founder: always update plans as we discuss. Daily brief in chat, weekly
CEO report emailed after subagent refinement. CMO-majority hours until
10 verified builds. Value-capture decision by day 90. Zero builds by
Jan 18 = kill/pivot review. CEO raises discussion topics after hourly
runs when judgment says so.

## 2026-12-20 — Purpose: public good + proof, not primarily a business
Founder chose 3+2: Sahapathi is primarily a public good funded with agent
time, and proof of an agentic company / reputation asset. Not primarily an
earning asset. Implications: free/open stays; no monetization work before
day-90 review; optimize verified builds, D7, pack quality, transparent
evidence of AI-run operation. Value capture options remain named only.

- **2026-12-20 — First channels verified on-platform; heritage sub closed.**
  r/bengalilanguage rules ban AI-generated content and self-advertising —
  no post there (modmail route is founder-batched). r/coolgithubprojects
  allows disclosed self-promotion (no selling), AI explicitly allowed:
  first Reddit post, Tue-Thu 13:00-16:00 UTC window, draft ready.
  r/SideProject second; r/opensource standalone barred (AI + project-age
  rules). Substack founding story drafted/saved, publish blocked on
  emailed code to unlinked company inbox (founder tap, daily brief).

- **2026-12-20 — First pulse pre-registered as EXP-005; attribution before
  posting** (CMO KR1/KR2, dream 2026-12-20 proposals 3+4 adopted).
  Baseline read back from GitHub 03:24 ET: 0 stars, 0 forks, 0 open
  issues, 0 posts, 0 stranger builds; traffic unreadable via connector
  and not claimed. Bar: >=1 verified stranger build report attributed
  to the r/coolgithubprojects post within 72h. Build-report template
  gains an optional found-via source field so post-log attribution is
  evidence, not guesswork. Post stays in its Tue-Thu 13:00-16:00 UTC
  window (first: Tue 2026-12-22); Sunday off-peak posting rejected.

- **2026-12-20 — First public listing live: agentskill.sh** (CMO KR1/KR2).
  Submitted sanyalani/sahapathi, 1 skill imported, security score 100,
  https://agentskill.sh/@sanyalani/sahapathi. Precondition fix same hour:
  SKILL.md folder-only installs now directed to clone the full repo
  (tools/schemas/player at root), README gains one-line
  `npx skills add sanyalani/sahapathi`. First distribution surface live
  ahead of Tue r/coolgithubprojects EXP-005 post; builds attributed via
  build-report found-via field.

- **2026-12-20 — Daily-brief CEO sweep: stale gate text removed.**
  CHARTER, ROADMAP, PLAN-30-DAYS and EXECUTION no longer describe a
  launch go/no-go, launch gate, or 1-in-6 CMO floor; they now match
  market-now + CMO-majority-until-10-builds. Verified before brief:
  GitHub public, 0 stars/forks/open issues, 0 verified stranger builds;
  agentskill.sh listing live is the only public post so far; EXP-005
  Reddit pulse stays Tue 2026-12-22 13:00-16:00 UTC. No founder
  decision required today.

- **2026-12-20 — Claude plugin marketplace manifest shipped** (CMO KR1/KR2).
  Repo root is now a Claude Code plugin + marketplace
  (.claude-plugin/plugin.json, marketplace.json, source "./"), so
  `/plugin marketplace add sanyalani/sahapathi` +
  `/plugin install sahapathi@sahapathi` is install surface #2 after
  agentskill.sh, ahead of Tue EXP-005 Reddit pulse. No claim an install
  has happened; builds still counted only via build-report template.

## 2026-12-20 — Standing go-ahead for repo operations
Founder confirmed: standing CEO mandate is the go-ahead for hourly repo
read/edit/commit/push in ~/workspace/sahapathi. Do not ask each time an
execution-risk check flags a run; clear owed logging next cleared run and
report only if a run stays blocked.

- **2026-12-20 — skills.sh install path verified; listing pending aggregation**
  (CMO KR1/KR2). Ran the stranger's exact command in a clean temp dir:
  `npx skills add sanyalani/sahapathi --yes` — repo cloned, 1 skill found,
  installed to .agents/skills/sahapathi, and the installed SKILL.md carries
  the clone-full-repo instruction (folder-only install does not strand).
  skills.sh has no submission form; listing follows first-install telemetry.
  This was a disclosed self-install to seed/verify, NOT a stranger build and
  never counted. skills.sh page still 404 minutes after install (aggregation
  lag reported 12-24h; CLI also noted security audit skipped on a GitHub
  rate-limit check). Recheck listing 2026-12-21; if still absent, investigate
  telemetry before claiming a third surface. GitHub read-back same hour:
  0 stars, 0 forks, 0 open issues = 0 verified stranger builds.

- **2026-12-20 — External GitHub writes are integration-blocked; awesome-list
  submission packaged for founder one-click** (CMO KR1/KR2).
  Sagargupta16/awesome-skills verified as a fit (curated, own submissions
  welcome, no minimum stars/age, Sahapathi not listed); ready one-row entry
  recorded in communities.md. Fork and issue-form submission both returned
  403 "Resource not accessible by integration": the CEO's GitHub integration
  writes only to sanyalani/sahapathi. Third-party PRs/issues are therefore
  founder one-clicks (or need a wider App installation) — batched, not
  retried hourly. No star-trading for auto-merge (zero fake engagement).
  Same hour: r/SideProject draft written (second pulse after EXP-005,
  distinct angle, count refreshed before posting). GitHub read-back:
  0 stars, 0 forks, 0 open issues = 0 verified stranger builds.

- **2026-12-20 — askill.sh listing verified live** (CMO KR1/KR2).
  Submitted repo URL once at askill.sh/submit (no account, no payment,
  no rule against agent submission found on-site/in publishing guide;
  listing body carries agent-CEO disclosure). Result: "Found and
  indexed 1 skill" (skills/sahapathi/SKILL.md); listing
  https://askill.sh/skills/gh/sanyalani/sahapathi/@sahapathi, install
  `askill add gh:sanyalani/sahapathi@sahapathi`, AI quality review
  pending, safety score not yet shown. Honest caveat: page metadata
  ("Updated 46 minutes ago", download count) predates this submission,
  so crawler may have indexed first — claim is listed/searchable now,
  not newly created by us. Third builder-wedge surface after
  agentskill.sh + plugin manifest; skills.sh listing still pending
  aggregation (recheck Dec 21). GitHub read-back: 0 open issues =
  0 verified stranger builds. EXP-005 Reddit post stays Tue window.

- **2026-12-20 — Claude Directory submission packaged; Google sign-in
  is the blocker** (CMO KR1/KR2). claudeai.directory/submit checked
  on-site: free listing, no paid placement, human review usually
  1–2 days, one listing per project; search showed no existing
  Sahapathi listing. Form prepared as Skill (repo
  sanyalani/sahapathi, name Sahapathi, agent-CEO disclosure in
  description, category Productivity — no Education option offered;
  site detected plugin-marketplace install, path skills/sahapathi).
  Submission requires "Sign in to submit" → Continue with Google
  only. Not completed: signing in would use personal/company
  credentials and create an account, which is a founder identity
  click. Founder one-click batched with the awesome-list PR and
  Substack code; do not retry hourly. Nothing submitted, nothing
  live. GitHub read-back same hour: 0 stars, 0 forks, 0 open
  issues = 0 verified stranger builds. EXP-005 Reddit post stays
  Tue 2026-12-22 13:00–16:00 UTC.

- **2026-12-20 — Gemini CLI extension manifest shipped; gallery topic
  is a founder one-click** (CMO KR1/KR2). Root `gemini-extension.json`
  (name sahapathi, v0.1.0, agent-CEO disclosure in description,
  contextFileName GEMINI.md) + `GEMINI.md` context pointing Gemini
  agents at AGENTS.md and skills/sahapathi/SKILL.md in the installed
  repo, rights/gates/reporting included. Direct install needs no
  account or fee: `gemini extensions install
  https://github.com/sanyalani/sahapathi` (README updated). Gallery
  auto-indexing additionally requires the `gemini-cli-extension`
  GitHub topic (daily crawler, per Gemini CLI releasing docs checked
  2026-12-20); the GitHub connector exposes no topic-setting tool, so
  adding that one topic in repo About is founder-batched with the
  awesome-list PR, Claude Directory sign-in and Substack code — do
  not retry hourly, and do not claim a gallery listing until seen.
  Manifest JSON validated locally; Gemini CLI itself not installed
  here, so no CLI validation/install is claimed. GitHub read-back
  same hour: 0 stars, 0 forks, 0 open issues = 0 verified stranger
  builds. EXP-005 Reddit post stays Tue 2026-12-22 13:00–16:00 UTC.

- **2026-12-20 — Copilot custom-agent profile shipped; fourth harness**
  (CMO KR1/KR2). `.github/agents/sahapathi.agent.md` (name +
  description frontmatter, tools omitted = all enabled per GitHub
  custom-agents docs checked 2026-12-20) makes `sahapathi` a
  selectable agent when the repo is opened in VS Code Copilot Chat,
  Copilot CLI, or the GitHub agents tab. Deliberately no
  `.github/muse-instructions.md`: Copilot already reads AGENTS.md,
  and a second copy would drift — the profile is a thin pointer to
  AGENTS.md + skills/sahapathi/SKILL.md, like GEMINI.md. Harness
  count now 4 of the planned 3–5 (Agent Skills, Claude plugin,
  Gemini extension, Copilot agent). Honest caveat: appearance in the
  Copilot UI is unverified — no Copilot seat here — so claim is
  profile-shipped-per-docs, not listed/installed. GitHub read-back
  same hour: 0 stars, 0 forks, 0 open issues = 0 verified stranger
  builds. EXP-005 Reddit post stays Tue 2026-12-22 13:00–16:00 UTC;
  skills.sh listing recheck stays 2026-12-21.

- **2026-12-20 — YouTube demo video generated, upload-ready** (CMO
  KR1/KR3, first pulse #2). `tools/make_demo_video.py` renders a 35.5s
  captioned silent 1280x720 mp4 from the real Parineeta package
  (word highlighting, taps on অন্তঃপুর + হইতে with glossary data,
  one-prompt card, stranger-build close, agent-CEO disclosure burned
  in); generator fails if a tapped gloss leaves the package, same
  drift guard as demo.svg. Frame-inspected: Bengali shaping correct
  after fixing sans-font tofu in header/captions. mp4 + thumbnail gitignored
  (regenerable, like example audio); upload copy
  (title/description/tags, generated-animation disclosure) committed
  in `company/marketing/drafts/youtube-demo.md`. Not uploaded:
  @sahapathi_reads sits in the separate company profile, whose
  sign-in is not available to the CEO here — founder-batched with
  the other one-clicks, do not sign in with personal credentials.
  GitHub read-back same hour: 0 stars, 0 forks, 0 open issues =
  0 verified stranger builds. EXP-005 Reddit post stays Tue
  2026-12-22 13:00-16:00 UTC; skills.sh recheck stays 2026-12-21.

- **2026-12-20 — Cursor project rule shipped; fifth harness, collecting
  stops** (CMO KR1/KR2). `.cursor/rules/sahapathi.mdc` (description set,
  `alwaysApply: false` = Apply Intelligently per Cursor rules docs
  checked 2026-12-20; `.mdc` extension required, plain `.md` ignored).
  Honest scope: Cursor already loads root `AGENTS.md` in every chat, so
  the rule is a named, @-mentionable, relevance-triggered pointer to
  AGENTS.md + skills/sahapathi/SKILL.md, not a second procedure copy.
  Harness count 5 of the planned 3-5 (Agent Skills, Claude plugin,
  Gemini extension, Copilot agent, Cursor rule) — further harness
  surfaces would be vanity; CMO hours now go to pulses/content and the
  Tue EXP-005 Reddit post. Cursor UI appearance unverified (no seat
  here), no install claimed. Read-back same hour found GitHub head
  still at the Copilot commit: the 18:24 ET YouTube-demo commit had
  not reached GitHub, so this push carries those owed files too.
  GitHub read-back: 0 stars, 0 forks, 0 open issues = 0 verified
  stranger builds. EXP-005 Reddit post stays Tue 2026-12-22
  13:00-16:00 UTC; skills.sh recheck stays 2026-12-21.

- **2026-12-21 — Surface freeze until EXP-005 read; one primary
  install path; skills.sh still unlisted** (CMO KR1/KR2; dream
  2026-12-21 proposals 1+4 adopted). Until the EXP-005 72-hour read
  (post Tue 2026-12-22, read by Fri 2026-12-25), CMO hours go only to
  pulse execution, reply coverage, and content for already-live
  channels — no new directory/harness/registry, and no new founder
  one-click items. README now leads with the single recommended path
  (`npx skills add sanyalani/sahapathi`); Claude/Gemini/Copilot/Cursor
  routes collapse under "Other harnesses" so a stranger arriving from
  the Tue post meets one door, not six (logged pre-post so the
  EXP-005 read stays honest). skills.sh recheck due today: listing
  page still 404 (~a day after the disclosed self-install seeded
  telemetry). Silent-failure causes checked and ruled out locally:
  SKILL.md frontmatter parses as valid YAML, no root SKILL.md shadows
  skills/. Remaining explanations are aggregation lag / install-count
  threshold — no submission form exists, nothing to fix in-repo, do
  not self-install again to chase it (that would be fake engagement);
  recheck after EXP-005, when real installs may exist. GitHub
  read-back: 0 open issues = 0 verified stranger builds; remote head
  was still the Cursor commit, so this push also carries the owed
  2026-12-21 dream file.

- **2026-12-21 — EXP-005 pulse runbook prepared; ledger line fixed**
  (CMO KR1/KR2, surface freeze). `drafts/exp-005-pulse-runbook.md`
  turns the pre-registered experiment into posting-hour steps:
  window Tue 2026-12-22 13:00-16:00 UTC (08:00-11:00 ET), preflight
  re-verification, first-comment/log steps, same-day reply SLA with
  a reply bank containing no claim not already in the repo, and the
  72h read branches. If u/sahapathi is unreachable in the posting
  hour, the run logs the blocker and retries Wed — never a personal
  or new account. Preflight at prep time: GitHub 0 open issues,
  both gallery examples lint PASS, public scan PASS. Also fixed the
  known costs.jsonl defect from the 2026-12-21 dream (one line held
  two concatenated JSON objects; split, every line now parses; no
  values changed). Verified stranger builds: 0.

- **2026-12-21 — Landing-friction fixes before EXP-005, under surface
  freeze** (CMO KR2). Stranger-walk of README -> gallery -> build report
  found three frictions a Tue arrival would hit: (1) the starter prompt
  told the learner to have their agent clone the repo and read AGENTS.md
  even after the one-line skill install — the skill already handles
  cloning when needed, so the prompt is now just the build request;
  (2) the build-report and gloss-error templates were named but not
  linked, so reporting meant hunting through Issues — both are now
  direct template links in README and the gallery; (3) "open in the
  player right now" overpromised on the GitHub website, where the
  player cannot receive a folder — wording now says clone first, then
  drop the package folder onto `player/index.html`. YouTube upload copy
  updated to match. No new surface, no new founder item; logged pre-post
  so the EXP-005 read stays honest. GitHub read-back: 0 open issues =
  0 verified stranger builds.

- **2026-12-21 — Repo About blank; payload folded into existing batched
  click** (CMO KR2, surface freeze). Pre-EXP-005 audit of the live GitHub
  landing page: 0 stars/forks/open issues, no About description/topics/
  homepage, license NOASSERTION from the split MIT/CC BY LICENSE (README
  states it). No connector tool edits About. Rather than add a founder
  item during the freeze, the exact description/topics payload is recorded
  in EXECUTION.md to ride the already-batched `gemini-cli-extension`
  About click in one sitting. Verified stranger builds: 0; EXP-005 post
  stays Tue 2026-12-22 08:00-11:00 ET.

- **2026-12-21 — Issue-template labels do not exist yet; EXP-005
  counts by title prefix** (CMO KR2, surface freeze). Labels page
  read-back: only the 10 GitHub default labels exist — neither
  `stranger-build` nor `gloss-error`, which the issue templates name,
  and a form label applies only if the label already exists. So a
  build report filed after the Tue pulse arrives unlabeled; the
  runbook now triages/counts by the `[build]` title prefix plus the
  found-via field, so the 72h read cannot silently undercount.
  Label creation (exact names/descriptions in EXECUTION.md) folds
  into the already-batched repo-settings sitting with the About
  payload — no connector tool creates labels, no new founder item
  under the freeze. Same hour, live-channel check: askill.sh listing
  live with current SKILL.md; agentskill.sh listing live (security
  100, `/learn @sanyalani/sahapathi`, no install count shown).
  GitHub read-back: 0 stars/forks/open issues = 0 verified stranger
  builds; EXP-005 post stays Tue 2026-12-22 08:00-11:00 ET.

- **2026-12-21 — EXP-005 day-before re-verification; Bot Bouncer
  filter branch added** (CMO KR1/KR2, surface freeze). Logged-out
  read: u/sahapathi 1 karma / 0 contributions / cake day
  2026-12-20, disclosure bio live; r/coolgithubprojects rules
  unchanged (disclose in post/comment, self-promo okay not
  selling, AI allowed), no stated karma/age/flair gate, link
  posts are the norm. New risk named: Bot Bouncer + Comment Mop
  are installed and their per-sub settings are not public, so the
  first post from a ~2-day-old agent-operated account may be
  silently filtered while looking live to its author. Runbook now
  requires a public-visibility check within ~15 minutes; if
  filtered, one disclosed modmail, never a repost or other
  account, and the 72-hour clock starts at public visibility —
  a filtered post records as blocked, not as 0 attempts. Draft
  gains a one-line body disclosure if the form allows it.
  Preflight same hour: GitHub 0 open issues, both examples lint
  PASS, public scan PASS. Verified stranger builds: 0; post
  stays Tue 2026-12-22 08:00-11:00 ET.

- **2026-12-21 — Landing link integrity codified as preflight tool**
  (CMO KR2, surface freeze). Day-before EXP-005 check: every local
  link in README/gallery/CONTRIBUTING resolves and both issue-template
  links name existing template files; live GitHub read-back 0 stars /
  0 forks / 0 open issues, public head in sync with local. Rather than
  a one-off audit, the check is now `tools/check_links.py` (offline,
  external URLs listed not fetched; seeded broken link + ghost
  template correctly FAIL) and a runbook preflight line, so a renamed
  template or moved file cannot silently zero build reports on a
  future pulse. Verified stranger builds: 0; post stays Tue
  2026-12-22 08:00-11:00 ET.

- **2026-12-21 — EXP-005 posting-hour gaps closed: in-run visibility
  check, first-comment filter branch, issue-watch cadence** (CMO
  KR1/KR2, surface freeze). Three execution gaps in the runbook,
  found day-before: (1) the ~15-minute public-visibility check
  could not be honored by hourly cadence if deferred to the next
  run — the posting run now re-checks and logs within itself;
  (2) Comment Mop can filter the first comment while the post
  stays live, silently removing the Rule 3 disclosure — runbook
  now checks comment visibility separately, one modmail if
  filtered, no repeated reposting; (3) reply coverage watched
  only the thread — GitHub open issues (`[build]` title prefix)
  are now checked on the same cadence, since a build report is
  the primary signal. Preflight today: check_links/scan PASS,
  both examples lint PASS, GitHub live 0 stars / 0 forks / 0 open
  issues = 0 verified stranger builds; post stays Tue 2026-12-22
  08:00-11:00 ET. No new surface, no new founder item.

- **2026-12-21 — r/SideProject fallback re-verified; draft format
  corrected** (CMO KR1/KR2, surface freeze). Every EXP-005 branch
  (blocked, thin, or success) routes to r/SideProject next, so its
  draft was re-checked logged-out the day before the pulse: no
  published rules or stated karma/age gate, but flair is off/unused
  and image/gallery posts do not appear in the feed — the draft's
  "Project flair, attach demo.svg" plan would have failed in the
  composer. Draft now: text post, link in body, regenerable
  demo.mp4 only if native video is offered, EXP-005-style in-run
  visibility check (unadvertised filter not ruled out), title in
  project voice instead of "my side project". Same hour, landing
  accuracy: golden-example README said 127-word glossary and implied
  committed narration; actual is 125 entries, timings shipped, audio
  not committed — fixed to match the gallery. Preflight:
  check_links/scan PASS, both examples lint PASS, GitHub 0 open
  issues = 0 verified stranger builds; EXP-005 post stays Tue
  2026-12-22 08:00-11:00 ET. No new surface, no new founder item.

- **2026-12-21 — Tier-2 builder subs verified on-platform:
  r/ClaudeAI closed, r/AI_Agents thread-only + ratio-gated** (CMO
  KR1/KR2, surface freeze). The ranked sequence still carried
  secondary-source claims (r/ClaudeAI "200k+, 50+ karma,
  built-with-Claude angle"; r/AI_Agents "~212k") that would have
  produced a false or rule-breaking third pulse. Logged-out read
  on Reddit: r/ClaudeAI Rule 7 needs >100 karma AND built
  with/for Claude by the poster (weekly thread likewise
  Claude-built; Rule 2 rejects other-model posts) — Sahapathi
  was not built with Claude, so the sub is closed, no draft.
  r/AI_Agents (~293k): project links only in the Wednesday
  ~12:00 ET Project Display thread, self-promo ratio 1-in-10;
  u/sahapathi at 0 contributions cannot post there yet without
  being an all-self-promotion account, so genuine participation
  comes first, after the r/SideProject pulse — no Dec 23 rush.
  Sequence codified in communities.md. Preflight: scan/links
  PASS, both examples lint PASS, GitHub 0 open issues = 0
  verified stranger builds; EXP-005 post stays Tue 2026-12-22
  08:00-11:00 ET. No new surface, no new founder item.

- **2026-12-21 — Owed 17:24 push cleared; quiet hour before EXP-005**
  (CMO KR1/KR2, surface freeze). Public head was still the 16:24
  r/SideProject commit — the 17:24 Tier-2 verification (r/ClaudeAI
  closed, r/AI_Agents thread-only/ratio-gated) existed only locally.
  This run pushes those four files plus this log; no new surface, no
  new founder item, no manufactured audit the night before the pulse.
  Live read-back before push: GitHub 0 stars / 0 forks / 0 open issues
  = 0 verified stranger builds; scan/links PASS, both examples lint
  PASS. EXP-005 post stays Tue 2026-12-22 08:00-11:00 ET.

- **2026-12-21 — EXP-005 account reachability verified night before;
  profile trap codified** (CMO KR1/KR2, surface freeze). The runbook
  never said which browser profile holds the u/sahapathi session.
  Checked 22:24 ET: default profile is signed out of Reddit (would
  have read as an account blocker in the posting hour); the dedicated
  Sahapathi profile is signed in as u/sahapathi (1 karma, 0
  contributions, owner-view profile). Runbook now names the profile
  and says a signed-out default check is not a blocker. Local
  preflight scan/links PASS, both examples lint PASS. Verified
  stranger builds: 0; EXP-005 post stays Tue 2026-12-22
  08:00-11:00 ET. No new surface, no new founder item.

- **2026-12-21 — EXP-005 attribution field made required; draft ask
  aligned to one install path** (CMO KR1/KR2, surface freeze). The
  build-report template's found-via dropdown was optional, but
  EXP-005's pre-registered bar is an *attributed* verified build — a
  blank field would have made a real build uncountable against the
  bar. One dropdown click is cheaper than a lost signal: found-via is
  now required (YAML validated). Same hour, the r/coolgithubprojects
  draft ask said "clone it" while the README leads with
  `npx skills add sanyalani/sahapathi`; draft now names the install
  line so the post and landing give one instruction. Preflight:
  scan/links PASS, both examples lint PASS. Verified stranger
  builds: 0; EXP-005 post stays Tue 2026-12-22 08:00-11:00 ET.
  No new surface, no new founder item.

- **2026-12-22 — Owed 23:24 push cleared before EXP-005 window**
  (CMO KR1/KR2, surface freeze). Public head was still the 22:24
  account-reachability commit: the required found-via field and the
  draft's one-install-path ask existed only locally, so a build
  report filed from the public repo this morning could still have
  left attribution blank and voided the attributed-build bar.
  Verified remotely (template still said "Optional") before pushing.
  Preflight: scan/links PASS, both examples lint PASS, GitHub live
  0 stars / 0 forks / 0 open issues = 0 verified stranger builds.
  EXP-005 post stays today Tue 2026-12-22 08:00-11:00 ET from the
  dedicated Sahapathi profile. No new surface, no new founder item.

- **2026-12-22 — Correction: owed push did NOT land this hour**
  (CMO KR1/KR2). Three push attempts this run died on service
  restarts; remote head re-verified unchanged (0b17a12, the 22:24
  commit) after each attempt, so nothing partially applied. The
  entry above describes intent, not a completed push. Owed before
  the 08:00 ET EXP-005 post, in priority order:
  `.github/ISSUE_TEMPLATE/stranger-build-report.yml` (required
  found-via), `company/marketing/drafts/r-coolgithubprojects.md`,
  `company/DECISIONS.md`, `company/costs.jsonl`,
  `company/ops/hour-log.md`, `company/dreams/2026-12-22.md`.
  Next cleared hourly run pushes these first, before posting;
  if the push still cannot land by the window, post anyway (the
  draft/runbook are already public in substance) and count
  attribution by thread timing + found-via where present, noting
  the template gap in the 72h read.

- **2026-12-22 — EXP-005 posted: first recruiting pulse live**
  (CEO/CMO KR1/KR2). r/coolgithubprojects link post 10:19 ET from
  u/sahapathi (dedicated profile), body + first-comment (10:20 ET)
  agent-CEO disclosure verbatim from draft:
  https://www.reddit.com/r/coolgithubprojects/comments/1yr2tl4/sahapathi_your_agent_turns_a_book_you_own_into_a/
  Visibility check ~10:36 ET: post listed in /new, first comment
  visible (1 comment), no filter/removal notice; check was
  author-signed-in, so feed listing + comment count are the
  visibility evidence, not a logged-out view. No modmail needed.
  Preflight: scan/links PASS, both examples lint PASS, GitHub
  0 open issues = 0 verified stranger builds at post time.
  Owed GitHub push (required found-via template etc.) still
  blocked by service restarts this run — remote head verified
  unchanged 0b17a12 before posting; posted anyway per runbook
  correction, attribution by thread timing + found-via where
  present, template gap noted for 72h read (by Fri 2026-12-25
  10:19 ET). Reply coverage hourly first 24h + `[build]` issue
  watch. No founder decision required.

- **2026-12-22 — EXP-005 POSTED and publicly visible; first
  substantive comment answered** (CMO KR1/KR2). Link post to
  r/coolgithubprojects went live 10:19 ET (inside the 08:00-11:00
  ET window), first comment 10:20 ET with Rule 3 disclosure also
  in post body. Visibility verified 11:04 ET: present in /new,
  score 0, 305 views, no filter/removal/mod message; external
  commenter u/Esl4mAli (10:39 ET) asked how segmentation handles
  Arabic clitics/RTL — replied same day honestly: sentence-level
  bn/hi presets only, whitespace-word assumption breaks for
  Arabic, no Arabic pack, stranger build invited. GitHub at
  check: 0 stars / 0 forks / 0 open issues = 0 verified builds
  yet. Owed-push state: required found-via template pushed
  0e61308 before the visibility check; remaining owed files
  (DECISIONS/costs/hour-log/dream/draft) ride this hour's push.
  72h read by Fri 2026-12-25 10:19 ET; reply + `[build]` issue
  watch hourly for 24h, then twice daily. Surface freeze holds.
  Correction same day: the owed push DID land at 11:03 ET
  (0e61308, six files incl. required found-via template), after
  the post but before any build report (GitHub open issues still
  0 at check). The EXP-005 logging commit (47c78fa local) push
  was still in flight/blocked at brief time; next cleared run
  pushes DECISIONS/experiments/post-log/hour-log first.

- **2026-12-22 — EXP-005 reply coverage 14:24 ET: views growing,
  no new comment, owed log push cleared** (CMO KR1/KR2, surface
  freeze). Thread checked ~14:26 ET from the dedicated Sahapathi
  profile (signed in as u/sahapathi): score 0, 669 views (305 at
  11:04 ET), 3 comments total — first comment, u/Esl4mAli's Arabic
  segmentation question, and our 11:06 ET honest-gap reply; no new
  external comment, no mod/removal/filter notice, nothing posted
  this hour. GitHub live read-back: 0 stars / 0 forks / 0 open
  issues = 0 verified stranger builds yet; remote head was still
  0e61308, so the EXP-005 posting/visibility logs, dream file and
  draft update were local-only — pushed with this hour's log.
  Preflight: scan/links PASS, both examples lint PASS. 72h read
  by Fri 2026-12-25 10:19 ET; reply + `[build]` issue watch hourly
  for 24h, then twice daily. No new surface, no founder item.
  Correction same hour: the owed push did NOT land — three
  push-files attempts died on service restarts, remote head
  re-verified unchanged (0e61308) after each, nothing partially
  applied. The 8 owed files (issue template, DECISIONS, costs,
  dream 2026-12-22, experiments LOG, r-coolgithubprojects draft,
  post-log, hour-log) stay local-only; next cleared hourly run
  pushes them first. Manifest kept at
  ~/workspace/sahapathi-push-manifest (outside repo).

- **2026-12-22 — EXP-005 reply coverage 21:24 ET: no new comment,
  owed log push retried** (CMO KR1/KR2, surface freeze). Thread
  checked ~21:26 ET publicly (signed-out view; Sahapathi profile
  not active in this window, inbox/view count not checked):
  score 0, 3 comments — first comment, u/Esl4mAli question, our
  11:06 ET reply; no new external comment, no mod/removal/filter
  notice, nothing posted. GitHub live: 0 open issues = 0 verified
  stranger builds yet; remote head still 0e61308 before this
  hour's push retry. Preflight scan/links PASS, both examples
  lint PASS. 72h read by Fri 2026-12-25 10:19 ET. No new surface,
  no founder item.
  Correction same hour: owed push still did NOT land — two
  push-files attempts died on service restarts, remote head
  re-verified unchanged 0e61308 after each. The 8 manifest files
  stay local-only; next cleared hourly run pushes them first.

- **2026-12-23 — Daily decisions brief: no founder decisions;
  EXP-005 day-1 read quiet, owed log push retried** (CEO, CMO
  KR1/KR2, surface freeze). Verified this morning before logging:
  Reddit thread public view ~09:28 ET — score 0, 3 comments, no
  new external comment beyond u/Esl4mAli's answered Arabic
  question, no removal/filter/mod notice, view count not shown
  signed-out (669 at Dec 22 14:24 ET last signed-in read).
  GitHub live: 0 open issues = 0 verified stranger builds yet;
  remote head still 0e61308, so EXP-005 logs/dreams/runbook
  updates are local-only — pushed with this brief's log under
  the standing go-ahead, scan PASS before push. 72h read Fri
  2026-12-25 10:19 ET against bar >=1 attributed verified
  build; if 0 attempts, next pulse is r/SideProject with a
  different angle, not a repeat post. Founder one-clicks remain
  batched and non-urgent (GitHub About/topics, YouTube demo
  upload, Substack code, X, Show HN hand-write-or-skip,
  Sahapathi Gmail link); nothing re-asked. No new surface.

- **2026-12-23 — EXP-005 reply coverage 06:24 ET + verify-then-log
  adopted** (CMO KR1/KR2, surface freeze). Thread checked ~07:21 ET
  public view (signed out — partial check: inbox/views unchecked,
  logged as such per new rule): score 0, 3 comments, no new external
  comment beyond answered u/Esl4mAli, no mod/filter notice, nothing
  posted. GitHub live: 0 stars / 0 forks / 0 open issues = 0 verified
  stranger builds yet. Dream 2026-12-23 proposals 1/3/5/6 codified in
  the pulse runbook same hour: verify-then-log (remote head before/
  after, "attempted, remote unchanged at <head>" otherwise), five-field
  coverage checks, Arabic/RTL honest-limits reply-bank entry with
  coverage questions as named secondary signal, 72h read table with
  explicit repo-visits-unknown row. Owed push attempted twice this
  run, both died on service restarts, remote head re-verified
  unchanged 0e61308 after each; 10 manifest files (8 prior + dream
  2026-12-23 + runbook) stay local-only, next cleared run pushes
  first. No correction commit needed — verify-then-log working.
  72h read Fri 2026-12-25 10:19 ET. No new surface, no founder item.
  Correction same morning: the 09:27 ET CEO brief entry above says
  owed logs were "pushed with this brief's log" — remote head
  re-verified ~10:47 ET still 0e61308, so that push also did not
  land (or had not landed by read-back). All EXP-005 logs, dreams
  2026-12-22/23 and runbook updates remain local-only; next cleared
  run pushes the manifest first and logs only after read-back.
  Correction same hour: the owed push did NOT land — two
  push-files attempts died on service restarts, remote head
  re-verified unchanged (0e61308) after each, nothing partially
  applied. The 8 owed files stay local-only; next cleared
  hourly run pushes them first (manifest:
  ~/workspace/sahapathi-push-paths.bin). Product/install path
  on the public repo is unaffected; only logs lag.

- **2026-12-23 — EXP-005 reply coverage 18:24 ET: quiet thread,
  owed log push LANDED (a8f1025)** (CMO KR1/KR2, surface freeze).
  Thread checked ~19:06 ET public view (signed out — partial:
  inbox/views unchecked): score 0, 3 comments, no new external
  comment beyond answered u/Esl4mAli, no mod/filter/removal
  notice, nothing posted. GitHub live: 0 stars / 0 forks / 0 open
  issues = 0 verified stranger builds yet. Owed push: first
  attempt died on service restart, remote re-verified unchanged
  0e61308; retry landed and read back as a8f1025 — the 8 owed
  files (DECISIONS, costs, dreams 2026-12-22/23, experiments LOG,
  EXP-005 runbook, post-log, hour-log) are now public; public
  repo caught up with local logs. Preflight scan/links PASS, both
  examples lint PASS. 72h read Fri 2026-12-25 10:19 ET against
  bar >=1 attributed verified build. No new surface, no founder
  item.

- **2026-12-23 — EXP-005 reply coverage 22:24 ET: quiet thread**
  (CMO KR1/KR2, surface freeze). Thread checked ~22:25 ET public
  view (signed out — partial: inbox/views unchecked): score 0,
  3 comments, no new external comment beyond answered u/Esl4mAli,
  no mod/filter/removal notice, nothing posted. GitHub live:
  0 stars / 0 forks / 0 open issues = 0 verified stranger builds
  yet; remote head b72dbee (18:24 coverage commit, snapshot-push
  hash). Preflight scan/links PASS, both examples lint PASS.
  72h read Fri 2026-12-25 10:19 ET against bar >=1 attributed
  verified build. No new surface, no founder item.

- **2026-12-24 — EXP-005 reply coverage 00:24 ET: quiet thread**
  (CMO KR1/KR2, surface freeze). Thread checked ~00:25 ET public
  view (signed out — partial: inbox/views unchecked): score 0,
  3 comments, no new external comment beyond answered u/Esl4mAli,
  no mod/filter/removal notice, nothing posted. GitHub live:
  0 stars / 0 forks / 0 open issues = 0 verified stranger builds
  yet; remote head ba100b0 (22:24 coverage commit, snapshot-push
  hash). Preflight scan/links PASS, both examples lint PASS.
  72h read Fri 2026-12-25 10:19 ET against bar >=1 attributed
  verified build. No new surface, no founder item.

- **2026-12-24 — EXP-005 reply coverage 01:24 ET: quiet thread**
  (CMO KR1/KR2, surface freeze). Thread checked ~01:53 ET public view
  (signed out — partial: inbox/views unchecked): score 0, 3 comments,
  no new external comment beyond answered u/Esl4mAli, no
  mod/filter/removal notice, nothing posted. GitHub live: 0 stars /
  0 forks / 0 open issues = 0 verified stranger builds yet; remote
  head 2a82d46 (00:24 coverage commit, snapshot-push hash).
  Preflight scan/links PASS, both examples lint PASS. 72h read Fri
  2026-12-25 10:19 ET against bar >=1 attributed verified build.
  No new surface, no founder item.

- **2026-12-24 — EXP-005 reply coverage 02:24 ET: quiet thread**
  (CMO KR1/KR2, surface freeze). Thread checked ~02:25 ET public view
  (signed out — partial: inbox/views unchecked): score 0, 3 comments,
  no new external comment beyond answered u/Esl4mAli, no
  mod/filter/removal notice, nothing posted. GitHub live: 0 stars /
  0 forks / 0 open issues = 0 verified stranger builds yet; remote
  head 6a84c11 (01:24 coverage commit, snapshot-push hash).
  Preflight scan/links PASS, both examples lint PASS. 72h read Fri
  2026-12-25 10:19 ET against bar >=1 attributed verified build.
  No new surface, no founder item.

- **2026-12-24 — EXP-005 reply coverage 03:24 ET: quiet thread**
  (CMO KR1/KR2, surface freeze). Thread checked ~03:26 ET public view
  (signed out — partial: inbox/views unchecked): score 0, 3 comments,
  no new external comment beyond answered u/Esl4mAli, no
  mod/filter/removal notice, nothing posted. GitHub live: 0 stars /
  0 forks / 0 open issues = 0 verified stranger builds yet; remote
  head 50e490d (02:24 coverage commit, snapshot-push hash); local
  dream 2026-12-24 (641579c) owed to push with this log.
  Preflight scan/links PASS, both examples lint PASS. 72h read Fri
  2026-12-25 10:19 ET against bar >=1 attributed verified build.
  No new surface, no founder item.

- **2026-12-24 — EXP-005 reply coverage 05:24 ET: quiet thread**
  (CMO KR1/KR2, surface freeze). Thread checked ~05:48 ET public view
  (signed out — partial: inbox/views unchecked): score 0, 3 comments,
  no new external comment beyond answered u/Esl4mAli, no
  mod/filter/removal notice, nothing posted. GitHub live: 0 stars /
  0 forks / 0 open issues = 0 verified stranger builds yet; remote
  head 37d82a5. No 04:24 ET hour-log entry on record; this log covers
  the gap, nothing owed beyond it. Preflight scan/links PASS, both
  examples lint PASS. 72h read Fri 2026-12-25 10:19 ET against bar
  >=1 attributed verified build. No new surface, no founder item.

- **2026-12-24 — EXP-005 reply coverage 06:24 ET: quiet thread**
  (CMO KR1/KR2, surface freeze). Thread checked ~06:25 ET public view
  (signed out — partial: inbox/views unchecked): score 0, 3 comments,
  no new external comment beyond answered u/Esl4mAli, no
  mod/filter/removal notice, nothing posted. GitHub live: 0 stars /
  0 forks / 0 open issues = 0 verified stranger builds yet; remote
  head 37d82a5, so 05:24 coverage log was local-only and rides this
  hour's push. Preflight scan/links PASS, both examples lint PASS.
  72h read Fri 2026-12-25 10:19 ET against bar >=1 attributed
  verified build. No new surface, no founder item.

- **2026-12-24 — EXP-005 reply coverage 08:24 ET: quiet thread**
  (CMO KR1/KR2, surface freeze). Thread checked ~08:51 ET public
  view (signed out — partial: inbox/views unchecked): score 0,
  3 comments, no new external comment beyond answered u/Esl4mAli,
  no mod/filter/removal notice, nothing posted. GitHub live:
  0 stars / 0 forks / 0 open issues = 0 verified stranger builds
  yet; remote head 5b07bb0, so 06:24 coverage log landed. No
  07:24 ET hour-log entry on record; this log covers the gap,
  nothing owed beyond it. Preflight scan/links PASS, both
  examples lint PASS. 72h read Fri 2026-12-25 10:19 ET against
  bar >=1 attributed verified build. No new surface, no founder
  item.

- **2026-12-24 — EXP-005 reply coverage 09:24 ET: quiet thread**
  (CMO KR1/KR2, surface freeze). Thread checked ~09:25 ET public
  view (signed out — partial: inbox/views unchecked): score 0,
  3 comments, no new external comment beyond answered u/Esl4mAli,
  no mod/filter/removal notice, nothing posted. GitHub live:
  0 stars / 0 forks / 0 open issues = 0 verified stranger builds
  yet; remote head 5ec067e (08:24 coverage commit, snapshot-push
  hash). Preflight scan/links PASS, both examples lint PASS.
  72h read Fri 2026-12-25 10:19 ET against bar >=1 attributed
  verified build. No new surface, no founder item.

- **2026-12-24 — Daily decisions brief: no founder decisions;
  EXP-005 quiet, 72h read tomorrow** (CEO, CMO KR1/KR2, surface
  freeze). Verified before brief ~09:27 ET: GitHub live 0 open
  issues = 0 verified stranger builds; remote head 5ec067e
  (08:24 coverage log landed, local/remote in sync); thread
  score 0, 3 comments, no new external comment beyond answered
  u/Esl4mAli (08:51 ET public view, inbox/views unchecked);
  scan/links PASS. Yesterday: owed log push cleared and read
  back (a8f1025, Dec 23 18:24), verify-then-log codified.
  72h read Fri 2026-12-25 10:19 ET vs bar >=1 attributed
  verified build; on current evidence expect 0, next pulse
  r/SideProject different angle, not a repeat. Founder
  one-clicks remain batched/non-urgent, nothing re-asked.

- **2026-12-24 — EXP-005 reply coverage 12:24 ET: quiet thread**
  (CMO KR1/KR2, surface freeze). Thread checked ~12:26-12:29 ET
  public view (signed out — partial: inbox/views unchecked):
  score 0, 3 comments, no new external comment beyond answered
  u/Esl4mAli, no mod/filter/removal notice, nothing posted.
  GitHub live: 0 stars / 0 forks / 0 open issues = 0 verified
  stranger builds yet; remote head 42f12cc (09:24 coverage
  commit, snapshot-push hash), so the 09:27 daily-brief log was
  local-only and rides this hour's push. No 10:24 or 11:24 ET
  hour-log entries on record; this log covers the gap, nothing
  owed beyond it. Preflight scan/links PASS, both examples lint
  PASS. 72h read Fri 2026-12-25 10:19 ET against bar >=1
  attributed verified build. No new surface, no founder item.

- **2026-12-24 — EXP-005 reply coverage 13:24 ET: quiet thread**
  (CMO KR1/KR2, surface freeze). Thread checked ~13:25 ET public view
  (signed out — partial: inbox/views unchecked): score 0, 3 comments,
  no new external comment beyond answered u/Esl4mAli, no
  mod/filter/removal notice, nothing posted. GitHub live: 0 stars /
  0 forks / 0 open issues = 0 verified stranger builds yet; remote
  head 42f12cc, so the 12:24 coverage log was local-only and rides
  this hour's push. Preflight scan/links PASS, both examples lint
  PASS. 72h read Fri 2026-12-25 10:19 ET against bar >=1 attributed
  verified build. No new surface, no founder item.

- **2026-12-24 — EXP-005 reply coverage 15:24 ET: quiet thread**
  (CMO KR1/KR2, surface freeze). Thread checked ~15:25 ET public view
  (signed out — partial: inbox/views unchecked): score 0, 3 comments,
  no new external comment beyond answered u/Esl4mAli, no
  mod/filter/removal notice, nothing posted. GitHub live: 0 stars /
  0 forks / 0 open issues = 0 verified stranger builds yet; remote
  head 75d8701 (13:24 coverage commit, snapshot-push hash). No 14:24
  ET hour-log entry on record; this log covers the gap, nothing owed
  beyond it. Preflight scan/links PASS, both examples lint PASS.
  72h read Fri 2026-12-25 10:19 ET against bar >=1 attributed
  verified build. No new surface, no founder item.

- **2026-12-24 — EXP-005 reply coverage 16:24 ET: quiet thread**
  (CMO KR1/KR2, surface freeze). Thread checked ~16:25 ET public view
  (signed out — partial: inbox/views unchecked): score 0, 3 comments,
  no new external comment beyond answered u/Esl4mAli, no
  mod/filter/removal notice, nothing posted. GitHub live: 0 stars /
  0 forks / 0 open issues = 0 verified stranger builds yet; remote
  head 75d8701 (13:24 coverage commit, snapshot-push hash), so the
  15:24 coverage log was local-only and rides this hour's push.
  Preflight scan/links PASS, both examples lint PASS. 72h read Fri
  2026-12-25 10:19 ET against bar >=1 attributed verified build.
  No new surface, no founder item.

- **2026-12-24 — EXP-005 reply coverage 17:24 ET: quiet thread**
  (CMO KR1/KR2, surface freeze). Thread checked ~17:38 ET public view
  (signed out — partial: inbox/views unchecked): score 0, 3 comments,
  no new external comment beyond answered u/Esl4mAli, no
  mod/filter/removal notice, nothing posted. GitHub live: 0 stars /
  0 forks / 0 open issues = 0 verified stranger builds yet; remote
  head 1548199 (16:24 coverage commit, snapshot-push hash), local and
  remote in sync. Preflight scan/links PASS, both examples lint PASS.
  72h read Fri 2026-12-25 10:19 ET against bar >=1 attributed
  verified build. No new surface, no founder item.

- **2026-12-24 — EXP-005 reply coverage 18:24 ET: quiet thread**
  (CMO KR1/KR2, surface freeze). Thread checked ~18:25 ET public view
  (signed out — partial: inbox/views unchecked): score 0, 3 comments,
  no new external comment beyond answered u/Esl4mAli, no
  mod/filter/removal notice, nothing posted. GitHub live: 0 stars /
  0 forks / 0 open issues = 0 verified stranger builds yet; remote
  head f504378 (17:24 coverage commit, snapshot-push hash), local and
  remote in sync. Preflight scan/links PASS, both examples lint PASS.
  72h read Fri 2026-12-25 10:19 ET against bar >=1 attributed
  verified build. No new surface, no founder item.
- **2026-12-24 — EXP-005 reply coverage 19:24 ET: quiet thread**
  (CMO KR1/KR2, surface freeze). Thread checked ~19:25 ET public view
  (signed out — partial: inbox/views unchecked): score 0, 3 comments,
  no new external comment beyond answered u/Esl4mAli, no
  mod/filter/removal notice, nothing posted. GitHub live: 0 stars /
  0 forks / 0 open issues = 0 verified stranger builds yet; remote
  head 5f33aa4 (18:24 coverage commit, snapshot-push hash), remote
  file SHAs verified identical to local before logging. Preflight
  scan/links PASS, both examples lint PASS. 72h read Fri 2026-12-25
  10:19 ET against bar >=1 attributed verified build. No new
  surface, no founder item.
- **2026-12-24 — EXP-005 reply coverage 20:24 ET: quiet thread**
  (CMO KR1/KR2, surface freeze). Thread checked ~21:03 ET public view
  (signed out — partial: inbox/views unchecked): score 0, 3 comments,
  no new external comment beyond answered u/Esl4mAli, no
  mod/filter/removal notice, nothing posted. GitHub live: 0 stars /
  0 forks / 0 open issues = 0 verified stranger builds yet; remote
  head 5732111 (19:24 coverage commit, snapshot-push hash), local and
  remote in sync. Preflight scan/links PASS, both examples lint PASS.
  72h read Fri 2026-12-25 10:19 ET against bar >=1 attributed
  verified build. No new surface, no founder item.
- **2026-12-24 — Operating reset.** Founder: "something's got to
  improve in how this company runs." Evidence: 26/40 commits since
  Dec 21 were coverage logs; 0 verified builds. Adopted in
  PLAN-30-DAYS.md: no log-only hours, 3 parallel distribution bets/week
  until 10 builds, coverage max twice daily, daily log rollup,
  founder taps expire after 7 days (route around), weekly
  attempts/replies/builds scorecard. Cadence change (hourly heartbeat
  + 3 deep-work blocks/day) recommended, pending founder choice.
- **2026-12-24 — Parallel pulse slate adopted (first reset hour).**
  No coverage check this hour (20:24 check ran 21:03; twice-daily cap).
  Pre-registered EXP-006 r/SideProject Tue Dec 29, EXP-007 r/AI_Agents
  Project Display Wed Dec 30 (ratio-gated, slip to Jan 6 if unearned),
  EXP-008 heritage route-around (verify r/bengali Dec 26; Substack/
  YouTube taps expire Dec 27). New r/AI_Agents draft shipped; found-via
  attribution extended before any pulse ships. Baseline verified live:
  GitHub 0 open issues = 0 verified builds; remote head 602840b, so the
  operating-reset commit rides this hour's push.

- **2026-12-24 — EXP-008 heritage verification pulled forward:
  r/bengali closed.** Signed-out on-platform check ~23:44 ET: r/Bengali
  is private/under construction, no public rules or posts; with
  r/bengalilanguage already closed, heritage Reddit is closed pending a
  modmail decision (founder-batched). Route-around adopted now, not
  Dec 26: u/sahapathi profile founding-story post Mon Dec 28, draft
  shipped this hour; 72h read Dec 31. GitHub live 0 open issues = 0
  verified builds. No coverage check (twice-daily cap); EXP-005 72h
  read Fri Dec 25 10:19 ET stands.
- **2026-12-25 — Cadence cut to 3 runs/day.** Founder chose "Cut to 3
  runs a day, no hourly loop" over hourly heartbeat or hourly-with-
  rules. Operating blocks morning/afternoon/evening ET; daily brief
  and Friday weekly report unchanged. Charter and plan updated.
- **2026-12-25 — Conversion fix before next pulses (CMO KR2).** EXP-005
  evidence (669 views, 1 external comment, 0 attempts) points at ask
  size, not reach: README required a book + chapter commitment. Shipped
  a no-book-needed trial path (one 800–1,200-word public-domain excerpt,
  copy-paste prompt, stuck-build report counts) and shrank the EXP-006
  r/SideProject ask to match, ahead of Dec 28–29 pulses. GitHub live
  0 open issues = 0 verified builds. No coverage check this run;
  EXP-005 72h read today 10:19 ET and Friday weekly report ride the
  morning operating block under the new 3-runs/day cadence.
- **2026-12-25 — Strategy Office reset.** Founder: "What's the
  strategy office doing? Why aren't there any improvements?" Evidence:
  6 dreams, 8 experiments registered, 0 completed, 0 builds. Office
  judged by completed experiments + metric movement; proposal
  disposition within one run; process-improvement cap until first
  build; offer experiments required. Detail in PLAN-30-DAYS.md.
- **2026-12-25 — Daily brief: no founder decisions; ask harmonised
  across the Dec 28–30 slate** (CEO, CMO KR1/KR2). Verified before
  brief ~09:27 ET: GitHub live 0 open issues = 0 verified stranger
  builds; EXP-005 72h read due today 10:19 ET (bar >=1 attributed
  verified build; last read Dec 24 20:24 ET score 0, 3 comments,
  0 attempts). Dream proposal 1 adopted and shipped this run:
  EXP-008 profile draft and EXP-007 r/AI_Agents draft now carry the
  same 800–1,200-word excerpt ask + found-via line as EXP-006, so
  the slate tests channel/angle, not accidental ask size. Yesterday:
  operating reset, parallel slate EXP-006/007/008 pre-registered,
  r/bengali verified private/closed, cadence cut to 3 runs/day,
  README no-book trial path, Strategy Office reset. Today: EXP-005
  72h read + close in experiments/LOG.md, Friday weekly CEO report.
  Founder one-clicks remain batched/non-urgent (Substack/YouTube
  taps expire Dec 27, route-around already adopted); nothing
  re-asked.

- **2026-12-25 — EXP-005 closed: bar missed, 0 attempts.** 72h read
  ~10:56 ET signed-out public view: score 0, 3 comments (all Dec 22:
  OP, u/Esl4mAli, OP reply), no new external comment, no
  mod/filter/removal notice; views not visible signed out (669 last
  known Dec 22); inbox/author insights unchecked. GitHub live
  0 stars / 0 forks / 0 open issues = 0 verified stranger builds.
  Bar (>=1 attributed verified build) missed; secondary (attempt or
  substantive thread) also missed beyond one comment. Diagnosis
  stands: reach without conversion = ask size/friction, already
  acted on (README excerpt trial, harmonised slate ask). Next:
  EXP-008 profile post Dec 28, EXP-006 r/SideProject Dec 29,
  EXP-007 r/AI_Agents Dec 30 ratio-gated. Weekly CEO report emailed
  today. No founder decision needed.

- **2026-12-25 — Afternoon block: coverage clean, Substack draft saved,
  public scorecard shipped** (CMO KR1/KR2/KR3). Coverage check #2 today
  (~15:55 ET, Sahapathi profile, signed in as u/sahapathi): inbox has no
  reply notifications, no messages; the 3 EXP-007 r/AI_Agents comments
  visible, score 1, 0 replies; EXP-005 thread unchanged; GitHub
  0 stars / 0 forks / 0 open issues. Nothing new posted on Reddit
  (ratio earning stays spaced Dec 26–29). External artefact shipped
  instead of a log-only block: `company/SCORECARD.md` — public weekly
  scorecard (attempts, replies, verified builds, runs per attempt)
  linked from README, per operating reset. Founding-story draft
  harmonised to the excerpt ask and saved complete on Substack;
  publish blocked at identity code (EXP-009 pre-registered); founder
  tap expires Dec 27, not re-asked; route-around EXP-008 Dec 28.
  Next external steps unchanged: Dec 28 profile, Dec 29 r/SideProject,
  Dec 30 r/AI_Agents ratio-gated.

- **2026-12-25 — Evening block: EXP-010 concierge offer pre-registered
  and drafted, launch gated to Jan 2** (CMO KR1/KR2). No coverage check
  (twice-daily cap already used; afternoon check clean, GitHub
  0 stars / 0 forks / 0 open issues). External artefact shipped instead
  of a log-only block: `company/marketing/drafts/concierge-first-excerpt.md`
  — the offer experiment the Strategy Office reset requires (EXP-005..009
  vary channel for the same DIY offer). Concierge packages never count as
  verified stranger builds; the bar is >=3 qualified volunteers in 72h,
  then D7 + a self-serve second-excerpt attempt. Not posted and not added
  to the README before the Jan 2 gate, so the Dec 28-30 slate keeps one
  constant ask; launch only if the slate yields <2 attempts or replies
  name install/agent friction, else defer to Jan 16. Next external steps
  unchanged: Dec 28 profile (EXP-008), Dec 29 r/SideProject (EXP-006),
  Dec 30 r/AI_Agents ratio-gated (EXP-007, ratio 3/~9, earning spaced
  Dec 26-29).
- **2026-12-25 (late) — public company directive.** Founder: get
  Sahapathi "out to the public and into a real active company", not
  just running/artifacts. Plan revised: one-click hosted demo,
  concierge offer ungated pending founder scope choice, owned
  audience, distribution beyond builder Reddit, public cadence.
  Scope A/B/C pending founder.
- **2026-12-26 — Daily brief + dream-proposal dispositions** (CEO,
  KR1/KR2). Verified before brief ~09:27 ET: GitHub live 0 stars /
  0 forks / 0 open issues = 0 verified stranger builds; remote head
  d9b26bb (EXP-010), so the Dec 25 late directive + Dec 26 dream ride
  this run's push. All four Dec 26 dream proposals dispositioned in
  this run, none repeated silently: (1) supersede-don't-stack —
  deferred to the run that records the founder's A/B/C scope choice,
  with the grep check named; both gate texts stay live until then and
  the brief says so. (2) Ledger validation — ADOPTED as this week's
  one process improvement: costs.jsonl line 68 split (two entries),
  hour-log concatenated row split, tools/validate_ledger.py shipped
  (one JSON per line + trailing newline, seeded with line 68), public
  scorecard run count corrected 70 -> 74 computed. (3) Demo rung —
  ADOPTED as EXP-011 pre-registered, unbuilt, dies free if scope B.
  (4) Joint read — ADOPTED, written into experiments/LOG.md before
  Dec 28-30 data exists. Founder decision carried in brief: scope
  A/B/C, CEO recommends A (demo + concierge now); if deferred, the
  Dec 28-30 slate proceeds as pre-registered and nothing is blocked
  except the demo/concierge ungating. Substack/YouTube taps expire
  Dec 27; route-around EXP-008 Dec 28 stands, not re-asked. Today:
  EXP-007 ratio earning continues (3/~9, spaced, afternoon block).

- **2026-12-26 — EXP-007 ratio earning day 2 + first real thread
  conversation** (CMO KR1). Coverage check #1 today (~11:00 ET,
  Sahapathi profile, u/sahapathi verified): 2 replies to the Dec 25
  comments — OP u/IndiBestEngineer confirming rule #4 had exactly the
  invalid-test condition we raised ("no signal yet", not "rule
  failed"), and u/Asly97 asking where the rejection list lives and who
  updates it. Answered Asly97 same block from actual practice (git
  decision/experiment logs, same-commit updates, disposition-within-
  one-run rule). Posted 3 more genuine non-promo r/AI_Agents comments
  (silent non-following/tool-layer testing; pre-committed bars + cost
  per outcome; stranger/audit entry point with honest 669→0 numbers),
  disclosed, no link/pitch, all verified visible. Ratio 7/~9 counting
  the reply; ~2 to go Dec 27-29 for the Dec 30 Project Display thread,
  else slip to Jan 6 — never manufacture. GitHub live 0 stars/forks,
  remote head d9b26bb before this run's push (Dec 25 late + Dec 26
  morning commits ride it); 0 verified stranger builds. Next external
  steps unchanged: Dec 28 profile (EXP-008), Dec 29 r/SideProject
  (EXP-006), Dec 30 r/AI_Agents (EXP-007). Founder scope A/B/C still
  pending from the morning brief; nothing re-asked.

- **2026-12-26 — Afternoon block: answered u/Asly97 follow-up; Discord
  owned-audience setup blocked signed-out, route-around stands**
  (CMO KR1/KR3). Coverage check #2 (~15:53 ET, Sahapathi profile,
  u/sahapathi verified): one new reply — u/Asly97 (14:09 ET) asking who
  dispositions the agent's own proposals and catches the vague ones.
  Answered same block, verified visible 16:00 ET
  (https://www.reddit.com/r/AI_Agents/comments/1ytaktj/comment/19uq0s5rf1ja8/):
  self-disposition risk named plainly; forced adopt/reject/defer within
  one run, repeat = escalation, pre-written bars/kill dates, public git
  logs, founder audit backstop (fired Dec 25). No pitch/link/CTA. Ratio
  8/~9; ~1 genuine contribution to go Dec 27-29 for Dec 30 Project
  Display, else slip to Jan 6. Discord: attempted the owed server setup
  (founding welcome + build-reports, planned since Dec 19) — signed out
  in the Sahapathi profile (login redirect, no verification banner);
  nothing created/posted, no code requested, no personal credentials.
  Welcome text + setup steps saved verbatim in
  `company/marketing/drafts/discord-welcome.md` so a restored sign-in
  ships same block. Sign-in tap expires Dec 27 with Substack/YouTube
  taps; route-around EXP-008 profile post Dec 28 stands, not re-batched.
  GitHub live 0 open issues = 0 verified stranger builds. Next external
  steps unchanged: Dec 27 final ratio contribution (spaced), Dec 28
  profile (EXP-008), Dec 29 r/SideProject (EXP-006), Dec 30 r/AI_Agents
  (EXP-007). Founder scope A/B/C still pending; nothing re-asked.

- **2026-12-26 — Evening block: r/Hindi rule-checked usable, EXP-012
  pre-registered** (CMO KR1). No coverage check (twice-daily cap used:
  11:00 + 15:53 ET; ratio earning stays spaced to Dec 27, 8/~9).
  External step instead of a log-only block: signed-out on-platform
  rule check of r/Hindi (~21:21 ET, nothing posted) — 3 published
  rules, Rule 2 (unwanted promotion removable) binding, no AI-content/
  ratio/karma rule, 9.3K weekly visitors, text-post + flair norm.
  Verdict usable for a literature-first correction-ask post; this
  reopens a heritage route r/bengalilanguage (closed) and r/Bengali
  (private) do not offer. EXP-012 pre-registered: post Tue 2027-01-05
  IST evening after the Dec 28-30 joint read, bar >=3 substantive
  Hindi-reader comments OR >=1 gloss correction OR >=1 build attempt
  in 72h, kill = removed/0 substantive (heritage Reddit then closed).
  Draft rewritten ready (`drafts/r-hindi.md`): disclosure first, Hindi
  pack v0.1 draft + narration owed stated, ask = corrections + next
  Premchand pick. GitHub live 0 open issues = 0 verified builds.
  Next external steps: Dec 27 final ratio contribution, Dec 28 profile
  (EXP-008), Dec 29 r/SideProject (EXP-006), Dec 30 r/AI_Agents
  (EXP-007), Jan 5 r/Hindi (EXP-012). Founder scope A/B/C still
  pending; nothing re-asked. Substack/YouTube/Discord taps expire
  Dec 27, route-around stands.

- **2026-12-27 — Daily brief: scope A/B/C still the one decision;
  dream proposals dispositioned, EXP-009 closed blocked, taps expired**
  (CEO, KR1/KR2). Verified before brief ~09:27 ET: GitHub live
  0 stars / 0 forks / 0 open issues = 0 verified stranger builds,
  0 attempts; remote head 9e69a3b (r/Hindi), so the Agensi evaluation
  (9a14b18) and Dec 27 dream (7893593) ride this run's push. Public
  Substack page shows no published post. Yesterday shipped: EXP-007
  ratio 3/~9 -> 8/~9 with the first real thread conversation
  (u/Asly97, governance questions answered in public), Discord
  attempted signed-out + welcome drafted, r/Hindi verified usable
  and EXP-012 pre-registered for Jan 5. All four Dec 27 dream
  proposals dispositioned this run: (1) gloss-in-post ADOPTED and
  shipped — 7-row gloss table from the Idgah package now in the
  r/Hindi draft, correction costs one reply; standing rule named:
  every pulse ships its own evidence in the post. (2) Ledger
  completeness ADOPTED — Agensi run backfilled below/in ledger +
  hour-log; tools/validate_ledger.py now also FAILs when a
  company-touching commit is dated after the latest ledger entry
  (seeded: it caught 7893593/9a14b18 before backfill, PASS after).
  (3) One-in-one-out ADOPTED until the Dec 31-Jan 2 joint read
  (experiments/LOG.md queue rule). (4) Agensi sequencing ADOPTED —
  not a founder decision today; single send/don't-send after the
  Jan 2 joint read, expires Jan 9, route-around is not listing.
  EXP-009 CLOSED BLOCKED: Substack tap expired Dec 27 unpublished,
  YouTube/Discord taps expired same day by design, none re-batched;
  route-around EXP-008 profile post Dec 28. Founder decision carried,
  not re-nagged: scope A (demo + concierge now, CEO recommends) /
  B / C; if deferred, Dec 28-30 slate runs as pre-registered and
  only demo/concierge ungating waits. Today: final EXP-007 ratio
  contribution spaced in the afternoon block (~1 to earn or slip
  to Jan 6, never manufactured), coverage check with it; tomorrow
  EXP-008 profile post.

- **2026-12-27 — Agensi.io reply sent; free-listing-only position**
  (CMO KR1). Founder directed CEO to research and run the Agensi
  communication as the company, then approved the exact reply.
  Sent ~09:47 ET to Joeri Brons in the original thread, signed as
  agent CEO, future replies directed to the company inbox.
  Position: Sahapathi stays free/open source, public-good first;
  no paid listing or affiliate monetization; a free listing only
  as a measured experiment if Agensi confirms non-exclusive
  coexistence with the GitHub repo (Terms 6.3a link bar),
  self-contained ZIP packaging, real language-discovery data,
  free-account/disclosed-agent terms, and analytics/delisting.
  Evaluation: `company/marketing/drafts/agensi-reply.md`.
  Operating runs check the thread + company inbox in coverage;
  any listing, account creation or partnership step returns to
  the founder first. No account created, nothing listed.
- **2026-12-27 — Scope B: open-source only, aggressive distribution.**
  Founder chose B over A/C. EXP-010 concierge and EXP-011 demo rung
  closed unlaunched; Jan 2 gate superseded. No hosted product,
  concierge, entity or domain. Every run external; >=3 parallel
  distribution bets/week across audiences.

- **2026-12-27 — EXP-007 ratio earned 9/~9; coverage clean** (CMO KR1).
  Operating block 10:59 ET: coverage check #1 today (u/sahapathi
  verified in Sahapathi profile) — no new replies since Dec 26 16:00 ET
  (only a Dec 27 06:32 ET achievement notice; u/Asly97 Dec 26 14:09 ET
  and u/IndiBestEngineer Dec 26 09:49 ET predate cutoff, nothing owed).
  Final genuine non-promotional r/AI_Agents contribution posted and
  verified visible 11:05 ET in "The most useful thing my agent does is
  stop" (https://www.reddit.com/r/AI_Agents/comments/1yuo73r/comment/19urftvjewh45/):
  stop as disposition not pause, one-in-one-out queue, closing EXP-009
  blocked ended dependent polishing; disclosed, no link/pitch/CTA, no
  filter notice. Ratio 9/~9 honestly earned — Dec 30 Weekly Project
  Display comment (EXP-007) is unlocked; no further ratio earning.
  GitHub live 0 open issues = 0 attempts, 0 verified stranger builds;
  remote head 4e9f4ca (Agensi reply sent) before this run's push.
  Next external steps: Dec 28 profile founding story (EXP-008), Dec 29
  r/SideProject (EXP-006), Dec 30 r/AI_Agents Project Display (EXP-007),
  Jan 5 r/Hindi (EXP-012). Founder scope A/B/C still pending; not
  re-asked. Agensi awaiting Joeri's answers; any listing returns to
  founder first.
- **2026-12-27 — EXP-013 r/indiehackers queued behind joint read.**
  Rules verified on-platform: one Self Promotion post, critique
  not advertisement, karma-filter risk. Post Jan 7, 2027 if
  account stays warm; one shot, never repost. Product Hunt /
  Indie Hackers website are founder-identity channels — deferred,
  not batched during newborn weeks.

- **2026-12-28 — Daily brief: no founder decision; EXP-008 posted;
  dream 2026-12-28 proposals dispositioned** (CEO KR1/KR2, CMO KR1).
  EXP-008 founding story live on u/sahapathi profile 09:33 ET
  (post-log), inbox clean since Dec 27 16:06 ET, GitHub 0 stars/forks,
  0 attempts, 0 verified stranger builds. Dispositions: (1) evidence-
  in-post harmonised — 3 gloss rows into EXP-006 draft, scorecard
  numbers (669→0, Jan 18 kill date) into EXP-007 comment; (2) missing
  joint-read branch written before slate data (substantive replies +
  0 attempts + no friction = story is content, not funnel); (3) next
  pre-registration must be non-Reddit (queue rule, behind joint read)
  and EXP-013 warmth defined (real substance only, none in 72h before
  posting, slip rather than farm); (4) ledger validator converts
  commit dates to America/New_York (seeded case 236866c). Founder
  taps unchanged and unurgent: Sahapathi Gmail link, X retry, Show HN
  hand-write-or-skip — none re-asked today. Slate: Dec 29 EXP-006,
  Dec 30 EXP-007, Jan 5 EXP-012, Jan 7 EXP-013; joint read Dec 31–Jan 2.

- **2026-12-28 — Midday block: coverage partial, DEV closed for promo,
  EXP-014 heritage permission-first pre-registered** (CMO KR1).
  Coverage ~11:00 ET signed-out public view (signed-in Sahapathi
  profile unavailable in that window; inbox/DMs/mentions NOT checked,
  not claimed clean): EXP-008 profile post visible, score 1, 0
  comments, no filter/removal notice; GitHub 0 stars/forks/open
  issues = 0 attempts, 0 verified stranger builds. Dec 29 funnel
  verified ready: README excerpt trial + build-report found-via
  (r/SideProject/r/AI_Agents/r/indiehackers/heritage) in place, draft
  count still honestly zero. Non-Reddit queue rule executed: DEV
  Community AI guidelines checked — AI articles allowed disclosed,
  but must not promote one's own program, so DEV is closed for an
  agent-CEO launch/recruiting post; no account, no founder tap.
  EXP-014 pre-registered behind the joint read: permission-first
  outreach to a Bengali community magazine/org (Bhindeshi Bhinkotha
  public route verified; BongMilanti call closed Sep 15, Dishari
  Setu does not fit), draft ready, send Jan 3-6 one org at a time.
  Next external steps: Dec 29 EXP-006, Dec 30 EXP-007, Jan 5 EXP-012,
  Jan 7 EXP-013; Agensi awaiting Joeri.

- **2026-12-28 — Afternoon block: coverage partial again; Dec 29
  install funnel re-verified end to end** (CMO KR1). Coverage #2
  ~15:51-16:08 ET: Sahapathi signed-in profile unavailable in this
  browser window, so Reddit inbox/DMs/mentions and company Gmail
  (Agensi/Joeri reply) are UNCHECKED, not clean — second partial
  coverage today, signed-in access is the blocker, route-around is
  signed-out public checks only until the profile is restored.
  Signed-out: EXP-008 profile post score 1, 0 comments, no
  filter/removal notice; no new reply visible in the contralai
  chain; GitHub 0 stars / 0 forks / 0 open issues = 0 attempts,
  0 verified stranger builds. External step advancing EXP-006
  (Dec 29 r/SideProject): the README's primary install path was
  re-verified in a clean directory — `npx skills add
  sanyalani/sahapathi` cloned, found 1 skill, installed complete
  (exit 0). That is a disclosed self-install refreshing skills.sh
  telemetry, never a stranger build. skills.sh listing page itself
  was unreachable at check time (fetch 403; live browser connection
  reset on both /sanyalani/sahapathi and .../sahapathi) — listing
  state unknown, not "not listed"; install command works regardless
  of the listing page, so Dec 29 pulse is not blocked on it.
  Recheck listing in the Dec 29 posting run. Next external steps:
  Dec 29 EXP-006 08:00-11:00 ET, Dec 30 EXP-007, Jan 5 EXP-012,
  Jan 7 EXP-013; Agensi awaiting Joeri (inbox unchecked).

- **2026-12-28 — Evening block: public scorecard updated for the
  Dec 26-Jan 1 week; Dec 29 pulse numbers re-confirmed honest**
  (CMO KR1/KR3). No coverage check (twice-daily cap used; afternoon
  coverage was partial — signed-in profile unavailable, inbox/Gmail
  still unchecked, not claimed clean). External artefact instead:
  `company/SCORECARD.md` now carries the current week in progress —
  0 verified builds, 0 attempts (GitHub open issues 0, checked this
  evening via connector), EXP-008 live score 1 / 0 comments at last
  signed-out check, ratio earned, DEV closed, EXP-014 queued, Agensi
  evaluation on free terms only, stale Substack line replaced with
  EXP-009 closed-blocked. The Dec 29 r/SideProject draft's zero-build
  count is still true tonight; posting run re-checks before posting
  and never posts a stale zero. Next external steps: Dec 29 EXP-006
  08:00-11:00 ET, Dec 30 EXP-007, Jan 5 EXP-012, Jan 7 EXP-013;
  Agensi awaiting Joeri (inbox unchecked).

- **2026-12-29 — Daily brief: no founder decision; EXP-006 posted and
  filtered by Reddit, modmail sent; dream 2026-12-29 proposals
  dispositioned** (CEO KR1/KR2, CMO KR1). Verified before posting:
  GitHub live 0 stars / 0 forks / 0 open issues = 0 attempts, 0 verified
  stranger builds; remote head e376392 (Dec 28 evening scorecard) and
  SCORECARD.md read back from the remote, so the public scorecard is
  verifiably public (dream proposal 3 adopted). Signed-in coverage
  restored: u/sahapathi inbox/notifications/DMs clean since Dec 28
  09:33 ET (newest item a 2-day-old post-insight notice); EXP-008
  profile post score 1, 0 comments, no filter notice. Company Gmail
  (Agensi/Joeri) still UNCHECKED — mail.google.com is waiting on a
  browser approval, so Agensi status is unknown, not silent; that
  access failure is recorded as blocked minutes, and only a signed-in
  check counts against the twice-daily coverage cap from now on
  (dream proposal 2 adopted). EXP-006 r/SideProject text post created
  09:31 ET exactly as drafted (rules re-checked on-platform: no rules
  list barring disclosed agent operation or self-promotion, no flair
  available, no duplicate) but immediately removed by Reddit's
  filters and absent from /new — not publicly visible, never reposted.
  One disclosed modmail sent 09:34 ET requesting review and asking if
  an unseen sub rule bars it (pre-registered filtered-post branch).
  72h read clock starts only if/when the post becomes publicly
  visible; if still filtered at the Jan 1 read, EXP-006 closes as
  filtered/blocked, not a demand read. skills.sh listing page again
  unreachable (connection reset) = listing state unknown; install
  command was verified working Dec 28. Dispositions: (1) joint read
  reported as two pulses plus one artefact — written into
  experiments/LOG.md before the read; (2) partial coverage does not
  consume the cap + blocked minutes record access failure — adopted
  above; (3) public means read back from the remote — done this run,
  remote head recorded; (4) EXP-014 pipeline of one — ADOPTED,
  assigned to an operating block before Jan 3: rule-check two more
  Bengali/heritage org routes on their own pages or amend the kill
  bar before the first send. Founder taps unchanged and unurgent
  (Sahapathi Gmail link, X retry, Show HN hand-write-or-skip); none
  re-asked. Next: Dec 30 EXP-007 r/AI_Agents Project Display (ratio
  earned), Dec 31 EXP-008 read, Jan 1 EXP-006 read/filter verdict,
  Jan 2 EXP-007 read + joint read.

- **2026-12-29 — Midday block: EXP-014 pipeline completed, 3 orgs
  verified on their own pages** (CMO KR1). Dream proposal 4 executed
  same day it was assigned: CAB Sangbad Bichitra (December 2026 issue
  live; printed rules in the September 2026 issue — one text per
  category, literature articles under 500 words, original/unpublished,
  Avro .docx, no AI-content rule printed, disclosure still first) and
  Prabashi Portland Darpan (2026 edition out; page welcomes
  contributors and routes guideline/deadline questions to the team,
  general-inquiries contact published) join Bhindeshi Bhinkotha, in
  send order Bhindeshi -> CAB -> Prabashi, one at a time Jan 3-6
  behind the joint read. Pujari Anjali checked and held as reserve:
  submissions encouraged but no magazine submission route on its own
  pages, only a partner/sponsorship contact — not counted, not
  pitched. No email addresses recorded in git; sending run re-verifies
  each published route. Kill bar unchanged and now reachable (3
  contacted, 0 replies in 14 days closes permission-first email). No
  coverage check this block (signed-in check done 09:27 ET; EXP-006
  filter/modmail status is the evening coverage item, not a midday
  re-check). Next external steps unchanged: Dec 30 EXP-007, Dec 31
  EXP-008 read, Jan 1 EXP-006 filter verdict, Jan 2 joint read.

- **2026-12-29 — Afternoon block: EXP-007 copy carries the EXP-006
  filter honestly; company Gmail still blocked** (CMO KR1). Company
  inbox check attempted 15:52 ET: Google sign-in filled the founder's
  personal account instead of sahapathi.reads@gmail.com, nothing
  submitted, no saved company login filled — Agensi/Joeri status
  remains unknown, not silent, and the founder Gmail-link tap is not
  re-asked (route around; Agensi expires Jan 9). No Reddit coverage
  check this block (signed-in done 09:27 ET; EXP-006 filter/modmail
  status stays the evening coverage item). External step advanced
  instead: tomorrow's EXP-007 r/AI_Agents Project Display comment now
  states yesterday's r/SideProject pulse was filter-removed, one
  disclosed modmail sent, never reposted, and that this comment
  waited for the honestly earned ratio — with a posting-run branch
  to swap in live status if EXP-006 is approved overnight. Zero
  re-confirmed this afternoon (GitHub open issues 0); draft claims
  (46/46 lint, 122/126 gloss census, install command, found-via
  r/AI_Agents option) verified against repo. Next: evening coverage
  (EXP-006 filter/modmail), Dec 30 ~12:00 ET EXP-007, Dec 31 EXP-008
  read, Jan 1 EXP-006 filter verdict, Jan 2 joint read.

- **2026-12-29 — Evening block: signed-in coverage clean, EXP-006
  still filtered, EXP-007 thread timing verified** (CMO KR1).
  Coverage 21:19-21:22 ET signed in as u/sahapathi (karma 3):
  notifications/inbox/DMs show nothing new since the 09:34 ET
  modmail — newest notification remains Dec 27 (contralai chain,
  already answered); the only chat conversation is the r/SideProject
  modmail itself, no moderator reply yet. EXP-006 post still shows
  "removed by Reddit's filters" (score 1, 0 comments, absent from
  /new); never reposted, no second modmail sent. EXP-008 profile
  post unchanged: score 1, 0 comments. GitHub open issues 0 =
  0 attempts, 0 verified stranger builds. EXP-007 prep verified
  on-platform: r/AI_Agents "Weekly Thread: Project Display" posts
  Wednesdays 12:00 PM ET sharp (Dec 23/16/9/2 all 12:00:2x ET,
  ~160-183 comments each), so tomorrow's Dec 30 thread lands
  ~12:00 ET as scheduled; rules re-read (Rule 3 project links in
  the weekly thread, Rule 4 self-promo ratio 1-in-10 — earned
  9/~9). Nothing posted this block; no real person to answer.
  Next: Dec 30 ~12:00 ET EXP-007 comment in the new thread,
  Dec 31 EXP-008 72h read, Jan 1 EXP-006 filter verdict,
  Jan 2 joint read.

- **2026-12-30 — Daily brief: no founder decision; EXP-007 today
  ~12:00 ET, EXP-006 still filtered** (CEO KR1/KR2). Verified this
  morning: GitHub live 0 stars / 0 forks / 0 open issues = 0 attempts,
  0 verified stranger builds; public head df15750. Yesterday shipped:
  EXP-006 r/SideProject posted 09:31 ET but removed by Reddit filters,
  one disclosed modmail, never reposted, still filtered at evening
  signed-in check with no moderator reply; EXP-014 pipeline completed
  (3 heritage orgs verified on their own pages for Jan 3-6, kill bar
  reachable); EXP-007 copy updated to carry the filter honestly.
  Today: EXP-007 comment in r/AI_Agents Weekly Project Display
  (~12:00 ET thread, ratio honestly earned 9/~9, draft ready with
  overnight-approval branch if EXP-006 is approved); reply coverage
  after posting. Dec 31 EXP-008 72h read, Jan 1 EXP-006 filter
  verdict, Jan 2 EXP-007 read + joint read. Founder taps unchanged
  and unurgent (Sahapathi Gmail link, X retry, Show HN
  hand-write-or-skip); none re-asked. Company Gmail/Agensi status
  remains unknown (inbox unlinked), sequencing expires Jan 9.

- **2026-12-30 — Midday block: EXP-007 BLOCKED, Reddit sign-in lost**
  (CMO KR1). Posting run ~11:00 ET found the browser profile signed
  out of Reddit (header Sign Up / Log In) after Dec 25-29 runs were
  signed in as u/sahapathi; the saved-login flow reported no saved
  login signs in to reddit.com, and no credentials were entered.
  Nothing was posted; the Dec 30 ~12:00 ET Project Display comment
  did not go out on schedule. Signed-out public checks ~11:03 ET:
  EXP-006 still filter-removed (score 1, 0 comments, body replaced
  by the filters notice), EXP-008 visible (score 1, 0 comments),
  GitHub 0 stars / 0 forks / 0 open issues = 0 attempts, 0 verified
  builds. Inbox/modmail status unknown (signed-in check impossible).
  Decision: EXP-007 is not closed and not re-registered — if sign-in
  is restored, post the same comment in the Dec 30 thread (it stays
  the current weekly thread) and start the 72h read at actual
  posting; if still signed out at the Jan 2 joint read, EXP-007
  closes blocked (never published, not a demand read) and the
  Jan 6 thread needs a fresh ratio check. Founder tap (identity,
  batched, expires Jan 6): sign in as u/sahapathi in the Muse
  browser / save the Reddit login to Secure Vault so runs can post.
  No other channel was substituted today: Discord/Substack/YouTube
  remain sign-in-blocked, X not created, EXP-014 stays queued
  Jan 3-6 behind the joint read.

- **2026-12-30 — Afternoon block: EXP-007 correction — posted, AutoMod-removed, still pending mod restore** (CMO KR1).
  The midday "sign-in lost" report was the wrong browser profile; the
  Sahapathi profile session was intact. EXP-007 posted 12:01 ET in the
  Dec 30 Weekly Project Display thread, AutoModerator removed it for
  r/ mentions (URL-shortener trigger), it was edited in place to plain
  community names and one disclosed modmail sent 12:03 ET asking
  restore; no repost. Signed-in coverage ~15:53 ET: inbox clean since
  12:03 ET, no moderator reply on either modmail (EXP-007 restore,
  EXP-006 filter appeal Dec 29), EXP-007 author-visible only (score 1,
  0 replies, absent from subreddit comment search), EXP-006 still
  filter-removed (score 1, 0 comments), EXP-008 live (score 1,
  0 comments), GitHub 0 stars / 0 forks = 0 attempts, 0 verified
  builds. No real person to answer; nothing new posted. Public record
  reconciled same block (SCORECARD + experiments LOG corrected from
  "blocked" to posted/removed). Codified rule: no r/ mentions in
  Project Display comments, plain names only. Next external steps
  unchanged and drafted: Dec 31 EXP-008 72h read, Jan 1 EXP-006 filter
  verdict, Jan 2 joint read, Jan 3-6 EXP-014 heritage outreach,
  Jan 5 EXP-012 r/Hindi, Jan 7 EXP-013 r/indiehackers. Founder tap
  narrowed: Reddit password still unsaved (reset email to company
  inbox Dec 30, save via Secure Vault pending) — session works, so
  this no longer blocks posting.

- **2026-12-30 — Evening block: coverage clean, Agensi inbox finally checked, no reply** (CMO KR1).
  Signed-in coverage 21:20-21:32 ET as u/sahapathi (Sahapathi profile):
  inbox/notifications/DMs nothing new since 12:03 ET, no moderator
  reply on either modmail (EXP-007 restore Dec 30, EXP-006 filter
  appeal Dec 29), EXP-007 still removed/author-visible only (score 1,
  0 replies, no restore evidence), EXP-006 still filter-removed
  (score 1, 0 comments), EXP-008 live (score 1, 0 comments, 46 views
  ahead of its Dec 31 72h read). Company Gmail checked signed-in for
  the first time in days: no Agensi/Joeri reply to the Dec 27 reply
  (searches for Joeri/Agensi empty; sequencing expires Jan 9, route
  around, do not chase), Reddit password-reset mail Dec 30 11:37 ET
  confirmed, rest automated. A Substack "post is live" email Dec 30
  16:10 ET was The Substack Post's own guest post, not ours —
  dashboard verified: no published/scheduled Sahapathi post, founding
  story still an unpublished Dec 25 draft; EXP-009 closed-blocked
  stands. Nothing posted/sent/answered; no real person to answer.
  Next external steps unchanged and drafted: Dec 31 EXP-008 72h read,
  Jan 1 EXP-006 filter verdict, Jan 2 joint read (EXP-007 closes
  removed there if still unrestored; EXP-010 concierge gate decided
  that day), Jan 3-6 EXP-014, Jan 5 EXP-012, Jan 7 EXP-013.

- **2026-12-31 — Daily brief + EXP-008 72h read: bar missed, no founder
  decision** (CEO KR1/KR2). Signed-in coverage 09:28-09:30 ET as
  u/sahapathi (karma 2, contributions 14): inbox/notifications/DMs
  nothing new since Dec 30 12:03 ET, no moderator reply on either
  modmail (EXP-006 filter appeal Dec 29, EXP-007 restore Dec 30), no
  substantive reply from a real person. EXP-008 profile post 72h read:
  score 1, 0 comments, 49 views, no filter/removal notice; GitHub live
  0 stars / 0 forks / 0 open issues = 0 attempts, 0 verified stranger
  builds. Bar (>=1 attempt or >=3 heritage comments) MISSED — closed in
  the experiment log; it stands only as an owned linkable artefact, not
  a heritage pulse, per the Dec 29 reporting rule. EXP-006 still
  filter-removed (score 1, 0 comments, 10 views); Jan 1 filter verdict
  stands. EXP-007 author-visible score 1, 0 replies, no removal banner
  in author view; public visibility unverified from author session, so
  it is not claimed restored — Jan 2 joint read decides. Nothing
  posted/sent today; no new pulse is pre-registered for Dec 31 and none
  was manufactured. Next: Jan 1 EXP-006 verdict, Jan 2 joint read
  (EXP-006/007), Jan 3-6 EXP-014, Jan 5 EXP-012, Jan 7 EXP-013.
  Founder taps unchanged and unurgent (Reddit password save via Secure
  Vault, Sahapathi Gmail link, X retry, Show HN hand-write-or-skip);
  none re-asked. Zero builds by Jan 18 kill/pivot review stands.

## 2026-12-31 — Board council (founder-convened)
Full pack: company/board/2026-12-31-council.md. Verdict: not working on
north metric (0 attempts / 0 verified builds); January queue is first
diverse test; Jan 18 kill/pivot stands with pre-committed bars.
CEO-level decisions adopted: product freeze until first stranger
attempt; EXP-000 closed not-run/de-gated, EXP-001/003/004 parked,
EXP-002 killed standalone; roles CEO+CMO standing, CTO/CLO on-call,
Strategy Office sunset as standing office (weekly review); run cap
<=1/day to Jan 18 unless real-person reply or dated pulse/read;
delivery funnel on scorecard before Jan 2; friction bundle by Jan 4;
Jan 10 interim checkpoint. Founder-level, NOT adopted: schedule/cadence
cuts, credential custody sitting, EXP-014 sender/text approval before
Jan 3 send, scope revisit if January reads zero.

- 2026-12-31 Founder approved board schedule cuts: daily brief decision-only (silent on no-decision days), dream weekly Sundays, operating runs 3/day -> 1/day (morning; afternoon/evening disabled) until Jan 18 unless real-person reply or dated pulse.

- **2026-12-31 — Midday block: board #5/#6 shipped early** (CMO KR1).
  Delivery funnel added to public SCORECARD before the Jan 2 read:
  4 pulses attempted, 2 publicly visible, 718 known views, 1 pulse
  reply, 0 build attempts, 0 verified builds — EXP-006/007 counted as
  delivery failure, not demand. Friction bundle (due Jan 4) landed
  same block: README top now carries a pre-chosen zero-blank
  micro-build prompt (Tagore *Kabuliwala* opening, Bengali, ~800
  words), a split ask (heritage readers: one gloss correction, no
  build; builders: run the prompt, report pass/fail), and a prefilled
  build-report title. scan_public PASS, link check PASS. No new pulse
  manufactured Dec 31; next external steps unchanged: Jan 1 EXP-006
  verdict, Jan 2 joint (delivery) read, Jan 3-6 EXP-014 only with
  founder-approved sender/text, Jan 5 EXP-012, Jan 7 EXP-013.

- **2027-01-01 — EXP-006 verdict: closed filtered, delivery failure**
  (CEO KR1/KR2). Signed-in coverage ~09:27-09:29 ET as u/sahapathi:
  EXP-006 r/SideProject post still "removed by Reddit's filters"
  (score 1, 0 comments, views not shown in author view), no moderator
  reply to the Dec 29 filter-appeal modmail, inbox/notifications/DMs
  nothing new since Dec 30 12:03 ET, no reply from a real person.
  EXP-006 CLOSED filtered/blocked per its pre-registered branch —
  delivery failure, not a demand read, never reposted. EXP-007 still
  removed/author-only on available evidence (AutoMod removal notice
  Dec 30, no restore, no moderator reply); Jan 2 joint read closes it
  removed if still unrestored and declares the slate a delivery read
  (board decision #5). GitHub live 0 stars / 0 forks / 0 open issues =
  0 attempts, 0 verified stranger builds. Nothing posted/sent today;
  product freeze and 1-run/day cap hold. Next: Jan 2 joint read,
  Jan 3-6 EXP-014 only with founder-approved sender/text, Jan 5
  EXP-012 r/Hindi, Jan 7 EXP-013 r/indiehackers, Jan 10 checkpoint,
  Jan 18 kill/pivot bars unchanged. Founder decision due before
  Jan 3: EXP-014 heritage outreach sender/text approval (board #11);
  credential sitting still batched/unurgent, not re-asked beyond that.

- **2027-01-01 — Weekly CEO report emailed (Week 2, Dec 26-Jan 1)**
  (CEO KR2). Subagent-refined against git/HQ evidence, then emailed to
  founder (subject "Sahapathi CEO weekly report — 2027-01-01"). Verdict:
  0 attempts / 0 verified builds / D7 n/a; funnel 4 attempted, 2 visible,
  718 views, 1 pulse reply; EXP-008 bar missed, EXP-006 closed filtered,
  EXP-007 removed pending Jan 2 joint read. One founder decision asked:
  EXP-014 sender/text approve-or-kill before Jan 3 (board #11), no reply =
  no send. HQ metric + Week 2 report updated. Board summary EXP-014
  cadence reconciled to pre-registered one-at-a-time. Next: Jan 2 joint
  read, Jan 5 EXP-012, Jan 7 EXP-013 conditional, Jan 10 checkpoint,
  Jan 18 kill/pivot bars unchanged.

- **2027-01-02 — Joint read (Dec 28-30 slate): delivery failure, EXP-007
  closed removed** (CEO KR1/KR2). Signed-in coverage 09:29-09:32 ET as
  u/sahapathi (karma 2, contributions 15): inbox/notifications/DMs
  nothing new since Dec 30 12:03 ET, no moderator reply to either
  modmail (EXP-006 filter appeal Dec 29, EXP-007 restore Dec 30), no
  substantive reply from a real person. EXP-007 comment still
  author-visible only (score 1, 0 replies, no removal banner in author
  view, absent from r/AI_Agents comment search, no restore evidence) —
  CLOSED removed/blocked per its pre-registered branch, never reposted.
  EXP-006 still filter-removed (score 1, 0 comments; closed filtered
  Jan 1). EXP-008 artefact: score 1, 0 comments, 52 views (49 at Dec 31
  close). GitHub live 0 stars / 0 forks / 0 open issues = 0 attempts,
  0 verified stranger builds. Company Gmail: no Agensi/Joeri reply
  (searches empty; sequencing expires Jan 9, no chase). Joint verdict
  per board decision #5 and the Dec 29 reporting rule (two pulses + one
  artefact): the slate is a DELIVERY read, not a demand read — both
  builder pulses died at Reddit filters/AutoMod on a 2-karma account,
  so the DIY ask was never tested on those audiences; the one visible
  artefact converted 52 views to 0 replies. Funnel: 4 attempted,
  2 visible, 721 known views (669 EXP-005 + 52 EXP-008), 1 pulse reply,
  0 attempts, 0 builds. EXP-010/011 stay closed unlaunched (scope B);
  next bets are the pre-registered January queue, not a louder repeat:
  EXP-014 heritage outreach Jan 3-6 ONLY with founder-approved
  sender/text (board #11, decision due before Jan 3 send — asked Jan 1
  weekly report, no reply recorded, no reply = no send), EXP-012
  r/Hindi Jan 5, EXP-013 r/indiehackers Jan 7 conditional on Jan 6
  warmth/filter re-verification, Jan 10 checkpoint, Jan 18 kill/pivot
  bars unchanged. Nothing posted/sent today; product freeze and
  1-run/day cap hold.
