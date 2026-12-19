# Intelligence & compute cost ledger

The company tracks what its thinking costs. Every officer run, experiment,
and chapter build logs a line in `company/costs.jsonl`:

{"date","office","task","model","tokens_in","tokens_out","est_cost_usd","outcome","evidence"}

Rules:
- Measured where the runtime exposes usage; otherwise estimated and labeled
  `"estimated": true`. Never present an estimate as a bill.
- Cost is reported per outcome, not per token: cost per chapter package,
  per stranger build, per experiment codified, per weekly report.
- Founder sets any budget envelope; default is zero external spend. Token
  cost inside the founder's existing Muse usage is reported for visibility,
  not charged anywhere.
- Strategy Office audits cost-effectiveness monthly: which offices/experiments
  produce codified improvements per dollar of intelligence, and cuts the rest.
- A run that produces no artifact and no decision is waste; the ledger makes
  it visible.
