# ADR-001: Modular monolith with separate service identities, workers and a PostgreSQL outbox

Status: Accepted    Date: 2026-11-30
Owner: Tech lead · Decided by the tech lead (Stage 2a)

**Context.** The PRD's *Service architecture* starts from a modular monolith with explicit domain ownership, so social distribution, approved plan state and research evidence can be tested independently. PROCESS.md golden rule 9 asks for a modular monolith, workers and PostgreSQL with an outbox unless an ADR shows the need for more. The pilot is small: eight groups of four to six adults and up to five creators (*Discovery and field pilot*). Separation of duties is a Must: the consumer app, consent filter, analytics, model workers and reviewers use separate service identities, storage access and audit logs (NFR-22). Commits must be atomic with their outbound event (R-53), and every job and notification idempotent (NFR-07).

**Decision.**
- One Python codebase organised as domain modules with explicit public interfaces (module list: [ARCHITECTURE.md, Components](../architecture/ARCHITECTURE.md#components-c4-level-3)). Modules call each other only through those interfaces or through outbox events; no module reads another module's tables.
- The codebase is deployed as several processes, each with its own service identity (IAM role and database role): `api`, `research-api`, `worker`, `agent-worker`, `research-worker` and `consent-filter`. A Next.js `web` app, an isolated `link-fetcher` and the `routing` engine (ADR-007) complete the containers.
- One PostgreSQL instance (ADR-003) with a schema per domain and a role per identity. Every state change writes its domain event to a transactional outbox in the same transaction (ADR-013); workers consume it at least once and deduplicate by event ID.
- No message broker, Redis or workflow platform in the pilot. Background work runs on a PostgreSQL job queue (ADR-005).
- Module boundaries are checked in CI by an import-rule test (written in Stage 3).

**Alternatives.**
- *Microservices:* rejected. Distributed transactions and per-service operations cost far more than a pilot of this size justifies, and R-53 wants a single atomic commit.
- *A single process with one database role:* rejected. It cannot satisfy NFR-22's separate identities and storage access.
- *Message broker (SQS, Kafka) and Redis:* rejected for now. The outbox in PostgreSQL gives the same at-least-once delivery without a second consistency boundary. Revisit if outbox lag breaches the SLO in OBSERVABILITY.md.

**Consequences.**
- Easier: one repo, one migration stream, one transaction for commit, audit and event; modules can later be extracted along the same seams.
- Harder: the boundary discipline is ours to enforce (import rules, per-schema grants), and all processes share one database's capacity.
- Must now: define database roles and grants per identity (ADR-003); write the import-rule test in M0.

**Verification.** Conformance C01 (duplicate transition → one transition) and an architecture test that fails when a module imports another module's internals or a process role reads a schema it has no grant for.

**Rollback.** A module can be moved to its own service by replacing in-process calls with its existing outbox events and an HTTP interface; data stays in its own schema.
