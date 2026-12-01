# ADR-025: Model provider: OpenAI GPT-6 Luna through the OpenAI API

Status: Accepted    Date: 2026-12-01
Owner: Tech lead · **Decided by the product owner on 2026-12-01** ("we will go with GPT-6 Luna for now"; Q-33). Supersedes ADR-018's provider, residency and model routes. ADR-018's capability routing, reserved budgets, fallback rules and per-inference records still apply.

**Context.** A-33: the provider must not train on submitted data and must limit retention. A-37: DPDP obligations, including transfer terms for the model provider. ADR-017 keeps private values out of model calls, except a member's own note when they ask. GPT-6 Luna (`gpt-6-luna`) is OpenAI's most efficient model for focused, high-volume tasks, with `reasoning.effort` from `none` to `max`. It is priced at $0.10 per million input tokens and $0.50 per million output tokens, with a 1,050,000-token context and up to 128,000 output tokens.

OpenAI's data terms:
- API data is not used to train OpenAI models unless the customer opts in.
- Zero Data Retention and Modified Abuse Monitoring need OpenAI's prior approval.
- India is available for data residency at rest, but in-region GPU inference is offered only in the US or Europe. So inference runs outside India.

**Decision.**
- **Provider and model:** the OpenAI API (Responses API), model `gpt-6-luna`, for all task types (six at first; nine since CR-01, 2026-12-02). One model; the capability sets the reasoning effort:

| Capability | Task types | Reasoning effort |
|---|---|---|
| `extraction` | `companion.extract_stops`, `companion.interpret_condition_note`, `companion.suggest_memory` (CR-01) | `low` |
| `conversation` (CR-01, ADR-018 as amended) | `companion.reply_group`, `companion.reply_private` | `low` |
| `judgment_structured` | `companion.propose_change`, `research.link_cases`, `research.code_case` | `medium` |
| `synthesis_long_context` | `research.draft_brief` | `high` |

- **Request settings:**
  - `store: false` on every request, so no response state is kept for later retrieval.
  - Typed output through structured outputs with the task's JSON Schema where the model supports it, otherwise a forced function call. Acceptance stage 1 validates every result either way (ADR-013).
  - Output-token budgets include reasoning tokens (ADR-022).
- **Fallback:** no second provider for now. On named failures (rate limit, unavailable, timeout): bounded retry with backoff within the run budget, then the documented degraded modes. Those are deterministic options for proposals (ADR-020), manual entry for extraction, and a human-written brief (Q-27). GPT-6 Sol, the larger model at $2/$10 per million tokens, becomes a route only through a release backed by evals. The Bedrock route in ADR-018 stays the documented alternative if the data controls below are not approved.
- **Data controls, in two steps (ADR-024):**
  1. **Phase L (local MVP):** a development project with spend limits. Synthetic or team-member data only. Model calls carry no participant data.
  2. **Before any participant data (Phase A gate):** a production project created with **India data residency**; **Zero Data Retention or Modified Abuse Monitoring approved** for it; OpenAI's data processing agreement signed; and the client's legal review of cross-border inference recorded (A-37, Q-37). If retention controls are not approved, A-33's "limited retention" is not met, and the product owner chooses between waiting, Bedrock (ADR-018) or a smaller data scope.
- **Keys:** one OpenAI project per environment, each with its own key and monthly spend limit. Keys live in `.env` locally and in AWS Secrets Manager in Phase A, and never reach the browser.
- **Records:** every call records model, reasoning effort, project, prompt and skill versions, schema result, tokens (input, output, reasoning), cost and latency (R-105) in `agent.model_call`. The `inference_profile` column holds the route string, e.g. `openai:gpt-6-luna:effort=medium`.

**Alternatives.**
- *Claude on Bedrock India (ADR-018):* inference in India with zero retention, but needs AWS before the MVP can call a model. Kept as the fallback plan.
- *GPT-6 Sol:* stronger and 20 times the price. Only if evals show Luna falls short.
- *OpenRouter or another gateway:* adds a processor between us and OpenAI. Rejected.

**Consequences.**
- Easier: the MVP calls a model from a laptop with one key; model cost is negligible (ADR-022).
- Harder: inference leaves India, and limited retention depends on OpenAI's approval. Both gate participant data.
- Must now: the OpenAI adapter behind `ModelPort` (ADR-014), with a recorded-response fake for tests; and applying for retention controls early, because approval takes time (RUNBOOK).

**Verification.** A contract test asserts every request sets `store: false` and the effort for its capability. Evals per task type on Luna before each prompt release. The cut-over checklist confirms the production project's residency region and retention control.

**Rollback.** Switching provider is a new `ModelPort` adapter plus a new ADR; contracts and the harness do not change.
