# ADR-022: Initial cost caps, allocations and review capacity for agent runs (Q-34)

Status: Accepted (revised 2026-12-01 for GPT-6 Luna, ADR-025); amended 2026-12-02 by CR-01 (Companion reply caps)    Date: 2026-12-01
Owner: Tech lead · Set by the tech lead on the product owner's instruction of 2026-12-01 to close the G2 2a gaps (Q-34 owners: product lead and engineering lead, the same person in this project)

**Context.** Usage is metered per run, workspace owner, task type, provider and study (R-120). Optional model work stops at the study spend cap or review-capacity limit while counts continue (R-121), and usage is shown before expensive work (R-122). A-34: values are configurable and nothing automated runs until they are set. Admission reserves each run's budget and refuses runs while a cap is unset (ADR-018). Pilot scale: eight groups of four to six adults, crossover assignment (*Discovery and field pilot*).

Pricing basis is GPT-6 Luna (ADR-025): $0.10 per million input tokens and $0.50 per million output tokens. Reasoning tokens bill as output, so output budgets below include reasoning at each capability's effort level.

*Revision note, 2026-12-01:* first set at Claude Sonnet 5 prices (₹15–₹70 per run, ₹15,000 per study). Recomputed the same day when the product owner chose GPT-6 Luna.

**Decision.** Planning exchange rate ₹90 per US dollar (conservative; reviewed monthly in RUNBOOK.md). Values live in `ops.budget_policy`; M0 seeds them in the local stack, and the AWS cut-over seeds them in AWS. Changing them is an audited configuration change, not a code change.

Per-run caps: the cost of the run's full token budget at GPT-6 Luna prices, rounded up with headroom:

| Task type | Full token budget (output includes reasoning) | Cost at that budget | **Cap per run** |
|---|---|---|---|
| `companion.propose_change` | 30k in, 12k out | ₹0.81 | **₹2** |
| `companion.interpret_condition_note` | 4k in, 2k out | ₹0.13 | **₹0.50** |
| `companion.extract_stops` | 20k in, 6k out | ₹0.45 | **₹1** |
| `research.link_cases` | 60k in, 20k out | ₹1.44 | **₹2** |
| `research.code_case` | 40k in, 12k out | ₹0.90 | **₹2** |
| `research.draft_brief` | 150k in, 40k out | ₹3.15 | **₹5** |

Allocations:

| Allocation | Limit | Reasoning |
|---|---|---|
| Per workspace owner, per study | **₹50**, and at most 20 proposal runs, 5 extractions and 30 note interpretations | The run counts bound behaviour; the money cap only stops a runaway |
| Per study, all model spend | **₹2,000** (about $22) | Up to 24 workspaces at their allocation (₹1,200) plus weekly research runs, with headroom |
| Per OpenAI project | Monthly spend limit set in the OpenAI dashboard at the study cap | A second stop outside our code |
| Alert | At 80% of any allocation | The operator sees it before the cap stops runs |
| Review capacity, per study | **40 candidate items per week** awaiting human review | About two reviewer-hours at three minutes per item; new research runs wait when the queue is full (R-121) |

At a cap, optional model work stops; deterministic options, manual entry, counts and human briefs continue (R-121, ADR-020). The usage endpoint shows what remains before a run starts (R-122).

**Alternatives.** Token-only limits without money caps: they don't express R-121's spend cap. No per-workspace allocation: one busy group could consume the study's budget.

**Consequences.** With Luna, cost is not the constraint; run counts and review capacity are. KPI-10 tracks real cost per corroborated outing, and the values are revisited at the first retro or on any model change.

**Verification.** Two runs competing for the last allowance: the second is refused at admission. A run that reaches its cap stops with `budget_exhausted` and an unblock hint (C11). The usage preview matches metered usage.

**Rollback.** Configuration change in `ops.budget_policy`, recorded in the audit log.

**Amendment, 2026-12-02 (CR-01, applied with [ADR-036](ADR-036-messaging-on-our-stack.md) and [ADR-037](ADR-037-companion-memory-map.md)).**
Per-run caps for the new task types, computed the same way (full token budget at GPT-6 Luna prices, rounded up with headroom):

| Task type | Full token budget (output includes reasoning) | Cost at that budget | **Cap per run** |
|---|---|---|---|
| `companion.reply_group` | 12k in, 3k out | ₹0.24 | **₹0.50** |
| `companion.reply_private` | 10k in, 3k out | ₹0.23 | **₹0.50** |
| `companion.suggest_memory` | 4k in, 1k out | ₹0.08 | **₹0.25** |

Reply counts (Q-43), checked at admission in addition to money: **30 Companion replies per plan per day** and **15 per person per day**, counting both chats; a solo plan's person is bound by the 15. All replies are charged to the plan owner's allocation (R-120) and stay **within the ₹50 per owner per study**; the study cap (₹2,000) is unchanged.

Arithmetic: a plan at its daily maximum of 30 replies at the full cap costs ₹15 a day, so the ₹50 allocation could stop Companion replies after about three such days; at the expected use of a few replies a day it does not bind. At either cap the Companion says so and human chat continues (R-149). The first retro reviews reply counts against these limits.
