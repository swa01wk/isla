# ADR-003: Amazon RDS for PostgreSQL 17, with a schema per domain and a role per service identity

Status: Accepted    Date: 2026-11-30
Owner: Tech lead · **Approved by the product owner on 2026-11-30** (Stage 2a thread; database choice)

**Context.** The PRD proposes PostgreSQL for canonical entities, revisions, lineage, proposals, approvals and a transactional event record (*Service architecture*). PROCESS.md golden rule 9 names PostgreSQL with an outbox. Requirements that shape the database: atomic commit with an outbound event (R-53), private conditions readable only by their owner and the planning service (R-29, NFR-08), separate storage access per service identity (NFR-22), consent enforcement that fails closed (NFR-10), versioned migrations and restore drills (NFR-16), RPO 24 h and RTO 4 h (A-17).

**Decision.**
- **Engine and hosting:** Amazon RDS for PostgreSQL 17 in ap-south-1 (ADR-002). Pilot sizing is a single-AZ burstable instance with automated backups, point-in-time recovery and daily snapshots copied to ap-south-2. Multi-AZ is not needed for a 99.0% monthly target; revisit before a larger cohort.
- **Schemas** (DDL draft: [docs/contracts/db/schema.sql](../contracts/db/schema.sql)):

| Schema | Holds | Written by |
|---|---|---|
| `core` | Users, sessions, catalogue, experiences and versions, workspaces, membership, invites, revisions, proposals, responses, outcomes, corrections, moderation, notifications, consent | `api`, `worker` |
| `private` | Private conditions, private notes, private memory and actual spend | Only through `SECURITY DEFINER` functions owned by `isla_private_owner` |
| `agent` | Runs, attempts, checkpoints, model and tool calls, artifacts, results, budget reservations | `agent-worker`, `research-worker` (own runs only); `worker` for acceptance |
| `ops` | Outbox, jobs, consumer offsets, idempotency records, audit log, usage records, kill switches | All app identities (append-only where stated) |
| `analytics` | Product analytics events | `worker` (analytics projector); read by `research-api` metrics |
| `study` | Studies, frozen revisions, amendments, groups, assignment, offers, interventions | `research-api`; `api` reads a narrow assignment view |
| `research` | Evidence, raw-file registry, cases, codes, codebook, claims, reviews, snapshots, briefs, decisions, withdrawals | `consent-filter` (evidence), `research-api`, `research-worker` (candidates only) |
| `research_identity` | Pseudonym map | `consent-filter` only |

- **Roles:** one login role per process (`isla_api`, `isla_research_api`, `isla_worker`, `isla_agent`, `isla_research_agent`, `isla_consent`) with grants only on what that process needs; IAM database authentication from each ECS task role. No process uses the owner role at runtime.
- **Row scoping:** member-scoped tables in `core` use row-level security driven by per-transaction settings (`app.actor_id`, `app.actor_kind`), as defence in depth behind the API's authorisation (NFR-06).
- **Private conditions:** no role has `SELECT` on `private` tables. Access is through functions: the owner reads their own values; the planning service gets fit labels and per-item counts, never values ([ADR-017](ADR-017-context-freshness-retrieval-memory.md)).
- **Migrations:** Alembic, forward-only, one migration per spec, checked in CI against a fresh database (NFR-16).
- **Extensions:** `pgcrypto`, `citext`. No PostGIS: travel times come from the routing engine (ADR-007).

**Alternatives.**
- *Aurora PostgreSQL Serverless v2:* higher minimum cost for a small pilot. Revisit at scale.
- *Self-managed PostgreSQL on ECS or EC2:* we would own backups, patching and point-in-time recovery. Rejected.
- *Separate databases per domain:* would break the single-transaction commit for workspace state and its outbox. Separation by schema and role meets NFR-22 for the pilot.

**Consequences.**
- Easier: one transactional store for state, events, jobs and audit; grants and row-level security enforce separation even if application code is wrong.
- Harder: role and grant design must be maintained with every migration; `SECURITY DEFINER` functions need review like code.
- Must now: a migration test that asserts each role's grants (a role cannot read a schema it has no business in).

**Verification.** NFR-22 test (the research worker's role reading `core` or `research_identity` is denied); NFR-08 test (no role can `SELECT` a private condition value except through the owner function); restore drill (ADR-021).

**Rollback.** PostgreSQL is portable; moving off RDS needs a dump and restore and new connection configuration. Changing engine is not considered.
