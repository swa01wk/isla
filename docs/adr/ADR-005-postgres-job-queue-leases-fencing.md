# ADR-005: Background work on a PostgreSQL job queue with leases, fencing tokens and receipt reconciliation

Status: Accepted    Date: 2026-11-30
Owner: Tech lead · Decided by the tech lead (Stage 2a) · Agent decision 5: scheduler, leases, fencing and reconciliation

**Context.** The PRD needs one worker system for uploads, reminders, outcome prompting and recalculation, with separate budgets for interactive and scheduled work (*Service architecture*, Background work). Requirements: commands, jobs and notifications are idempotent; a replayed event has no second effect; a delayed job revalidates membership (NFR-07); at most one outcome reminder (R-67); background proposal work shows progress, a timeout and a retry (NFR-03); agent runs resume after a worker crash without repeating an effect (PROCESS.md, Leases and fencing).

**Decision.**
- **Queue:** an `ops.job` table claimed with `SELECT … FOR UPDATE SKIP LOCKED`. A claim sets an attempt ID, a renewable lease (`lease_expires_at`) and a monotonically increasing **fencing token** from a sequence. Workers renew while working. A commit checks the token (`WHERE fencing_token = :mine`); a stale worker's commit affects zero rows and is discarded.
- **Queues and budgets:** `interactive` (proposal and extraction runs, acceptance), `scheduled` (outcome prompts, reminders, expiries, retention), `research` (research runs, snapshots) and `notify` (email). Each has its own concurrency limit, so scheduled work never starves interactive work.
- **Outbox relay:** the `worker` reads `ops.outbox` in order and hands each event to its consumers; each consumer records `(consumer, event_id)` in `ops.consumer_offset` in the same transaction as its effect, so redelivery is a no-op.
- **Dedupe keys:** a job carries a unique `dedupe_key` built from operation and revision (for example `outcome_prompt:{workspace}:{member}:{revision}`), so a second trigger cannot enqueue a second job.
- **Revalidation:** every job re-reads authoritative state when it runs: membership, workspace status, consent and quiet hours. A job for a removed member does nothing.
- **Retries:** by failure class (AGENT_ARCHITECTURE.md, failure classes). Transient failures back off with a bounded count; policy denials and budget exhaustion never retry.
- **External effects:** the pilot's only external write is email through SES (ADR-009). The send records intent and a stable action key before dispatch and stores the SES message ID as the receipt. A send that times out without a receipt is marked **unknown** and is not retried automatically, because SES cannot deduplicate by our key; it is shown to the pilot operator. This keeps R-67's single reminder true.
- **Timers:** scheduled jobs (`run_after`) model waits for people: outcome prompt at the end of the agreed window (R-64, Q-12), reminder 24 h later outside quiet hours (A-30), proposal and action-grant expiry.

**Alternatives.**
- *Temporal:* strong durable execution, but a cluster to run or a paid cloud, and more than the pilot needs. Revisit if workflows grow long multi-step sagas.
- *Celery or Dramatiq with Redis or SQS:* adds a broker outside the database transaction and has no native fencing.
- *procrastinate (PostgreSQL-native Python queue):* close fit, but fencing tokens and per-queue budgets would be bolted on. Our thin layer is small and owns these semantics.

**Consequences.**
- Easier: jobs, outbox and state share one transaction; no second store to back up or reconcile.
- Harder: we own queue code and must load-test claim throughput (pilot volume is low).
- Must now: implement conformance C01 (duplicate transition), C03 (two dependencies complete at once), C04 (worker dies after an external write) in M0.

**Verification.** C03: two jobs completing together dispatch the dependent job once. C04: kill a worker after the SES call returns but before commit; the next attempt finds the recorded intent and receipt and does not send again. A stale worker's late commit is rejected by the fencing check.

**Rollback.** Job producers and consumers use a small interface (`enqueue`, `claim`, `complete`, `fail`); swapping to Temporal or SQS replaces that layer only.
