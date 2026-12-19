# EXP-000 official scoring

Bar (pre-registered, unchanged): >=4/5 lint+sync pass, gloss precision
>=95% aggregate (20 sampled glosses/package), zero rights violations.

| # | Build | Runner | Result | Lint | Sync | Gloss sample | Stumbles |
|---|---|---|---|---|---|---|---|
| 1 | Hindi, Premchand *Godan* ch.1, beginner | Codex (fresh context, isolated repo copy) | NOT RUN — runner unauthenticated | — | — | — | see attempt log |
| 2 | Spanish, *Don Quixote* ch.1, intermediate | — | pending | — | — | — | — |
| 3 | Bengali, *Anandamath* ch.1, heritage | — | pending | — | — | — | — |
| 4 | French, *Les Misérables* opening, beginner | — | pending | — | — | — | — |
| 5 | Japanese, *Botchan* ch.1, beginner | — | pending | — | — | — | — |

## Attempt log — build 1, 2026-12-19 (CTO hour, KR1)

Three invocations, zero packages produced, none counts toward the five:

1. 15:24 ET — `codex exec` waited on stdin (`Reading additional input from
   stdin...`) for the full 25-minute timeout. Harness error: stdin was not
   closed. Isolated repo copy unchanged.
2. Retry with stdin closed — session died during transport reconnect
   (`Reconnecting... 5/5`, HTTPS fallback timeout), no files changed.
3. Retry, 20-minute timeout — same reconnect/fallback failure, no files.
4. Smoke test (`Reply with exactly: OK`, 3-minute cap) isolated the cause:
   `401 Unauthorized: Missing bearer ... authentication` on
   `wss://api.openai.com/v1/responses`, plus a missing
   `codex-code-mode-host` executable warning. Codex is installed and the
   founder approved its use, but it carries no authenticated session in
   this environment, so no build ever started.

This is a runner-access failure, not evidence about the repo or playbook.
Build 1 remains unrun; the >=4/5 gate is untouched.

## Codified (runbook amendment, same hour)

- Preflight before any official build: 3-minute smoke prompt in the
  isolated copy; proceed only on a real reply.
- Always close stdin (`< /dev/null`); cap a build invocation and treat
  transport reconnect loops as abort, not progress.
- Auth/account setup for the runner is founder-only (identity); batched
  for the daily brief. Until then, hourly hours do other KR work — no
  same-family substitute builds count toward the gate (pilot precedent).
