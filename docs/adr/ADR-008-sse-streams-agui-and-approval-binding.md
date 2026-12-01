# ADR-008: Server-Sent Events for workspace and run streams, AG-UI events, runs started by API commands, and approvals bound by server-issued action grants

Status: Accepted; amended 2026-12-02 by CR-01 (conversation streams, Companion text replies)    Date: 2026-11-30
Owner: Tech lead · Decided by the tech lead (Stage 2a) · Agent decision 9: the streamed UI (AG-UI) and approval binding

**Context.** Members need live progress (who answered, what remains: R-46) and background proposal progress with timeout and retry (NFR-03). Every read, including event streams, is authorised server-side (NFR-06); private conditions never appear in another member's stream (R-29, NFR-08); revocation is immediate on open screens (NFR-05). Companion output uses versioned components from an approved registry; actions are short-lived server-issued IDs bound to user, workspace, proposal and base revision, revalidated at execution (R-44). PROCESS.md (AG-UI) asks each product to choose how runs start and to project canonical events into AG-UI, never the reverse. The PRD suggests WebSockets or Liveblocks with Redis for updates.

**Decision.**
- **Transport:** Server-Sent Events from the `api` process. Two stream kinds, both per viewer:
  - **Workspace stream** `GET /v1/workspaces/{id}/stream`: projections of workspace events for *this* member. A member's own fit labels and condition state appear only on their own stream.
  - **Run stream** `GET /v1/runs/{id}/events`: AG-UI events for one agent run, readable by the run's requester and, for workspace runs, members of that workspace (with private parts removed for others).
- **AG-UI as the event vocabulary** for both streams. Lifecycle, tool-call, state and activity events follow the AG-UI families; product events are `CUSTOM` with names `isla.<area>.<event>`. The mapping from canonical `ExecutionEvent`s and domain events lives in [docs/contracts/agui/README.md](../contracts/agui/README.md). **Pinned 2026-12-01:** the AG-UI 1.x core event set; every field in our schemas was checked against the AG-UI event reference (docs.ag-ui.com) that day. Isla emits no reasoning, sub-agent or chunk events. The SDK packages (`@ag-ui/core` for the web client, `ag-ui-protocol` for the Python projector) are pinned to exact versions by the M0 lockfiles, and TECH_STACK.md lists them. A package upgrade is a spec that re-runs the recorded-stream tests.
- **Runs start from ordinary API commands** (for example `POST /v1/workspaces/{id}/proposals` returns a `run_id`); the UI then subscribes to the run stream. The UI never sends AG-UI run requests, frontend tools or shared state to the server.
- **Resume:** every event carries a per-stream sequence used as the SSE `id`. On reconnect the client sends `Last-Event-ID`; the server sends a `STATE_SNAPSHOT` and then events after the cursor. The client drops duplicates by sequence. Nothing is replayed as an action.
- **No model text before validation:** model-written explanations reach the UI only after the result is accepted (AGENT_ARCHITECTURE.md, three validation stages). Progress is shown with step and activity events, not streamed tokens.
- **Approval binding:** consequential UI actions use **action grants** (`core.action_grant`): a server-issued ID bound to user, workspace, proposal, option, base revision, the option's content hash, the policy revision, and an expiry. Executing a grant re-checks all of them, plus the actor's current membership and role. A changed revision, option or policy makes it stale (R-44, R-54). Responses (accept, decline, conditional) are also bound to the exact revision or option content hash they answer (R-45).
- **Session renewal:** streams are authorised on connect and re-checked before each batch; a revoked or expired session closes the stream with a typed error.
- **Heartbeats** every 15 s keep the connection open through the load balancer (idle timeout set above that).

**Alternatives.**
- *WebSockets:* bidirectional, but we only need server-to-client; commands already go through the API. SSE has built-in resume (`Last-Event-ID`) and works through CloudFront and the ALB. Rejected.
- *Liveblocks:* a third-party processor for workspace state, data outside our boundary, and collaborative editing the pilot does not need. Rejected.
- *Redis pub/sub for fan-out:* unnecessary at pilot scale; the stream reads from the outbox-fed projection. Revisit if many `api` tasks need cross-task fan-out with low latency.
- *AG-UI run requests from the client:* would let the UI hold shared state and frontend tools. Rejected in favour of API commands that the server validates first.

**Consequences.**
- Easier: one event vocabulary for agent progress and workspace updates; streams rebuild after reconnect from snapshot plus cursor (C10).
- Harder: per-viewer projections cost more than broadcasting one stream; acceptable at pilot scale.
- Must now: a recorded-stream replay test in Playwright (PROCESS.md, Agent evals) and conformance C05 (approval bound to an old version) and C10 (stream reconnect).

**Verification.** C10: drop the connection after event N, commit two changes, reconnect with cursor N; the client converges to the same state as a fresh load. C05 and R-44: execute a grant issued for revision 4 after revision 5 commits → rejected as stale. NFR-08 scan of all stream payloads.

**Rollback.** The stream endpoint and event mapping are behind the `streams` module; switching transport to WebSockets keeps the same events.

**Amendment, 2026-12-02 (CR-01, applied with [ADR-036](ADR-036-messaging-on-our-stack.md) and [ADR-037](ADR-037-companion-memory-map.md)).**
- **A third stream kind: the conversation stream** `GET /v1/conversations/{id}/stream`, per viewer, for the group chat (current members) and a private Companion chat (its member only) (R-137, R-140). Same rules as the other two: authorised on connect and per batch, per-stream sequence as the SSE `id`, `Last-Event-ID` resume, heartbeats, closed by `isla.access.ended` (R-138).
- **`MESSAGES_SNAPSHOT`** carries chat history: the latest 50 messages on connect and whenever the cursor is too old. Members' and system messages after that arrive as `CUSTOM isla.chat.message_posted`; edits, deletions, removals and moderation hides as `isla.chat.message_updated`. The workspace stream adds `isla.chat.unread` (counts and mentions only).
- **`TEXT_MESSAGE_START` / `TEXT_MESSAGE_CONTENT` / `TEXT_MESSAGE_END`** are now emitted for Companion replies in a chat, with the message's ID. The rule "no model text before validation" is unchanged: the events carry the reply only after the acceptance step has accepted it (schema, policy and scope checks), so they replay the accepted text, never tokens as they are generated.
- **Approvals stay bound to cards.** A Companion reply in either chat is information only (R-44 as amended). Any action appears as a registry component (a proposal card or a suggested-condition or memory card) with a server-issued action grant; chat text never carries an action.
- **Wake-up for chat delivery.** Conversation streams are woken by PostgreSQL `LISTEN/NOTIFY` after a message commits, not by the outbox relay, to meet NFR-31 (ADR-036). The *Redis pub/sub* alternative above stays rejected.
- Verification adds: the recorded-stream replay covers a chat with a Companion reply; C10 for conversation streams; the NFR-08 stream scan covers chat events.
