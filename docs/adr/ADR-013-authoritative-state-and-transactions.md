# ADR-013: Authoritative state lives in the control plane; one transaction per command; agents write only candidates

Status: Accepted    Date: 2026-11-30
Owner: Tech lead · Decided by the tech lead (Stage 2a) · Agent decision 1: authoritative state and transaction boundaries

**Context.** The PRD's *Trip state and public lineage* separates working state (agents may draft; expiry or failure leaves the approved itinerary available) from canonical state (authorised service transactions control writes). *Planning and decision transactions* step 5: on confirmation, recheck permission, freshness, the approval rule and the expected revision, and commit patch, revision, budget impact and audit atomically with an event. R-53 (atomic, idempotent commit), R-54 (stale edits rejected), R-58 (outcome by request ID), NFR-21 (audit). PROCESS.md golden rules 1 and 3: the model proposes, a deterministic control plane authorises; a model completion never completes a task by itself.

**Decision.**
- **Owners.** Domain truth is owned by the control-plane modules in `api` (workspaces, constraints, proposals, revisions, publishing, outcomes, moderation, consent) and, for study and research records, by `research-api`. Workflow and task state (runs, attempts, jobs) is owned by `agent_control` and `platform`. Agent scratchpads are checkpoints owned by the harness and never authoritative. Artifacts are owned by the artifact store ([ADR-019](ADR-019-artifacts-identity-provenance-verification.md)). UI projections are read models, never guards.
- **Aggregates and their version:** `workspace` (with its revisions, proposals, responses, membership), `experience`, `moderation_case`, `study`, `case`, `brief`, `agent.run`. Each has a `row_version` incremented on every accepted transition.
- **One transaction per command:** idempotency lookup → authorise → lock the aggregate row and compare the expected version → guards in code → write state, audit event, outbox events and idempotency record → commit. Remote calls (model, routing, email) never happen inside it.
- **Idempotency:** every state-changing command carries an `Idempotency-Key`; the record stores the request hash and outcome; a repeat returns the stored outcome; a reused key with a different body is rejected (R-53, R-58).
- **Agents write candidates only.** Agent runs write to `agent.result` and `agent.artifact`. The `worker`'s acceptance step (control-plane code, `isla_worker` role) runs the three validation stages and only then writes presented options or draft stops into domain tables. Promotion to a revision happens only through a human command satisfying the agreement rule.
- **Transitions are recorded** with actor, event, reason, time and evidence (audit event plus outbox event).

**Alternatives.**
- *Let the agent service commit validated proposals directly:* removes a hop but puts canonical writes behind a model-driven process. Rejected (golden rule 1).
- *Event sourcing for workspaces:* replay and history for free, but more machinery than the pilot needs; immutable revisions already give history. Rejected.

**Consequences.** Every write path looks the same and is testable without a model; agent results take one extra asynchronous step before members see them.

**Verification.** C01 (duplicate command → one transition, replay-safe receipt); R-53 (failure midway leaves no partial revision); C09 (input changed during inference → stale result rejected at acceptance).

**Rollback.** Not expected; the boundary is the core safety property.
