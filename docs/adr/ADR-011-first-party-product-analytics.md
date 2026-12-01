# ADR-011: First-party product analytics: events from authoritative triggers through the outbox into PostgreSQL

Status: Accepted    Date: 2026-11-30
Owner: Tech lead · Decided by the tech lead (Stage 2a)

**Context.** Every analytics event has the PRD's envelope and reuses its event ID on retry (R-114). Pilot event families are emitted only at authoritative triggers; a model invocation is never a conversion; previews, test traffic and bots are excluded (R-115). Correction exposure is recorded only in a consented group context when both routes are visible (R-116). Attribution without fingerprinting; unknown when cookies are unavailable (R-117). Metric calendar in Asia/Kolkata with restatement (R-118). Small-cohort suppression (R-119). Private values never enter analytics (NFR-08); no covert tracking or fingerprinting (NFR-12). Analytics owns the queries (*Separation of duties*).

**Decision.**
- **No third-party analytics SDK** in the web app.
- **Server-authoritative events:** domain services emit analytics events in the same transaction as the fact they describe (via the outbox), for example `try_started` when the workspace commits and `revision_approved` when the agreed revision commits.
- **Render-confirmed events** (`experience_viewed`, `proposal_presented`, `correction_options_seen`) come from a client beacon (`POST /v1/client-events`) that the server validates against state: the viewer may see that object, the referenced version or proposal exists, and for `correction_options_seen` both routes were in the response. Author previews and staff test accounts are flagged and excluded (R-115).
- **Attribution:** one first-party cookie records the first-touch channel and initiating link when cookies are allowed; otherwise the source is `unknown` (R-117). No fingerprinting.
- **Storage:** the `worker` projects events into `analytics.event` (separate schema and grants). KPI and metric queries are versioned SQL in `research-api`'s `metrics` module and run over a snapshot (R-101), with suppression applied in the view layer (R-119; thresholds in [ADR-029](ADR-029-creator-evidence-and-small-cohort-suppression.md), Q-21).
- **Schema:** [docs/contracts/events/analytics-event.schema.json](../contracts/events/analytics-event.schema.json).

**Alternatives.**
- *PostHog, Mixpanel, GA4:* client-side SDKs and a third-party processor outside India; hard to guarantee R-115's authoritative triggers and NFR-12. Rejected.
- *A separate warehouse:* unnecessary at pilot volume.

**Consequences.**
- Easier: one consistent source of truth for KPIs; exactly-once counting by event ID.
- Harder: no ready-made product dashboards; KPI views are built by us (Stage 3 specs).
- Must now: a privacy test that scans analytics events for seeded private values (NFR-08).

**Verification.** R-114 (retried event counted once; no private ceiling in any event); R-115 (author preview emits no `experience_viewed`; a generated but unrendered proposal emits no `proposal_presented`); R-117 (cookies blocked → `unknown`).

**Rollback.** Events are schema-versioned JSON; exporting them to a third-party tool later is additive and needs a SECURITY.md review.
