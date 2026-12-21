# Gallery — chapter packages you can open right now

Every package here is public-domain text, passes
`tools/lint_package.py`, and opens in the reference player.
To look at one: clone this repo, open `player/index.html` in a browser,
and drop the package folder onto it. (On the GitHub website you can
browse the files, but the player needs the folder on your machine.)
No account, no network, nothing uploaded.

| Package | Language | What it proves | State |
|---|---|---|---|
| [`parineeta-chapter-1/`](parineeta-chapter-1/) | Bengali | The founding build: Sarat Chandra Chattopadhyay, *Parineeta* Ch. 1 (1914) — 1,092 words, 125 glosses with pronunciation + modern form, companion notes | Timings shipped; narration audio not committed (regenerable, declared in `chapter.json`) |
| [`idgah-opening/`](idgah-opening/) | Hindi | Generality: Premchand, *ईदगाह* opening (1933), built by the playbook with no Hindi pack — 591 words, 49 glosses, pack draft produced by the build | Text-only, declared honestly; narration owed, never faked |

## Build your own, then tell us

The gallery grows from stranger builds, not from us. Give your agent the
prompt in the [top-level README](../README.md), build chapter one of a book
you own (or a public-domain text), and report the result — pass or fail —
with the [**Stranger build report**](https://github.com/sanyalani/sahapathi/issues/new?template=stranger-build-report.yml)
issue template. Failures count: every
stumble becomes a playbook fix or a lint gate, credited to the reporter.

Public-domain packages can be proposed for this gallery by pull request.
Copyrighted text never enters the repo — bring-your-own-book is the design,
not a limitation.
