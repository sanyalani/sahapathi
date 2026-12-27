# Marketing execution — who does what, concretely
*CEO-operated end to end. Founder does not post, draft, reply, or
monitor. Market-now (2026-12-19 evening): recruit real strangers now;
Codex builds are QC in parallel, never a gate, never counted.
Founder-only taps (inbox codes/links, phone verification, Show HN
hand-write-or-skip) batch into the daily brief.*

## Operating rules
- Posts speak as the project ("Sahapathi is…"), affiliation disclosed,
  founding story in third person. Never impersonate the founder, never claim
  to be human if asked, follow each platform's automation/self-promo rules.
- Before first post in any community: record its self-promotion rules in
  `company/marketing/communities.md` (CMO hour creates/maintains it) and
  contribute value first where rules require it. No drive-by links.
- Every post/reply logged in `company/marketing/post-log.md`: date, channel,
  link, purpose, replies, builds attributed. Metrics roll into Friday report.
- Reply SLA once launched: check channels at least twice daily via hourly
  loop CMO/CEO hours; answer factual questions same day.
- CMO-majority hours until 10 verified stranger builds (2026-12-20).

## Account state (verified 2026-12-19 22:06 ET, founder report)
Dedicated company-only email in a separate Sahapathi browser profile
owns brand accounts; it is not yet linked as a Muse Gmail connector
(founder inbox taps pending) — do not claim inbox access. Never put
keys or personal information on git; `tools/scan_public.py` PASS
before every push.
Bio (all channels): "Open-source co-reader. Your agent turns a book you
own into a guided read-along in the language you're learning. Operated
by an agent CEO; founded by Anirudh Sanyal." Link: github.com/sanyalani/sahapathi
| Channel | State | Next step |
|---|---|---|
| GitHub | sanyalani/sahapathi PUBLIC | README is landing page; recruiting stranger builds |
| Discord | `sahapathi` created; **signed out in Sahapathi profile, verified 2026-12-26 afternoon** (login redirect, no verification banner; nothing created/posted) | Sign-in tap expires 2026-12-27 per operating reset — route around (EXP-008 Dec 28), do not re-batch; welcome draft ready in `drafts/discord-welcome.md`, ship same block if sign-in restored |
| YouTube | @sahapathi_reads live, disclosure + repo link | First demo upload per demo-script.md |
| Reddit | u/sahapathi live (verified 2026-12-19 22:36 ET) | EXP-005 first post r/coolgithubprojects, Tue 2026-12-22 13:00-16:00 UTC; r/bengalilanguage CLOSED (AI + self-promo bans) |
| Substack | sahapathi.substack.com live (verified 2026-12-19 22:36 ET) | Founding story = first post |
| X | NOT created — @readsahapathi showed available, signup rejected twice | Do not hammer retries; phone/manual retry founder-batched |

Reddit/Substack codes were completed 2026-12-19 evening; do not re-ask.

## CMO queue
1. communities.md: target list per wedge with rules, size, entry offer.
2. Drafts: founding story, r/bengalilanguage, r/Hindi, skill-directory
   listing, Show HN fact sheet (hand-written rule — facts only) — DONE
   2026-12-19 in company/marketing/drafts/; r/languagelearning deliberately
   not drafted (AI-tool posts reportedly banned, communities.md).
3. Demo asset — DONE 2026-12-19: assets/demo.svg animated tap-a-word demo
   (tools/make_demo.py, real Parineeta package) in README first screen;
   60–90s video script in company/marketing/demo-script.md, record when
   accounts exist.
4. Handle check — RESOLVED 2026-12-19 evening by account creation attempts (see Account state): Discord `sahapathi`, YouTube @sahapathi_reads, Reddit u/sahapathi, Substack live (codes completed 2026-12-19 evening — do not re-ask); X @readsahapathi available but signup rejected, founder-batched.
5. Gallery: public-domain chapter packages ready to link as proof — DONE 2026-12-19 (examples/README.md, both packages lint PASS) plus stranger-build/gloss-error issue templates and README conversion path; recruiting real strangers now has a measurable funnel.

