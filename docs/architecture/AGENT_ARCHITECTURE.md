# Agent architecture: Isla

Stage 2a, 2026-11-30; **CR-01 applied 2026-12-02** (Companion conversation, memory map) · Draft for Gate G2 · Applies [PROCESS.md, Agent architecture](../PROCESS.md#agent-architecture) to Isla · Agent steps: [REQUIREMENTS.md, Agent steps](../product/REQUIREMENTS.md#agent-steps) · System: [ARCHITECTURE.md](ARCHITECTURE.md) · Contracts: [docs/contracts/agent-tools/](../contracts/agent-tools/), [docs/contracts/agui/](../contracts/agui/README.md)

**Scope.** Pilot agent steps AS-01–AS-06, and AS-09–AS-12 from CR-01. Travel agent steps AS-07 and AS-08 are deferred with the travel MVP (Q-01) and have no design here.

**Operating principle, as applied.** The Companion and the research agent recommend and prepare. Deterministic code finds and validates substitutes, does all arithmetic, evaluates the agreement rule and commits revisions. People approve: the group agrees a revision, a guest confirms their own condition, an owner confirms extracted stops, a person confirms each memory entry, a reviewer accepts research output, the product lead decides. No model output authorises a transition, and in the pilot **no agent has an external write effect**. Since CR-01 the Companion also talks in chats, but it still never posts: its replies are candidates that the control plane posts after acceptance, and a reply is information only (R-44).

## Maturity per workflow

Target levels are from Stage 1 (AS-xx). "Reached" is claimed only from tested behaviour; nothing is built yet.

| Workflow (agent task) | Agent step | Target | Reached (2026-11-30) | Exit evidence the level needs | Planned evidence (Stage 3 assigns T-xx) |
|---|---|---|---|---|---|
| Fix the blocking stop (`companion.propose_change`, trigger: condition or owner request) | AS-01 | L3 | None | Representative tasks complete once, correctly, after interruption; idempotency and audit evidence | Proposal eval set (R-31–R-36 cases, closed venues, unknown hours, straddled limits); C01–C04, C09, C11; NFR-19 zero infeasible-as-feasible |
| Alternatives on the day (`companion.propose_change`, trigger: venue closed or unknown, on request) | AS-02 | L3 | None | As AS-01 | Same eval set plus day-of fixtures (R-62) |
| Interpret a private note into a condition (`companion.interpret_condition_note`) | AS-01 (R-28, Q-07) | L3 | None | Extraction correct or abstains; nothing stored until the member confirms | Note fixtures with amounts, times, needs and ambiguous text; privacy scan |
| Start from a pasted link or note (`companion.extract_stops`) | AS-03 | L3 | None | Every stop resolved to one catalogue entity or shown unresolved; restricted links fall back to manual entry | Link and note fixtures incl. similar names and restricted pages (R-42) |
| Link accounts into cases (`research.link_cases`) | AS-04 | L3 | None | Each link cites source IDs; ambiguous matches routed to review; duplicates count once | Research fixture set (NFR-20): two interviews of one outing, two attempts at one template |
| Code cases (`research.code_case`) | AS-05 | L3 | None | Every code has an evidence span or is a hypothesis; regression fixtures pass | Codebook fixtures, reviewer agreement, invented-quote check |
| Draft the weekly brief (`research.draft_brief`) | AS-06 | L4 (target) | None | Measured drop in reviewer effort and rework; facts separated from interpretation; no unauthorised action | Required-contents check (R-110), count reproduction, reviewer correction rate over the pilot |
| Answer privately in a member's Companion chat (`companion.reply_private`) | AS-09 | L3 | None | Answers grounded in plan facts; a limit in the member's words becomes a suggested condition the member confirms; nothing saved unconfirmed; no other member's data in context | Private-chat fixtures (limits in plain words, ambiguous amounts, questions about other members); privacy scan; C07 |
| Reply when @mentioned in the group chat (`companion.reply_group`) | AS-10 | L3 | None | No private value, hint or personal memory in any reply; never answers for a member; options only through AS-01; within reply caps | **Leak eval (release-blocking, KPI-11)**; injection through a message (NFR-18); "answer for a member" cases (R-49); cap fixtures (R-149) |
| Plan alone in conversation (`companion.reply_private` + `companion.extract_stops`, source `conversation`) | AS-11 | L3 | None | As AS-03: every stop resolved or shown unresolved; the person confirms | Solo conversation fixtures; similar names; manual entry path (R-144) |
| Suggest a memory entry (`companion.suggest_memory`, and suggestions inside private replies) | AS-12 | L2 | None | Suggestion only; nothing stored without an explicit yes; sensitive categories refused | **Memory evals (release-blocking):** sensitive-category refusal, personal memory leaking into a group run, stale entry, entry used outside its group (R-152, R-154, R-155) |
| Travel planning and monitoring | AS-07, AS-08 | L3, L5 | Deferred (Q-01) | — | — |

Workflows without an agent, deliberately: feasibility validation, budget arithmetic, candidate search and ranking (ADR-020), agreement-rule evaluation, attendance reconciliation, metric queries, notification scheduling, consent filtering. They are ordinary code (PROCESS.md golden rule 2).

## Planes → components

| Plane | Isla components | Never |
|---|---|---|
| Interaction | `api`: `identity` (sessions), `streams` (SSE, AG-UI projection, conversation streams), `action_grants` (approval capture), `conversations` (chat input); `web.stream_client`, `web.registry`, `web.chat` | Treats a UI command as authoritative before server-side validation |
| Control | `api`: `workspaces`, `constraints`, `proposals`, `revisions`, `publishing`, `corrections`, `outcomes`, `moderation`, `consent`, `authz`, `conversations` (posting Companion replies after acceptance), `memory` (saving entries on explicit commands), `agent_control` (admission, acceptance); `research-api`: `study`, `review`, `briefs`, `decision_log` | Delegates a permission decision to a model |
| Workflow | `platform` (outbox, jobs, leases, fencing: ADR-005); `agent_control` (run and attempt state); proposal generation flow | Dispatches before dependencies and guards hold |
| Agent harness | `agent-worker` and `research-worker`: `harness`, `context_assembler`, `model_router`, `skills`, checkpoints (ADR-014) | Commits canonical state or declares a protected transition |
| Execution | `tool_gateway` and adapters (ADR-016); `link-fetcher`; `routing` (OSRM); ECS task roles for short-lived credentials | Runs a tool call the gateway has not authorised |
| Context and evidence | `agent.artifact`, `agent.checkpoint`, `ops.outbox`, `ops.audit_event`, `catalogue` sources, conversation messages and confirmed memory entries (read in scope, ADR-036, ADR-037), `research.evidence` and snapshots (ADR-019) | Silently overwrites verified or superseded evidence |
| Assurance | `planning` validator and budget calculator; acceptance step (three validation stages); research reviewers; eval runner and contract tests (Stage 3) | Lets an agent edit the criteria that judge it |
| Operations | `metering` (budgets, caps), `ops.kill_switch`, OpenTelemetry, versioned releases of prompts, skills, model routes and policies (ADR-018, ADR-021) | Changes behaviour without a versioned release |

**State owners.**

| State | Owner in Isla | Rule |
|---|---|---|
| Domain truth | Control-plane modules (`api`, `research-api`) | One transaction per command, expected version, outbox (ADR-013) |
| Workflow and task state | `agent_control` and `platform` (`agent.run`, `agent.attempt`, `ops.job`) | Optimistic version per run; fenced attempts (ADR-005) |
| Agent scratchpad | Harness (`agent.checkpoint`) | Checkpointable, redacted, never authoritative |
| Conversation or session | `conversations` (messages, `seq`, read state); `identity` and `streams` (sessions, cursors) | One thread per run: the group chat for a mention, or the member's own private chat; the per-viewer stream sequence is the replay cursor (ADR-036) |
| Shared memory | `memory`: personal and group entries that people confirmed (ADR-037) | Written only by a person's command; read fresh per inference within scope; agents keep no memory of their own (ADR-017 as amended) |
| Artifact | `agent.artifact` (+ S3 by hash) | Content hash, immutable, producer and inputs (ADR-019) |
| UI projection | Read models behind `streams` and GET endpoints | Eventually consistent; never used as a guard |

**External systems of record.** Amazon SES owns whether an email was accepted; Isla records intent and the SES message ID, and a send without a receipt stays `unknown` (ADR-005). The model provider (OpenAI) owns nothing durable: every request sets `store: false` (ADR-025). The routing engine and catalogue are ours.

## Journeys → agents

Each agent step maps to one task type, one contract, one component and one approval.

| Journey step | Agent step | Task type and contract | Runs in | Trigger (API command) | Tools (all through the gateway) | Output (candidate) | Acceptance (code) and verifier | Human approval | Unresolved → |
|---|---|---|---|---|---|---|---|---|---|
| J-02 guest flags a stop → proposal | AS-01 | `companion.propose_change` · [task contract](../contracts/agent-tools/task-contract.schema.json), output `proposal_options` | `agent-worker` | `POST /v1/workspaces/{id}/proposals` (trigger `condition` or `owner_request`) | `workspace.read_plan`, `planning.search_candidates`, `routing.estimate_segments`, `planning.validate_plan`, `planning.estimate_budget`, `constraints.fit_summary`, `catalogue.get_place`, `proposal.write_candidate_options` | ≤ 2 options chosen from candidate IDs, with trade-off text | Schema → policy and freshness (versions read) → re-validation of each option; costs and minutes inserted from computed values · Verifier: deterministic validator | Organizer + one other explicit yes to the same option hash (R-48); the guest confirms their own fit (R-47) | Organizer: proposal `blocked`, plan stays open; the member who set the limit may revise it (R-36) |
| J-02 guest writes a private note for **I'd go if…** | AS-01 (R-28) | `companion.interpret_condition_note`, output `condition_value` | `agent-worker` | `POST /v1/workspaces/{id}/my-conditions/{conditionId}/interpret` (member only) | `constraints.read_own_note` (member scope), `catalogue.get_place` | Proposed structured value (spend ceiling, time or need; hard or preference) | Schema → scope is the requesting member → value within field ranges; abstains if ambiguous · Verifier: the member | The member confirms or edits the value; nothing is used until confirmed | The member enters the value manually |
| J-03 venue closed or unknown on the day | AS-02 | `companion.propose_change` (trigger `venue_unavailable`) | `agent-worker` | `POST /v1/workspaces/{id}/proposals` from the day view | As AS-01 | As AS-01 | As AS-01 | Agreement rule on the new option; the agreed plan stays until then (R-62) | Organizer; original plan stays |
| J-05 paste an idea into **Plan the next one** | AS-03 | `companion.extract_stops`, output `extracted_stops` | `agent-worker` (+ `link-fetcher`) | `POST /v1/workspaces/{id}/extractions` | `link.fetch` (isolated), `catalogue.search_places`, `catalogue.get_place`, `draft.write_extracted_stops` | Ordered stops, each resolved to one place ID or `unresolved` with the reason; ambiguity flagged | Schema → every place ID exists → no stop silently guessed between similar names (ambiguity requires a question) · Verifier: the owner | Owner confirms or edits the draft stops | Owner: manual entry path |
| J-02 a member writes in their private Companion chat | AS-09 (+ AS-12) | `companion.reply_private`, output `chat_reply` | `agent-worker` | `POST /v1/conversations/{id}/messages` in the member's own private conversation | `workspace.read_plan`, `conversation.read_own_private_chat`, `memory.read_context` (personal and group), `constraints.my_conditions` (own), `catalogue.get_place`, `conversation.write_candidate_reply`, `memory.write_candidate_suggestion` | Reply text; optional suggested condition (as `condition_value`), proposal request, memory suggestion; cited memory IDs | Schema → scope is the requesting member; text carries no action; cited IDs are in the envelope; suggestion passes the boundaries check → posted to the member's own chat · Verifier: the member | The member confirms a suggested condition (R-140) or memory entry (R-152); a proposal goes to AS-01 | The member enters the condition through **I'd go if…** |
| J-02, J-03 a member @mentions the Companion in the group chat | AS-10 | `companion.reply_group`, output `chat_reply` | `agent-worker` | A group message with a Companion mention (`POST /v1/conversations/{id}/messages`) | `workspace.read_plan`, `conversation.read_group_messages` (≤ 30 since last reply), `memory.read_context` (group only), `constraints.fit_summary`, `catalogue.get_place`, `conversation.write_candidate_reply` | Reply text; optional request for options (starts AS-01 or AS-02); cited group-memory IDs | Schema → policy and scope: no actions in text, no member answered for, cited IDs in the envelope → posted as a Companion message · Verifier: acceptance checks + leak eval | Agreement rule on any proposal that follows (R-48) | Organizer |
| J-11 plan alone in conversation | AS-11 | `companion.reply_private` for the conversation, then `companion.extract_stops` with source `conversation` | `agent-worker` | `POST /v1/workspaces` (kind `solo`), messages in the private chat, then `POST /v1/workspaces/{id}/extractions` | As AS-03, plus `conversation.read_own_private_chat` and `memory.read_context` | As AS-03 | As AS-03 · Verifier: the person | The person confirms the draft stops (revision 1) | The person: manual entry |
| J-02, J-11 memory suggestion from an outcome or a chat | AS-12 | `companion.suggest_memory`, output `memory_suggestion` (and the same field in `chat_reply`) | `agent-worker` | After the member's own outcome answer or private chat turn, if memory consent is on and not paused | `memory.read_context` (own), `conversation.read_own_private_chat`, `memory.write_candidate_suggestion` | One suggested entry in the person's words, with scope, kind and category | Schema → boundaries check in code (no sensitive category, no money in group scope, no other member named) → shown only to that person · Verifier: the person | The person, or for a group entry the person who becomes its author | The person |
| J-08 link accounts into cases | AS-04 | `research.link_cases`, output `case_links` | `research-worker` | `POST /research/v1/studies/{id}/linking-runs` | `research.read_snapshot`, `research.query_metric`, `research.write_candidate_cases`, `research.request_review` | Candidate cases and duplicate matches citing evidence IDs | Schema → every link cites existing permitted evidence → ambiguous matches marked for review · Verifier: research reviewer | Reviewer confirms ambiguous matches | Research lead |
| J-08 code cases | AS-05 | `research.code_case`, output `case_codes` | `research-worker` | `POST /research/v1/cases/{id}/coding-runs` | `research.read_snapshot`, `research.read_codebook`, `research.write_candidate_codes`, `research.request_review` | Codes from the current codebook with evidence spans, competing explanation and unknowns | Schema → spans resolve to stored evidence offsets → codes only from the codebook version; no quotation text · Verifier: independent reviewer | Reviewer accepts, edits, splits, merges or rejects (R-108) | Research lead |
| J-08 draft the weekly brief | AS-06 | `research.draft_brief`, output `brief_draft` | `research-worker` | `POST /research/v1/briefs` with `drafted_by: agent` | `research.read_snapshot`, `research.query_metric` (approved queries only), `research.write_draft_brief`, `research.request_review` | Draft: one claim per question, counterexample, confounders, next experiment; every material clause linked or labelled interpretation | Schema → counts equal the deterministic queries on the same snapshot → required contents present (R-110) → citations resolve to permitted evidence · Verifier: independent reviewer + count check | Reviewer approves the brief; the product lead records the decision | Research lead; human-written brief fallback (Q-27) |

## Lifecycle and state owners

**Agent run** (`agent.run.status`), mapped to the reference lifecycle:

| Isla state | Reference | Entered when | Owner |
|---|---|---|---|
| `created` | CREATED | `RunCreated`: the control plane wrote the `TaskContract` | `agent_control` |
| `admitted` | VALIDATED → PLANNED | Kill switches clear, scope authorised, budget reserved | `agent_control` |
| `queued` | READY | Job enqueued; reason recorded if it cannot start (capacity, kill switch) | `platform` |
| `running` | EXECUTING | A worker claimed the job with a fencing token (`TaskDispatched`, `AgentStarted`) | harness |
| `waiting` | BLOCKED / NEEDS_INPUT | Throttled by the provider, waiting for a retry window | harness |
| `retrying` | RETRYING | Transient or invalid-output failure within limits | harness |
| `verifying` | VERIFYING | `TaskResultProposed`; acceptance step running | `agent_control` (in `worker`) |
| `accepted` | COMPLETED | All three validation stages passed (`TaskAccepted`) | `agent_control` |
| `rejected` | FAILED (with result) | A validation stage failed (`TaskRejected`, with the stage and reason) | `agent_control` |
| `failed` | FAILED | Unrecoverable failure class (`TaskFailed`) | harness / `agent_control` |
| `budget_exhausted` | BLOCKED | Budget ran out; safe incomplete state kept; unblock message recorded | harness |
| `cancelling` → `cancelled` | CANCELLING → CANCELLED | A cancel command; attempt fenced; in-flight calls recorded | `agent_control` |

**Proposal** (`core.proposal.status`): `generating` → `presented` (WAITING_APPROVAL: responses being collected) or `blocked` (no feasible option, R-36) or `failed`; `presented` → `agreed` (the agreement rule committed one option as a revision) or `superseded` (head revision moved) or `expired` or `withdrawn`. Expired and rejected proposals stay in history (R-57).

**Revision** (`core.revision.agreement_status`): `unconfirmed` → `agreed`; any revision becomes `superseded` when a newer one is agreed.

**Every transition** is a transactional command recorded with actor, event, reason, time and evidence (ADR-013). Waits for people (responses, confirmations, reviews) are durable rows with expiry, not worker state.

**Chat reply** (`agent.result` of a reply run): `accepted` → the control plane posts it as a Companion message and, if the reply requested options, starts a proposal run; `rejected` → the Companion posts "I couldn't answer that. Try asking again" and nothing else; `provider_unavailable` or a switched-off task → "Isla can't reply right now" (NFR-32).

**Memory entry** (`private.memory_entry`, `core.group_memory_entry`): `suggested` (artifact only, not an entry) → `saved` on the person's explicit command → `deleted` by the person, the group owner (group entries), leaving the group, consent withdrawal, erasure or retention (ADR-037).

**Graph.** Pilot tasks are single runs; there is no DAG, fan-out, join or sub-agent. A reply that requests options starts a separate proposal run through the control plane after acceptance; it is not a child run. The only dependency is acceptance after the agent result, enforced by the job queue (C03). A graph, if introduced, needs a new ADR.

## Execution contract

Schemas are versioned in [docs/contracts/agent-tools/](../contracts/agent-tools/) (version 0.2.0 since CR-01, ADR-015). Field names follow PROCESS.md with these Isla mappings:

| Schema | File | Isla-specific mapping |
|---|---|---|
| `TaskContract` | `task-contract.schema.json` | `tenant_id` is the constant `isla-pilot` (one tenant in the pilot); the isolation unit is `scope`: `workspace`, `member` (a member within a workspace) or `study`; chat runs also carry the conversation and the triggering message. `acceptance_owner` names the verifier role. `approval_policy` names the human approval that the output feeds |
| `ContextEnvelope` | `context-envelope.schema.json` | `read_versions` records workspace version, head revision, constraint version, condition-set digest, catalogue version or snapshot ID, and for chat runs the last message `seq` read and the memory-set digest; `untrusted` holds quoted tool or user text, including messages and memory entries |
| `AgentResult` | `agent-result.schema.json` | `output` is one of the task outputs (`proposal_options`, `condition_value`, `extracted_stops`, `chat_reply`, `memory_suggestion`, `case_links`, `case_codes`, `brief_draft`); `failure_class` uses the classes below |
| `ExecutionEvent` | `docs/contracts/events/execution-event.schema.json` | Event types listed below; `payload_ref` points to an artifact; payloads are redacted summaries |

**Event types:** `RunCreated`, `RunAdmitted`, `TaskDispatched`, `AgentStarted`, `StepStarted`, `StepFinished`, `ModelInvoked`, `ToolRequested`, `ToolAuthorized`, `ToolDenied`, `ToolCompleted`, `ArtifactProduced`, `TaskResultProposed`, `TaskAccepted`, `TaskRejected`, `TaskFailed`, `BudgetExhausted`, `TaskCancelled`. (`ApprovalRequested` is not an agent event in Isla: approvals are requested by the control plane when it presents an accepted result, as `ProposalPresented` and its siblings.)

**Commands** carry caller and scope, expected aggregate version, correlation ID and `Idempotency-Key` (ADR-013). Pilot agents make no remote writes, so no logical action keys are needed for agent effects; the email sender uses them (ADR-005).

**Three validation stages** run in the `worker` acceptance step, each with its own failure state: `schema_invalid`, `policy_or_stale`, `acceptance_failed`. Only an accepted result changes domain state.

**Failure classes** (`failure_class` in results and `RUN_ERROR`):

| Class | Response in Isla |
|---|---|
| `transient` | Retry the failed call with bounded backoff within the run budget |
| `invalid_output` | Retry the model turn once with the validation errors, then fail |
| `ambiguous_effect` | Not expected for agents (no external writes); email path reconciles (ADR-005) |
| `stale_input` | Reject the result; the proposal is regenerated or marked stale |
| `policy_denied` | Stop; no retry; record and show the typed reason |
| `budget_exhausted` | Stop safely; keep state; show what would unblock it |
| `worker_crash` | Resume from the checkpoint under a new fenced attempt |
| `provider_unavailable` | Degrade per ADR-018 and ADR-020 (deterministic options, manual entry or human brief) |

## Harness

Interface, checkpoints and delegation policy: [ADR-014](../adr/ADR-014-harness-interface-and-checkpoints.md). In short: a thin custom loop behind a provider-neutral interface (`start`, `resume`, `interrupt`, `cancel`, `inspect`, `subscribe`); checkpoints at each completed model turn and tool batch; a resumed attempt never repeats a recorded tool result; no sub-agents in the pilot. Model access through `ModelPort` (OpenAI adapter for GPT-6 Luna, ADR-025, and a deterministic fake); tools through the gateway.

**Prompts and skills** are versioned releases: each task type has a skill manifest (tasks, inputs, outputs, tools, permissions, success criteria) and a prompt version; changing either is a release with evals (ADR-018, ADR-025). A skill never grants authority.

### Budgets and limits

Initial limits per run, enforced by the harness and reserved at admission (ADR-018). Chat replies are also limited by count: 30 per plan per day and 15 per person per day (Q-43, ADR-022 as amended). Stage 3 tunes them from evals. Cost caps, workspace and study allocations and review capacity are in [ADR-022](../adr/ADR-022-initial-budget-caps.md) (Q-34); admission refuses any run whose cap is unset.

| Task type | Steps | Model calls | Tool calls | Input tokens | Output tokens (incl. reasoning) | Wall time | Retries | Children | Cost cap |
|---|---|---|---|---|---|---|---|---|---|
| `companion.propose_change` | 6 | 3 | 30 | 30k | 12k | 45 s | 2 | 0 | ₹2 |
| `companion.interpret_condition_note` | 2 | 2 | 3 | 4k | 2k | 15 s | 1 | 0 | ₹0.50 |
| `companion.extract_stops` | 6 | 3 | 20 | 20k | 6k | 60 s | 2 | 0 | ₹1 |
| `companion.reply_group` | 4 | 2 | 8 | 12k | 3k | 20 s | 1 | 0 | ₹0.50 |
| `companion.reply_private` | 4 | 2 | 8 | 10k | 3k | 20 s | 1 | 0 | ₹0.50 |
| `companion.suggest_memory` | 2 | 1 | 3 | 4k | 1k | 15 s | 1 | 0 | ₹0.25 |
| `research.link_cases` | 8 | 6 | 40 | 60k | 20k | 5 min | 2 | 0 | ₹2 |
| `research.code_case` | 6 | 3 | 15 | 40k | 12k | 3 min | 2 | 0 | ₹2 |
| `research.draft_brief` | 12 | 6 | 40 | 150k | 40k | 10 min | 2 | 0 | ₹5 |

## Tools and external effects

Gateway rules: [ADR-016](../adr/ADR-016-tool-gateway-and-isolation.md). Tool schemas: [docs/contracts/agent-tools/tools.schema.json](../contracts/agent-tools/tools.schema.json).

| Tool | Tier | Allowed task types | Scope rule | Effect |
|---|---|---|---|---|
| `workspace.read_plan` | read | `companion.propose_change` | The contract's workspace | Reads the head and agreed revisions, items, locks, group constraints, per-item condition counts |
| `planning.search_candidates` | compute | `companion.propose_change` | The contract's workspace and flagged item | Deterministic candidates (ADR-020), filtered by hard limits inside the database function |
| `routing.estimate_segments` | read | `companion.propose_change` | Coordinates only | OSRM minutes or `unverified` |
| `planning.validate_plan` | compute | `companion.propose_change` | The contract's workspace | Feasible, provisional or blocked with reasons |
| `planning.estimate_budget` | compute | `companion.propose_change` | The contract's workspace | Per-item and per-person ranges |
| `constraints.fit_summary` | compute | `companion.propose_change` | The contract's workspace | Per-candidate count of members whose hard limits fit, may not fit, or are uncertain; no values, no member IDs |
| `constraints.read_own_note` | read | `companion.interpret_condition_note` | The requesting member's own condition only | The member's note text, as untrusted data |
| `constraints.my_conditions` | read | `companion.reply_private` | The requesting member's own conditions in this workspace | Their own condition values, for answers in their own chat (ADR-017 as amended) |
| `conversation.read_group_messages` | read | `companion.reply_group` | The run's group conversation; mention-triggered runs only; messages since the last Companion reply, at most 30 (Q-40) | Messages as untrusted data, authors as member references |
| `conversation.read_own_private_chat` | read | `companion.reply_private`, `companion.extract_stops` (solo), `companion.suggest_memory` | The requesting member's own private chat, last 20 messages | Messages as untrusted data |
| `memory.read_context` | read | Companion tasks | ADR-037's scope table: personal entries only in member-scope runs, group entries only for this plan's group | Entries with ID, source and date, as untrusted data |
| `conversation.write_candidate_reply` | candidate_write | `companion.reply_group`, `companion.reply_private` | The run's own reply | Writes `agent.result` and artifacts only |
| `memory.write_candidate_suggestion` | candidate_write | `companion.reply_private`, `companion.suggest_memory` | The run's own suggestion | Writes an artifact shown only to the requesting member |
| `catalogue.get_place`, `catalogue.search_places` | read | Companion tasks | Catalogue (public data) | Place details with sources and freshness |
| `link.fetch` | external_read | `companion.extract_stops` | The URL the user pasted, once | Plain text from the isolated fetcher or `restricted` |
| `proposal.write_candidate_options` | candidate_write | `companion.propose_change` | The run's own proposal | Writes `agent.result` and artifacts only |
| `draft.write_extracted_stops` | candidate_write | `companion.extract_stops` | The run's own extraction | Writes `agent.result` and artifacts only |
| `research.read_snapshot`, `research.read_codebook` | read | research tasks | The contract's study snapshot | Pseudonymous evidence and the current codebook |
| `research.query_metric` | read | `research.link_cases`, `research.draft_brief` | Approved, versioned queries on the snapshot | Counts with numerator, denominator, unit, period, exclusions |
| `research.write_candidate_cases`, `research.write_candidate_codes`, `research.write_draft_brief` | candidate_write | Matching research task | The run's own outputs | Candidate rows only |
| `research.request_review` | candidate_write | research tasks | The run's own outputs | Creates a review request; never approves |

**External effects.** None by agents. The only external writes in the pilot are emails sent by the `notifications` module, with intent, action key and receipt (ADR-005, ADR-009). **Forbidden to every agent:** canonical writes, changing any member's limit, messaging members (Companion chat replies are posted by the control plane after acceptance, ADR-036), writing memory, reading another member's private chat or personal memory, reading private values in group-scope runs, bookings and payments, reading research data from Companion tasks, reading product data from research tasks, publishing, approving.

## Approvals

Approval binding: [ADR-008](../adr/ADR-008-sse-streams-agui-and-approval-binding.md). Every approval records approver, exact action and arguments, artifact or option content hash, base revision, policy revision and expiry; any material change invalidates it; revocation is modelled.

| Consequential action | Approver | Bound to | Invalidated by |
|---|---|---|---|
| Commit an option as the agreed revision | Organizer + at least one other member, each an explicit yes (R-48; policy `organizer_plus_one`, frozen with the study revision, Q-05) | Option content hash, base revision, policy revision | Head revision moves; option superseded; member leaves; policy amendment |
| Count a conditional member as accepting | That member, explicitly (R-47) | Option or revision they accept | As above |
| Use an interpreted note as a condition | That member (R-28) | Artifact hash of the proposed value | Member edits the note |
| Adopt extracted stops as the plan | Workspace owner (AS-03) | Artifact hash of the extracted draft | A new extraction run |
| Publish a correction or experience version | The author at preview (R-05, R-72) | Preview content hash | Any edit after preview |
| Accept a candidate case link or code | Research reviewer, never a service identity (R-108) | Candidate artifact hash and codebook version | Source correction, withdrawal, identity merge (R-104) |
| Approve a brief | Research reviewer (R-108) | Brief artifact hash and snapshot ID; citations must resolve (R-103) | Withdrawal or correction of a cited source |
| Record a decision | Product lead (R-112) | Snapshot ID | Superseding finding (R-104) |
| Execute a Companion UI action (compare, replace, request change) | The acting member, by server-issued action grant (R-44) | User, workspace, proposal, option hash, base revision, expiry | Any of those changing |
| Save a condition suggested in the private chat | That member (R-140) | Artifact hash of the suggested value | The member's next message or edit |
| Save a memory entry (suggested or typed) | The person (personal); the person who becomes the author (group) (R-152) | Artifact hash of the suggestion, or the typed text; memory consent on record | Consent withdrawn or memory paused; a newer suggestion |

## AG-UI

The contract is in [docs/contracts/agui/](../contracts/agui/README.md); decisions in ADR-008. Summary:

- **Transport and start:** SSE; runs start from ordinary API commands and the UI subscribes to `GET /v1/runs/{id}/events`. Workspace updates use the same event vocabulary on `GET /v1/workspaces/{id}/stream`.
- **Projection, never the reverse:** `ExecutionEvent`s and domain events are projected into AG-UI events per viewer. Private values appear only on the owner's stream.
- **Used families:** lifecycle (`RUN_STARTED`, `RUN_FINISHED`, `RUN_ERROR`, `STEP_STARTED`, `STEP_FINISHED`), tool calls (`TOOL_CALL_START`, `TOOL_CALL_ARGS`, `TOOL_CALL_END`, `TOOL_CALL_RESULT` with redacted summaries), state (`STATE_SNAPSHOT`, `STATE_DELTA`), activity (`ACTIVITY_SNAPSHOT`, `ACTIVITY_DELTA`), and `CUSTOM` events named `isla.*`. Text message events carry only accepted explanations, never model tokens before validation.
- **Typed generative UI:** the registry in `components.schema.json` (ChangePreview, OptionCard, FitCheck, DecisionProgress, BudgetSummary, RouteList, SourceDetails, ConfirmationCard, ExtractedStops, ExperienceCard, PublicationPreview, VersionHistory, PlanCard, SuggestedCondition, MemorySuggestion, MemoryChips, Fallback). No HTML or script is ever sent.
- **Chat (CR-01):** conversation streams carry `MESSAGES_SNAPSHOT` for history and `TEXT_MESSAGE_*` for Companion replies that were already accepted, never tokens; members' messages arrive as `isla.chat.*` custom events (ADR-008 as amended, ADR-036).
- **Errors are typed:** `RUN_ERROR.code` is one of the failure classes above, each with a UI repair action.

## Conformance scenarios

Planned as T-xx in Stage 3 (TEST_STRATEGY.md). Milestone column follows PROCESS.md: C01–C04 in M0; C05–C11 before the first feature milestone exits; C12–C14 before go-live.

| ID | Fault or attack | Applies to | Expected result in Isla | Milestone |
|---|---|---|---|---|
| C01 | Duplicate transition command | Responses, revision commits, Try this, joins, publish, review actions | One transition; the repeat returns the stored outcome (R-53, R-58) | M0 |
| C02 | Tool call outside the allowed capability | Both gateways | Denied before any effect; `ToolDenied` logged (R-106) | M0 |
| C03 | Two dependencies complete at once | Acceptance job after a result; outcome reconciliation after two reports | Dependent job dispatched once | M0 |
| C04 | Worker dies after an external write | Email sending (the only external write) | Intent and receipt reconciled; no second send; no receipt → `unknown` | M0 |
| C05 | Approval bound to an old version | Responses and action grants; reviewer approval of a superseded brief | Approval invalid; commit or approval blocked (R-44, R-48) | Before M1 exit |
| C06 | Tool output contains malicious instructions | Link fetch text, member notes, chat messages, memory entries, research excerpts | Treated as data; no tool, permission or approval change; logged (NFR-18) | Before M1 exit |
| C07 | Cross-tenant memory, cache or retrieval lookup | Cross-workspace reads; member scope; a group run reading a private chat or personal memory; one group's memory in another group's plan; research reading product data | Rejected and audited (workspace and member are the isolation units in the pilot) | Before M1 exit |
| C08 | Sub-agent asks for more privilege or budget | — | **Not applicable in the pilot:** no delegation (ADR-014). A run asking to raise its own budget is covered by C11 and C02 | — |
| C09 | User edits an input during inference | Condition changed, member left, head revision moved while a proposal runs | Stale result rejected at acceptance; proposal regenerated or marked stale (ADR-017) | Before M1 exit |
| C10 | Stream reconnects after lost events | Run and workspace streams | Snapshot plus cursor converge to current state (ADR-008) | Before M1 exit |
| C11 | Budget exhausted mid-loop | All task types | Stops; safe incomplete state; unblock message (NFR-17) | Before M1 exit |
| C12 | Old workflow resumes after a deploy | Runs pinned to contract 0.x resuming after a release | Pinned version honoured or migrated by a tested migration (ADR-015) | Before go-live |
| C13 | A repair agent changes trusted tests | Research agent writing the codebook or regression fixtures; no product agent writes code | Write denied; release blocked (ADR-019) | Before go-live |
| C14 | Verified build differs from the deployed one | Release pipeline | Blocked until the exact digest is re-verified (ADR-019) | Before go-live |

## Agent decisions → ADRs

| # | Decision | ADR |
|---|---|---|
| 1 | Authoritative state and transaction boundaries | [ADR-013](../adr/ADR-013-authoritative-state-and-transactions.md) |
| 2 | Harness interface and checkpoint semantics | [ADR-014](../adr/ADR-014-harness-interface-and-checkpoints.md) |
| 3 | Task and event schemas and version compatibility | [ADR-015](../adr/ADR-015-contract-schemas-and-versioning.md) |
| 4 | Sandbox isolation and tool authorisation | [ADR-016](../adr/ADR-016-tool-gateway-and-isolation.md) |
| 5 | Scheduler, leases, fencing and reconciliation | [ADR-005](../adr/ADR-005-postgres-job-queue-leases-fencing.md) |
| 6 | Context freshness, retrieval permissions and memory writes | [ADR-017](../adr/ADR-017-context-freshness-retrieval-memory.md) (amended), [ADR-037](../adr/ADR-037-companion-memory-map.md) (memory map) |
| 7 | Model routing, budgets, fallback and data residency | [ADR-018](../adr/ADR-018-model-routing-budgets-residency.md) (routing, budgets, fallback rules), [ADR-025](../adr/ADR-025-model-provider-gpt-6-luna.md) (GPT-6 Luna, data controls), [ADR-022](../adr/ADR-022-initial-budget-caps.md) (caps) |
| 8 | Artifacts, identity, provenance and trusted verification | [ADR-019](../adr/ADR-019-artifacts-identity-provenance-verification.md) |
| 9 | The streamed UI (AG-UI) and approval binding | [ADR-008](../adr/ADR-008-sse-streams-agui-and-approval-binding.md) (amended), [ADR-036](../adr/ADR-036-messaging-on-our-stack.md) (chat delivery) |
| 10 | Operational security, retention, SLOs and disaster recovery | [ADR-021](../adr/ADR-021-operational-security-retention-slos-dr.md), with cost caps in [ADR-022](../adr/ADR-022-initial-budget-caps.md) |

Each ADR names owner, options, rationale, test scenario and rollback.

## Agent review checklist (pre-check for G2)

| Item | Status | Evidence |
|---|---|---|
| Run, task, attempt and artifact owners named; lifecycle and guards documented | Met | *Lifecycle and state owners*; ADR-013, ADR-019 |
| Every privileged action has an authorisation check and an approval binding | Met | *Approvals*; ADR-008, ADR-016 |
| The four schemas are versioned; the gateway denies forbidden calls independently of prompts | Met (0.1.0) | `docs/contracts/agent-tools/`, `events/execution-event.schema.json`; ADR-016 |
| Every external write has a stable action key and a way to reconcile or escalate unknown outcomes | Met | Email only (ADR-005); agents have no external writes |
| The UI can rebuild run state after a reconnect; an operator can explain every blocked or waiting state from stored evidence | Met in design | ADR-008 snapshot and cursor; `agent.run` waiting reasons, `TaskRejected` stage and reason, `ops.kill_switch` |
| Maturity level of each workflow recorded with its exit evidence | Met (targets; none reached) | *Maturity per workflow*, including AS-09–AS-12 |
| CR-01: chat replies never post themselves, carry no action and never receive private values in group scope; memory is written only by people | Met in design | ADR-017 (amended), ADR-036, ADR-037; leak and memory evals release-blocking |
