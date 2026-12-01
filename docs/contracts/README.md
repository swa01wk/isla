# Contracts

Versioned before backend, frontend and agent work splits (docs/PROCESS.md, Stage 2 step 2). Contracts are drafts until G2 sign-off, when they become 1.0.0. **0.2.0 (2026-12-02, CR-01)** adds, additively, conversations (group chat and private Companion chat), planning groups and the memory map to every contract that CR-01 touches ([ADR-036](../adr/ADR-036-messaging-on-our-stack.md), [ADR-037](../adr/ADR-037-companion-memory-map.md)); the only removal is the unbuilt `core.preference_profile` table, replaced by personal memory. 0.1.1 (2026-12-01) adds the optional `google_place_id` to places and venues (ADR-026). `openapi.yaml` 0.1.2 and `research-openapi.yaml` 0.1.1 (2026-12-01, Stage 2b) add, additively, the optional `prompt_ref` on workspace creation and on logged interventions (R-78, R-95), and `POST /v1/client-telemetry` for first-party web vitals and client error summaries (ADR-027, ADR-030). Versioning rules are in [ADR-015](../adr/ADR-015-contract-schemas-and-versioning.md); money, time and ID conventions are in [ADR-012](../adr/ADR-012-money-time-and-identifiers.md). Scope: the pilot. No travel contracts (X-01).

**Check everything:** `python3 -I docs/contracts/check_contracts.py` compiles every JSON Schema (2020-12), resolves every `$ref`, validates every example and recorded stream, and validates both OpenAPI files against the official OpenAPI 3.1 schema (vendored in [vendor/oas-3.1/](vendor/oas-3.1/README.md)), including resolvable references and no stray keys. `docs/contracts/db/check_schema.sh` loads the DDL into an empty PostgreSQL database and runs the privacy and separation checks. Both are wired into `make check` in M0.

**Resolution.** Each schema's `$id` mirrors its repo path under `https://schemas.isla.invalid/v0/`, so relative `$ref`s resolve the same way by file and by ID. `.invalid` marks the host as a placeholder.

| Path | Holds |
|---|---|
| [common.schema.json](common.schema.json) | Shared types: IDs, money and ranges, local time, freshness, feasibility, fit labels, problem details, failure classes, data classes |

## OpenAPI

| File | Server | Operations | Notes |
|---|---|---|---|
| [openapi.yaml](openapi.yaml) | `api`: consumer, control plane, ops | 126 | `x-roles` on every operation drives the NFR-29 role-matrix test; 0.2.0 adds 22 conversation, group and memory operations |
| [research-openapi.yaml](research-openapi.yaml) | `research-api` (separate identity, ADR-010) | 40 | Staff only; reviews require a human reviewer (R-108) |

Every state-changing call takes `Idempotency-Key`; workspace changes also take `If-Match: "rev-<n>"` and return `409 stale_revision` with the latest revision when stale (R-53, R-54). `GET /v1/requests/{requestId}` reports a command's outcome after an interruption (R-58). Errors are problem details.

## Event schemas

[events/README.md](events/README.md) lists every event with its producer and consumers.

| File | Holds |
|---|---|
| [events/domain-event.schema.json](events/domain-event.schema.json) | 64 domain event types written to the outbox with each state change (15 from CR-01) |
| [events/execution-event.schema.json](events/execution-event.schema.json) | Agent-run events (`ExecutionEvent`) |
| [events/analytics-event.schema.json](events/analytics-event.schema.json) | 23 pilot analytics events with the PRD envelope (R-114–R-117); 6 content-free chat and memory events from CR-01 (R-148) |
| [events/examples/](events/examples/) | Canonical examples, including a stale rejection and a tool denial |

## Agent task, result and tool schemas

| File | Holds |
|---|---|
| [agent-tools/task-contract.schema.json](agent-tools/task-contract.schema.json) | `TaskContract`, with per-task inputs for the nine pilot task types (CR-01 adds `companion.reply_group`, `companion.reply_private`, `companion.suggest_memory`) |
| [agent-tools/context-envelope.schema.json](agent-tools/context-envelope.schema.json) | `ContextEnvelope`, with read versions for the freshness check; candidates carry fit counts, never private values; `ConversationState` forbids personal memory and own conditions in group scope |
| [agent-tools/agent-result.schema.json](agent-tools/agent-result.schema.json) | `AgentResult` and the eight task outputs (CR-01 adds `chat_reply`, which has no action fields, and `memory_suggestion`); no model-written costs, minutes or counts |
| [agent-tools/tools.schema.json](agent-tools/tools.schema.json) | Tool registry (`x-tools`: tier, allowed tasks, scope, timeout, retry, receipt), gateway decisions, and each tool's input and output |
| [agent-tools/examples/](agent-tools/examples/) | A full café-swap run (contract, envelope, result), an extraction, a note interpretation, a budget-exhausted run, a denied tool call; a group-chat reply (contract, envelope, result) and a memory suggestion (CR-01) |

## AG-UI contract

[agui/README.md](agui/README.md): streams, event mapping, errors, typed generative UI, redaction and testing, with schemas for the emitted events, shared state, `isla.*` custom events and the component registry, and two recorded streams.

## Database schema draft

[db/schema.sql](db/schema.sql): PostgreSQL DDL for every schema in [ARCHITECTURE.md, Data model](../architecture/ARCHITECTURE.md#data-model), with private-condition read and write functions, group roles, grants, row-level security on every member-scoped and personal table, and lookup indexes. Tested on PostgreSQL 16 (RDS will run 17): [db/check_schema.sh](db/check_schema.sh) runs 61 privacy and separation checks (36 added for CR-01: private chat access, the bounded group read, operators and research kept out of chats, memory consent, the sensitive-category refusal, scope and deletion). Alembic migrations in M0 are written from it.

Row-level security uses `app.actor_id` per transaction. `app.scope = 'system'` is allowed only on pre-membership paths: session lookup, invite preview and join, and public projections. SECURITY.md (Stage 2b) lists and audits each use.