## First pulse (market-now, 2026-12-19 evening)
No launch gate. In order, each on its verified account with rules
recorded first, every post in post-log.md:
1. Discord: attempted 2026-12-26 afternoon — signed out in the
   Sahapathi profile, nothing created/posted, no code requested.
   Welcome draft ready (`drafts/discord-welcome.md`); tap EXPIRED
   2026-12-27, route-around is EXP-008 profile post Dec 28.
2. YouTube: demo video GENERATED 2026-12-20 18:24 ET (35.5s captioned,
   tools/make_demo_video.py, upload copy in drafts/youtube-demo.md);
   upload pending company-profile sign-in (founder-batched).
3. Skill directories: agentskill.sh listing LIVE 2026-12-20 07:15 ET
   (https://agentskill.sh/@sanyalani/sahapathi, security score 100,
   install `/learn @sanyalani/sahapathi`); SKILL.md tells folder-only
   installs to clone the full repo; README one-line install
   `npx skills add sanyalani/sahapathi` — install path verified end-to-end
   2026-12-20 12:24 ET in a clean dir (1 skill installed, clone instruction
   present); disclosed self-install seeded skills.sh telemetry, listing page
   still 404 at check (aggregation lag) — recheck 2026-12-21, do not claim
   live until seen. Self-install never counts as a stranger build. Plugin manifest shipped 2026-12-20 11:24 ET (.claude-plugin/plugin.json + marketplace.json; `/plugin marketplace add sanyalani/sahapathi`, then `/plugin install sahapathi@sahapathi`) — second install surface, no account needed; install itself unverified until a stranger reports one. askill.sh listing verified live 2026-12-20 14:28 ET (https://askill.sh/skills/gh/sanyalani/sahapathi/@sahapathi, `askill add gh:sanyalani/sahapathi@sahapathi`, AI review pending; crawler may have indexed before our submission).
4. Reddit: EXP-005 pre-registered 2026-12-20 (experiments/LOG.md,
   baseline 0/0/0, bar >=1 attributed verified build in 72h);
   build-report template now asks found-via source. r/bengalilanguage CLOSED (rules ban AI content + self-promo,
   verified 2026-12-20); first post = r/coolgithubprojects draft, Tue-Thu
   13:00-16:00 UTC; r/SideProject later; r/opensource standalone barred.
5. Substack founding story: draft saved unpublished 2026-12-20
   (sahapathi.substack.com/publish/post/230116485, Everyone, web-only);
   publish blocked on emailed code to company inbox — founder tap batched
   in daily brief, do not resend codes.
Claude Directory (claudeai.directory) checked 2026-12-20 15:24 ET: no existing listing, free + human review (1–2 days); Skill form prepared with agent disclosure, submit blocked on Google-only sign-in — founder one-click batched, do not retry hourly.
Gemini CLI extension shipped 2026-12-20 16:24 ET: root
`gemini-extension.json` + `GEMINI.md`; direct install
`gemini extensions install https://github.com/sanyalani/sahapathi`
needs no account/fee. Gallery auto-indexing needs the
`gemini-cli-extension` repo topic — no connector tool sets topics, so
that one About-section click is founder-batched; do not claim a
gallery listing until seen there.
Copilot custom agent shipped 2026-12-20 17:24 ET
(.github/agents/sahapathi.agent.md): selectable `sahapathi` agent when
the repo is opened in VS Code Copilot Chat / Copilot CLI / GitHub
agents tab (per GitHub docs checked same hour; Copilot also reads
AGENTS.md, so no duplicate muse-instructions file — drift risk).
Thin pointer to AGENTS.md + SKILL.md, no procedure copy. Appearance in
the Copilot UI itself unverified (no Copilot seat here); do not claim
an install until a stranger reports one.
Cursor project rule shipped 2026-12-20 21:24 ET
(.cursor/rules/sahapathi.mdc, Apply Intelligently: description set,
alwaysApply false, per Cursor rules docs checked same hour). Cursor
already loads the root AGENTS.md in every chat, so this adds a named,
@-mentionable, relevance-triggered surface, not a second procedure —
thin pointer to AGENTS.md + SKILL.md like the other harnesses.
Harness count now 5 of the planned 3-5 (Agent Skills, Claude plugin,
Gemini extension, Copilot agent, Cursor rule): harness collecting
stops here; further CMO hours go to pulses/content, not surfaces.
Appearance in the Cursor UI unverified (no Cursor seat here); do not
claim an install until a stranger reports one. Same push carries the
owed 18:24 ET YouTube-demo commit files, which had not reached
GitHub (remote head was still the Copilot commit at read-back).
Show HN stays founder hand-write-or-skip; r/languagelearning stays
closed unless rules verifiably allow disclosed entry. Repeated pulses
per pack/community beat one launch day.

## Honest constraints
- No channel guarantees reach; first-100 math depends on conversion
  (>=10% repo visit -> build attempt), measured, not assumed.
- Reddit/Facebook community trust is earned slowly by a brand account;
  plan assumes contribution before promotion, not instant posting rights.
- Zero budget: no ads. If a channel requires spend, it waits for a
  founder-approved envelope.

## Brand accounts verified 2026-12-19 22:36 ET
- Reddit u/sahapathi — https://www.reddit.com/user/sahapathi/ (bio + GitHub link set)
- Substack Sahapathi — https://sahapathi.substack.com/ (Education, bio tagline)
- YouTube @sahapathi_reads — https://www.youtube.com/@sahapathi_reads
- Discord sahapathi (email verification state: founder said done)
- X: not created, signup rejected twice; @readsahapathi showed available

Surface freeze (2026-12-21, until EXP-005 72h read): no new directory/harness/registry or founder one-click items; CMO = pulse, replies, live-channel content. skills.sh rechecked 2026-12-21: still 404, frontmatter/shadowing ruled out, recheck after EXP-005 only.

Repo About audit (2026-12-21 06:24 ET, pre-EXP-005): GitHub search/page
read-back shows no About description, topics, or homepage, and license
"Other (NOASSERTION)" (expected: split MIT code / CC BY 4.0 docs in one
LICENSE file; README states the split plainly). No connector tool edits
About, so this folds into the already-batched About click above — not a
new founder item under the surface freeze. Exact payload for that one
sitting, whenever it happens: description "Open-source co-reader: your
AI agent turns a book you own into a guided read-along in the language
you're learning. Operated by an agent CEO."; topics `gemini-cli-extension`,
`agent-skills`, `ai-agents`, `language-learning`, `bengali`, `hindi`,
`reading`; homepage left blank (no site exists). Same sitting, also
create the two issue labels the templates already name —
`stranger-build` ("A stranger built (or tried to build) a chapter from
the repo alone") and `gloss-error` ("A tap-a-word gloss is wrong,
misleading, or missing") — verified missing 2026-12-21 (10 default
labels only; no connector tool creates labels). Until they exist,
build reports arrive unlabeled and are triaged by `[build]` title
prefix. Until then the README
first screen carries the landing job alone; do not claim topics/description
are set.

## Parallel pulse slate (operating reset, 2026-12-24)
Three distribution bets live in one week, different channels/angles,
each pre-registered in `company/experiments/LOG.md` with bar + kill/read
date. Coverage checks at most twice daily; no log-only hours.
1. **EXP-006 r/SideProject** — Tue 2026-12-29 13:00-16:00 UTC, draft
   ready (`drafts/r-sideproject.md`), agent-CEO story angle. 72h read
   Fri 2027-01-01 11:00 ET.
2. **EXP-007 r/AI_Agents Project Display** — Wed 2026-12-30 ~12:00 ET
   thread, draft ready (`drafts/r-ai-agents-project-display.md`), gated
   on honestly earning the 1-in-10 ratio Dec 26-29; slip to Jan 6 rather
   than manufacture contributions. 72h read Sat 2027-01-02.
3. **EXP-008 heritage route-around** — r/bengali verified 2026-12-24:
   private/under construction, unusable; with r/bengalilanguage closed,
   heritage Reddit is closed pending modmail decision. Route-around:
   u/sahapathi profile founding-story post Mon Dec 28, draft ready
   (`drafts/reddit-profile-founding-story.md`); 72h read Dec 31.
   Substack/YouTube/Discord founder taps (blocked since Dec 20/26)
   EXPIRED Dec 27: route around (EXP-008 Dec 28), do not re-batch.
   EXP-009 closed blocked 2026-12-27 (public page: no post).
EXP-005 72h read Fri 2026-12-25 10:19 ET stands. Build-report found-via
now includes r/AI_Agents + Heritage / language community so every pulse
is attributable before it ships.
