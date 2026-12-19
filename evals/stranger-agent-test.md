# The stranger-agent test (launch gate)

**Question:** can an agent we don't control, given only this repo and one prompt, build a chapter package a learner would actually read?

## Protocol

1. Five fresh agent contexts (different tools/models where possible), five different book/language pairs, public-domain texts only. Suggested spread: Hindi/Premchand, Spanish/Quixote excerpt, Bengali (different author), French, Japanese.
2. Each receives exactly: the repo + "Build me a read-along of [book] ch.1 in [language]. I read English; my level is [x]." No help, no hints, no follow-up answers except what a real learner would say.
3. Score each package: lint pass/fail, sync spot-check (3 sentences), gloss audit (20 sampled glosses, human-judged correct-in-context), pronunciation conformance, time and turns to completion, every place the agent stumbled or asked a question the playbook should have answered.
4. **Pass bar:** ≥4/5 packages pass lint + sync; gloss precision ≥95% aggregate; zero rights violations. Every stumble becomes a playbook/schema/tool fix before launch.
5. Publish the results in the repo, failures included. The test report is marketing: it proves the concept the way a demo cannot.

## Why

In agent-skill distribution, the first failed clone is the review that sticks. We launch after a stranger's agent succeeds without us in the room — not before.
