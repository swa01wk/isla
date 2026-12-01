# AG-UI contract: Isla

Version **0.2.0** (draft; 0.2.0 adds CR-01 chat, 2026-12-02) · Decisions: [ADR-008](../../adr/ADR-008-sse-streams-agui-and-approval-binding.md) (amended), [ADR-036](../../adr/ADR-036-messaging-on-our-stack.md) · Rules: [PROCESS.md, AG-UI](../../PROCESS.md#ag-ui-the-contract-between-agents-and-the-ui) · Agent side: [AGENT_ARCHITECTURE.md, AG-UI](../../architecture/AGENT_ARCHITECTURE.md#ag-ui)

AG-UI is the vocabulary of Isla's three server-to-client streams (run, workspace and, since CR-01, conversation). Canonical `ExecutionEvent`s and domain events are projected into AG-UI events **per viewer**; nothing flows the other way. Commands go to the REST API.

| File | Contents |
|---|---|
| [agui-event.schema.json](agui-event.schema.json) | The AG-UI event types Isla emits and its constraints on them |
| [state.schema.json](state.schema.json) | `RunState` and `WorkspaceState` snapshots (per viewer), decision progress, activity |
| [custom-events.schema.json](custom-events.schema.json) | `CUSTOM` events named `isla.*` |
| [components.schema.json](components.schema.json) | Typed generative UI registry and server-issued actions (R-44) |
| [examples/proposal-run.sse](examples/proposal-run.sse) | Recorded run stream for a café swap, replayed in tests |
| [examples/workspace-stream.sse](examples/workspace-stream.sse) | Recorded workspace stream for the same agreement, as the organizer sees it |
| [examples/group-chat-stream.sse](examples/group-chat-stream.sse) | Recorded group conversation stream: history, a Companion mention, the accepted reply and the proposal card (CR-01) |

**Protocol version:** the AG-UI 1.x core event set, with field names verified against the AG-UI event reference on 2026-12-01 (ADR-008). SDK packages are pinned by the M0 lockfiles and upgraded only through a spec that re-runs the recorded streams.

## Streams

| Stream | Endpoint | Who may subscribe | Starts with |
|---|---|---|---|
| Run | `GET /v1/runs/{runId}/events` (and `/research/v1/runs/{runId}/events`) | The requester; for workspace runs, current members of that workspace (private parts removed) | `STATE_SNAPSHOT` of `RunState` |
| Workspace | `GET /v1/workspaces/{workspaceId}/stream` | Current members; each gets their own projection | `STATE_SNAPSHOT` of `WorkspaceState` |
| Conversation (CR-01) | `GET /v1/conversations/{conversationId}/stream` | The group conversation: current members. A private Companion conversation: its member only | `MESSAGES_SNAPSHOT` with the latest 50 messages |

**Transport.** Server-Sent Events (`text/event-stream`). Each message:

```
id: <per-stream sequence>
event: <AG-UI type>
data: <JSON event>
```

A comment heartbeat (`: hb`) every 15 s.

**How runs start.** By ordinary API commands, which return a `run_id` (for example `POST /v1/workspaces/{id}/proposals` → `202 {proposal_id, run_id}`). The client never sends AG-UI run requests, shared state or frontend tools.

**Resume.** Reconnect with `Last-Event-ID: <seq>`. The server sends a fresh `STATE_SNAPSHOT`, then every event after `seq`. The client checks sequence and drops duplicates. If the cursor is older than the retained window, the server sends the snapshot only. Nothing is replayed as an action (C10).

**Authorisation and renewal.** Checked on connect and before each batch: session, membership, role, invite validity, block status. When access ends the server sends `CUSTOM isla.access.ended` and closes the stream (NFR-05).

## Event mapping

| Source (canonical) | AG-UI event | Content rules |
|---|---|---|
| `AgentStarted` | `RUN_STARTED` (`threadId` = workspace or study ID) | — |
| `StepStarted` / `StepFinished` | `STEP_STARTED` / `STEP_FINISHED` (`stepName` from the fixed step list) | — |
| Run `waiting` or `retrying` | `ACTIVITY_SNAPSHOT` / `ACTIVITY_DELTA` (`activityType: isla.waiting`) | Reason and retry time; no provider error text |
| `ToolRequested` → `ToolAuthorized` | `TOOL_CALL_START`, then `TOOL_CALL_ARGS` | Arguments as a redacted human summary only |
| `ToolCompleted` | `TOOL_CALL_END`, then `TOOL_CALL_RESULT` | Result as a redacted count or status ("4 candidates found") |
| `ToolDenied` | `TOOL_CALL_END` plus `ACTIVITY_DELTA` | Shown to operators in inspect views; members see only progress |
| Run state changes | `STATE_DELTA` on `RunState` | JSON Patch |
| `TaskAccepted` | `CUSTOM isla.ui.render` (accepted `UiPayload`), optional `TEXT_MESSAGE_*` with the accepted explanation, `CUSTOM isla.proposal.presented`, then `RUN_FINISHED` | Model-written text appears only here, after acceptance |
| `TaskRejected`, `TaskFailed`, `BudgetExhausted`, `TaskCancelled` | `RUN_ERROR` with `code` | See *Errors* |
| `ProposalBlocked` | `CUSTOM isla.proposal.blocked`, `STATE_DELTA` | `can_revise_own_limit` true only on the stream of the member whose limit blocks every option |
| `ResponseRecorded` | `STATE_DELTA` on `progress` | Accepters by name; conditions as per-item counts; a condition or decline shows as answered-not-accepted (R-46) |
| `RevisionCommitted` | `CUSTOM isla.revision.committed`, `STATE_DELTA` | `reaccept_needed` per viewer (R-55) |
| `ConditionSet` / `ConditionWithdrawn` | Owner's stream: `STATE_DELTA` on `my_conditions`; others: `STATE_DELTA` on `conditions_by_item` | Values only on the owner's stream (R-29) |
| Fit evaluation after a proposal or condition change | `CUSTOM isla.fit.updated` | Owner's stream only (R-37) |
| `SourceVersionSuperseded`, stale action, expiry | `CUSTOM isla.notice` | — |
| `MemberLeft`, `MemberRemoved`, `InviteRevoked`, `UserBlocked` | `CUSTOM isla.access.ended` to the affected viewer, then close | — |

| Conversation stream connect or cursor gap (CR-01) | `MESSAGES_SNAPSHOT`: AG-UI messages (`id`, `role` user/assistant/system, `content`, `name`) plus `metadata.isla_messages` with Isla's details per message (`ChatMessage`: seq, author, kind, card, state, mentions) | Deleted, removed and hidden messages have no text; private conversations only on their member's stream |
| `MessagePosted` by a member or the system (CR-01) | `CUSTOM isla.chat.message_posted` (`ChatMessage`) | No private value ever (R-139, R-141) |
| `MessageEdited`, `MessageDeleted`, moderation hide or restore, erasure (CR-01) | `CUSTOM isla.chat.message_updated` | Text only when edited or restored |
| Companion reply accepted and posted (CR-01) | `TEXT_MESSAGE_START` (`role: assistant`), `TEXT_MESSAGE_CONTENT` with the whole accepted text, `TEXT_MESSAGE_END`, then `CUSTOM isla.chat.message_posted` for the same `message_id` **without text**, carrying seq, memory chips and any cards | Never tokens as generated; replies carry no actions of their own (R-44) |
| Unread or mention changes (CR-01) | `CUSTOM isla.chat.unread` on the workspace stream | Counts and flags only |

`RAW` is not used: Isla never forwards raw provider events. `MESSAGES_SNAPSHOT` is used only on conversation streams (CR-01).

## Errors

`RUN_ERROR.code` tells the UI which repair action to show.

| Code | Meaning | UI repair action |
|---|---|---|
| `provider_unavailable` | The model service is unavailable; deterministic options or manual entry offered | Show the degraded options or manual entry |
| `budget_exhausted` | Run or allocation budget ran out (NFR-17, R-121) | Explain what is still available; approved plan stays readable |
| `stale_input` | The plan or a condition changed while the run worked (C09) | Reload the latest revision; offer to ask again |
| `policy_denied` | A gateway or kill-switch denial | Explain plainly; no retry button |
| `invalid_output` | Output failed validation twice | Offer retry |
| `timeout` | Wall-time limit reached (NFR-03) | Offer retry; approved plan unchanged |
| `cancelled` | Cancelled by a person | None |
| `kill_switch_active` | Operator disabled this capability | Explain it is temporarily unavailable |
| `access_ended` | Viewer lost access mid-run | Close the view |
| `internal` | Anything else | Offer retry and show the request ID |

## Typed generative UI

A Companion result can ask for components only from [components.schema.json](components.schema.json): `ChangePreview`, `OptionCard`, `FitCheck`, `DecisionProgress`, `BudgetSummary`, `RouteList`, `SourceDetails`, `ConfirmationCard`, `ExtractedStops`, `ExperienceCard`, `PublicationPreview`, `VersionHistory`, `Fallback`, and since CR-01 `PlanCard`, `SuggestedCondition` and `MemorySuggestion` (own stream only) and `MemoryChips` (personal chips on their owner's stream only).

- Props carry trusted IDs; the client fetches authorised detail through the API with the viewer's permissions.
- Every action is a server-issued grant (`act_…`) bound to user, workspace, proposal, option content hash and base revision, with an expiry; `POST /v1/actions/{actionId}/execute` revalidates all of them (R-44).
- If a payload fails schema validation, the client renders `Fallback` (readable facts and a link to the workspace view) and no actions.
- The same decision must be available as text, to screen readers and on narrow screens (PRD *Generative UI contract*, NFR-13).

## Redaction

Events carry summaries and references, never secrets, signed URLs, raw prompts, untrusted page text, private condition values (except on the owner's stream), or another member's private fit. Payloads are fetched through authorised APIs.

## Testing

Recorded streams in `examples/` are replayed in Playwright against the UI (PROCESS.md, Agent evals). Contract tests validate every emitted event against these schemas and assert that no private value appears on a non-owner stream (NFR-08). `check_contracts.py` also fails if a recorded workspace or group-chat stream contains a condition value, a suggested condition or a personal memory chip.
