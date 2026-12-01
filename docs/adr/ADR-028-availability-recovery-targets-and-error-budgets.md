# ADR-028: Availability 99.0%, RPO 24 h, RTO 4 h; measured by request and probe SLIs; alerts on error-budget burn

Status: Accepted    Date: 2026-12-01
Owner: Tech lead · Decided by the tech lead (Stage 2b; Q-17)

**Context.** NFR-15 sets a pilot availability target and NFR-16 requires restore drills with recovery objectives, both "per A-17". Q-17 left the values to the tech lead; A-17 (99.0% monthly, RPO 24 h, RTO 4 h) was accepted at G1 and ADR-021 already plans for it (single-AZ RDS, two tasks for `web` and `api`, PITR, snapshots copied to ap-south-2). ADR-021 sets the SLO per key journey; it does not say how availability is measured or what happens when the budget is spent. PROCESS.md (*Observability*) asks for alerts on error-budget burn, not raw thresholds. The pilot has low traffic: eight groups, a few hundred requests on a busy day.

**Decision.**
- **Targets (A-17, now decided):** availability **99.0% per calendar month** (about 7 h 18 min of budget) for the public experience page and the workspace; **RPO 24 h**; **RTO 4 h**. They apply from Phase A. Phase L (local, ADR-024) has no availability target; restore steps are rehearsed there only to write the runbook.
- **What counts as available (SLI).** Two signals, and a minute counts as bad if either says so:
  1. **Request SLI:** the share of valid requests to the in-scope routes (public experience pages, `GET/POST /v1/workspaces/**`, the workspace stream) that return a non-5xx response within 10 s, measured at the load balancer. 4xx responses are valid and good (they are the client's or the role matrix's answer); 429 from our own rate limits is good.
  2. **Probe SLI:** an external probe every minute that loads a synthetic public guide and a synthetic workspace snapshot with a probe account. It covers quiet hours, when the request SLI has too few events to mean anything.
- **Recovery objectives** are met by ADR-021's design: point-in-time recovery (in practice a few minutes of loss) inside ap-south-1, and daily snapshots in ap-south-2 for a regional loss, which is what the 24 h RPO is sized for. RTO is measured in the restore drill from "decision to restore" to "workers enabled after reconciliation".
- **Error-budget alerts** use multi-window burn rates (OBSERVABILITY.md owns the rules): page at 14.4× burn over 1 h confirmed over 5 min, and at 6× over 6 h confirmed over 30 min; ticket at 1× over 3 days. Each request-SLI alert also needs at least 20 valid requests in its long window, so a single failed request at 3 a.m. does not page; the probe SLI covers that case.
- **Error-budget policy.** When more than half of a month's budget is spent, merges to `main` are limited to reliability fixes and the work already in review for the affected service until the burn rate is back under 1× for 24 h. The product owner can override with a dated note in STATUS.md. A month that ends over budget gets a postmortem (PROCESS.md, *Operate and support*).
- **Agent journeys** keep ADR-021's latency SLOs (first AG-UI event ≤ 2 s at p95; run finished ≤ 45 s or 60 s at p95). Their failures count against the workspace's error budget only when the API itself fails; a run that ends `blocked`, `budget_exhausted` or `provider_unavailable` with a degraded result is a designed outcome, tracked by its own SLO.

**Alternatives.**
- *99.5% or 99.9%:* would need Multi-AZ RDS and more tasks, roughly doubling database cost, for a pilot that has no such requirement. Rejected (ADR-003, ADR-021).
- *Probe-only availability:* simple, but misses errors real users hit between probes. Rejected as the only signal.
- *Request-only availability:* meaningless at night with near-zero traffic. Rejected as the only signal.

**Consequences.** One probe per minute and its account must exist in Phase A; the probe's synthetic data must be excluded from analytics (R-115, `excluded` flag). Alert rules live in code next to the dashboards (ADR-030).

**Verification.** A staging fault test that returns 5xx on the workspace route for 10 minutes fires the fast-burn page; the monthly availability report reproduces from load-balancer and probe data; restore drill measurements recorded against RPO and RTO in RUNBOOK.md (ADR-021).

**Rollback.** Targets and windows are configuration in the alert rules; changing the targets themselves needs product-owner agreement because NFR-15 and NFR-16 cite them.
