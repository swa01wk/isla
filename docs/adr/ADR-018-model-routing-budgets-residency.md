# ADR-018: Claude on Amazon Bedrock through the India geographic inference profile; capability routing, reserved budgets and in-region fallback

Status: Superseded in part by [ADR-025](ADR-025-model-provider-gpt-6-luna.md) on 2026-12-01 (provider, residency and model routes). Capability routing, reserved budgets, fallback rules and per-inference records still apply; the Bedrock route below stays the documented alternative. Amended 2026-12-02 by CR-01 (conversation capability, per-reply budgets).    Date: 2026-11-30
Owner: Tech lead · **Approved by the product owner on 2026-11-30** (Stage 2a thread; Q-33, model provider) · Agent decision 7: model routing, budgets, fallback and data residency

**Context.** A-33: the provider must offer no training on submitted data and limited retention. NFR-12: no secondary model training on participant data. NFR-28 and A-37: DPDP Act obligations, including approved transfer terms for the model provider. NFR-17: every run is bounded. R-120 and R-121: meter usage; per-study spend cap and review-capacity limit set before automated runs (values: Q-34). NFR-14: a provider outage degrades to creator content and manual choices. PROCESS.md: tasks declare capabilities, a router picks the model under privacy, region, budget and quality rules; fallback only on named failures, revalidated, within cost limits, recording the model used. Amazon Bedrock offers Anthropic Claude models through an India geographic cross-Region inference profile that routes only between ap-south-1 (Mumbai) and ap-south-2 (Hyderabad), stores no customer data in the destination Region, and uses a zero data retention model.

**Decision.**
- **Provider:** Amazon Bedrock in the production AWS account (ADR-002), calling Anthropic Claude models **only through the India geographic inference profile**. Global or other-geography profiles are blocked by an IAM policy on the task roles.
- **No training, no retention:** Bedrock does not use inputs or outputs to train models; model invocation logging to S3 or CloudWatch is **off**; our own redacted traces are the only record (OBSERVABILITY.md, Stage 2b).
- **Capability routing:** tasks declare a capability, not a model. Pinned on 2026-12-01 to the India profile IDs that AWS publishes: the India endpoint serves Claude Opus 5, Claude Sonnet 5 and Claude Haiku 4.5 through geographic cross-Region inference.

| Capability | Used by | Primary (India profile ID) | Fallback on named failures |
|---|---|---|---|
| `judgment_structured` | `companion.propose_change`, `research.link_cases`, `research.code_case` | Claude Sonnet 5 · `in.anthropic.claude-sonnet-5` | None: degrade to deterministic options (ADR-020) or wait for a reviewer-triggered retry |
| `extraction` | `companion.extract_stops`, `companion.interpret_condition_note` | Claude Haiku 4.5 · `in.anthropic.claude-haiku-4-5-20251001-v1:0` | Claude Sonnet 5, then manual entry |
| `synthesis_long_context` | `research.draft_brief` | Claude Sonnet 5 · `in.anthropic.claude-sonnet-5` | None: human-written brief (Q-27). Claude Opus 5 (`in.anthropic.claude-opus-5`) only as a released route if evals show the need |

  - **Typed output without native structured outputs:** AWS documents that structured outputs are not supported for Haiku 4.5 through the India profile. So every task gets typed output the same way, on every model: a forced tool call whose input schema is the task's output schema (agent-result.schema.json). Stage 1 of acceptance validates it, with one retry carrying the validation errors (ADR-013). Native structured outputs may be used where supported, as an optimisation only.
  - **Releases:** a model route is versioned configuration released with its evals, never changed in place. Before M0 exits, confirm the IDs in the account with `ListInferenceProfiles`, since AWS's announcement shows the Haiku ID with a typo. TECH_STACK.md (Stage 2b) links here.
- **Fallback rules:** only on named failures (throttling, model unavailable, timeout), only to the model in the table **on the same India profile**, with the output revalidated by the same three stages and within the run's remaining budget. The model actually used is recorded. If nothing on the India profile is available, the run fails with `provider_unavailable` and the product degrades: deterministic top candidates with templated explanations for proposals ([ADR-020](ADR-020-substitutes-found-in-code.md)), manual entry for extraction, human-written briefs for research (Q-27).
- **Budgets:** reserved at admission (before dispatch) per run, covering model calls, tool calls, input and output tokens, wall time, retries and cost; settled against observed usage; enforced per workspace owner allocation and per study cap (R-120, R-121). Two runs competing for the last allowance: the second is refused at admission. Initial engineering limits per task type are in [AGENT_ARCHITECTURE.md](../architecture/AGENT_ARCHITECTURE.md#budgets-and-limits); cost caps per run, per workspace allocation and per study, plus review capacity, are set in [ADR-022](ADR-022-initial-budget-caps.md) (Q-34). Admission still refuses any run whose cap is unset in `ops.budget_policy`.
- **Every inference records** model ID, inference profile, generation settings, prompt and skill versions, schema validation result, tokens, cost and latency (R-105).

**Alternatives.**
- *Gemini on Vertex AI, Mumbai:* in-region processing, but requires GCP. Rejected with ADR-002.
- *OpenAI models on Bedrock's India profile:* same residency; not chosen by the product owner.
- *Anthropic API directly:* simpler SDK, but no India processing guarantee for this pilot. Rejected.

**Consequences.** Residency and retention are configuration we must keep enforced (IAM policy, logging off); model choices are swappable behind `ModelPort`.

**Verification.** An integration test that asserts every Bedrock call uses an `in.anthropic.*` profile; a contract test that a forced-tool output failing the schema is retried once and then rejected; an infrastructure check that model invocation logging is disabled; C11 (budget exhausted mid-loop → safe stop); a test of two parallel runs competing for the last allowance.

**Rollback.** Changing provider is a new ADR with product-owner approval; the harness and contracts do not change.

**Amendment, 2026-12-02 (CR-01, applied with [ADR-036](ADR-036-messaging-on-our-stack.md) and [ADR-037](ADR-037-companion-memory-map.md)).**
- **A new capability, `conversation`,** for `companion.reply_group` and `companion.reply_private`; `companion.suggest_memory` uses `extraction`. The model and reasoning effort for each are in ADR-025's table, which owns them.
- **Per-reply budgets** are reserved at admission like any run (steps, calls, tokens, time, cost; AGENT_ARCHITECTURE.md, *Budgets and limits*). Admission also checks the reply counts: 30 Companion replies per plan per day and 15 per person per day (Q-43), counted in `ops.usage_record` by plan and by requesting person. A refused admission posts the Companion's "reached today's limit" message instead of starting a run (R-149).
- **Fallback for replies:** none beyond bounded retry. On `provider_unavailable` the reply is "Isla can't reply right now" and chat continues (NFR-32); there is no deterministic reply.
