# ADR-021: Operations baseline: kill switches, retention by data class, availability and recovery targets, restore drills

Status: Accepted (2a baseline; detail completed in SECURITY.md and OBSERVABILITY.md in Stage 2b)    Date: 2026-11-30
Owner: Tech lead · Decided by the tech lead (Stage 2a) · Agent decision 10: operational security, retention, SLOs and disaster recovery

**Context.** Availability 99.0% monthly, RPO 24 h, RTO 4 h (NFR-15, NFR-16, A-17). Retention: raw research files 30 days after verified extraction; pseudonymous case evidence at most 90 days after study close (NFR-11, A-28). Operators can disable affected public links and suspend an implicated job, keep minimal audit evidence and verify remediation before reopening (R-82). PROCESS.md (*Operate and support*): kill switches per agent task and per tool, credential revocation, audit export; restore with dispatch paused and reconcile leases, timers, outbox and receipts before enabling workers; rehearse restoring a backup that predates an externally committed action.

**Decision.**
- **Kill switches** in `ops.kill_switch`, checked at run admission, before every tool call and before every job dispatch: per agent task type, per tool, per public link or experience, per job kind. Turning one on is audited; turning it off requires a recorded remediation check (R-82).
- **Retention by data class** (values not set by the PRD are proposed in SECURITY.md, Stage 2b, for client legal review under Q-37):

| Data class | Retention |
|---|---|
| Raw research files | 30 days after verified extraction (NFR-11) |
| Pseudonymous research evidence | ≤ 90 days after study close, unless withdrawn sooner (NFR-11) |
| Agent traces, checkpoints, model and tool call records | Redacted at write; retention proposed in SECURITY.md |
| Private conditions and notes | Deleted when the member leaves or the workspace is deleted, otherwise with the workspace |
| Audit events | Non-identifying facts kept after erasure where permitted (R-89) |

- **Availability and recovery:** two tasks each for `web` and `api` behind the ALB; single-AZ RDS with point-in-time recovery and daily snapshots copied to ap-south-2. Restore runbook: restore to a new instance, keep all workers paused, reconcile `ops.job` leases, `ops.outbox` and notification receipts (any send with intent but no receipt stays `unknown`), then enable workers.
- **Drills:** a restore drill before the pilot goes live and once during the pilot, including a backup that predates a sent email; measured RPO and RTO recorded against A-17 in RUNBOOK.md.
- **Secrets:** AWS Secrets Manager; no long-lived keys in containers; database access by IAM authentication; tokens stored hashed.
- **SLOs and alerts:** per key journey, including time to first event for agent runs, in OBSERVABILITY.md (Stage 2b).

**Alternatives.** Multi-AZ database from day one: not needed for 99.0% and doubles database cost; revisit for a larger cohort.

**Consequences.** Operators have a switch for every agent capability; restore is a rehearsed procedure, not an improvisation.

**Verification.** Kill-switch tests per task and tool; restore drill measurements; C04 after restore (an email with intent but no receipt is not resent).

**Rollback.** n/a.
