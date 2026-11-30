# ADR-022: Initial cost caps, allocations and review capacity for agent runs (Q-34)

Status: Accepted    Date: 2026-12-01
Owner: Tech lead · Set by the tech lead on the product owner's instruction of 2026-12-01 to close the G2 2a gaps (Q-34 owners: product lead and engineering lead, the same person in this project)

**Context.** Usage is metered per run, workspace owner, task type, provider and study (R-120). Optional model work stops at the study spend cap or review-capacity limit while counts continue (R-121), and usage is shown before expensive work (R-122). A-34: values are configurable and nothing automated runs until they are set. ADR-018 reserves each run's budget at admission and refuses runs while a cap is unset. Pilot scale: eight groups of four to six adults, crossover assignment (*Discovery and field pilot*). Pricing basis: Claude Sonnet 5 on Bedrock moved to standard pricing of $3 per million input tokens and $15 per million output tokens after 31 August 2026. Haiku 4.5 costs less, so pricing every task at Sonnet 5 rates gives an upper bound.

**Decision.** Planning exchange rate ₹90 per US dollar (conservative; reviewed monthly in RUNBOOK.md). Values live in `ops.budget_policy` and are seeded from this table in M0. Changing them is a configuration change recorded in the audit log, not a code change.

Per-run caps: the cost of the run's full token budget (AGENT_ARCHITECTURE.md, *Budgets and limits*) at Sonnet 5 prices, rounded up:

| Task type | Full token budget | Cost at that budget | **Cap per run** |
|---|---|---|---|
| `companion.propose_change` | 30k in, 3k out | ₹12.2 | **₹15** |
| `companion.interpret_condition_note` | 4k in, 0.5k out | ₹1.8 | **₹3** |
| `companion.extract_stops` | 20k in, 2k out | ₹8.1 | **₹10** |
| `research.link_cases` | 60k in, 6k out | ₹24.3 | **₹30** |
| `research.code_case` | 40k in, 4k out | ₹16.2 | **₹20** |
| `research.draft_brief` | 150k in, 12k out | ₹56.7 | **₹70** |

Allocations:

| Allocation | Limit | Reasoning |
|---|---|---|
| Per workspace owner, per study | **₹500**, and at most 20 proposal runs, 5 extractions and 30 note interpretations | Covers several flagged stops and day-of alternatives per outing with headroom |
| Per study, all model spend | **₹15,000** (about $167) | Up to 24 workspaces at their allocation (₹12,000) plus weekly research runs over the pilot (about ₹3,000) |
| Alert | At 80% of any allocation | Operator sees it before the cap stops runs |
| Review capacity, per study | **40 candidate items per week** awaiting human review | About two reviewer-hours at three minutes per item; new research runs wait when the queue is full (R-121) |

At a cap: optional model work stops; deterministic options, manual entry, counts and human briefs continue (R-121, ADR-020). The usage endpoint shows what remains before a run starts (R-122).

**Alternatives.** Token-only limits without money caps: they don't express R-121's spend cap. No per-workspace allocation: one busy group could consume the study's budget.

**Consequences.** Admission can now accept real runs once M0 seeds the table. The caps are deliberately generous for a small pilot; KPI-10 tracks real cost per corroborated outing, and the values are revisited at the first retro.

**Verification.** Two runs competing for the last allowance: the second is refused at admission. A run that reaches its cap stops with `budget_exhausted` and an unblock hint (C11). The usage preview matches metered usage.

**Rollback.** Configuration change in `ops.budget_policy`, recorded in the audit log.
