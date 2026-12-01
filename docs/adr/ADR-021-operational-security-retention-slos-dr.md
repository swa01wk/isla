# ADR-021: Operations baseline: kill switches, retention by data class, availability and recovery targets, restore drills

Status: Accepted; amended 2026-12-02 by CR-01 (chat and memory retention, chat SLOs, kill switches)    Date: 2026-11-30 (retention and SLO values set 2026-12-01)
Owner: Tech lead · Decided by the tech lead (Stage 2a) · Agent decision 10: operational security, retention, SLOs and disaster recovery

**Context.** Availability 99.0% monthly, RPO 24 h, RTO 4 h (NFR-15, NFR-16, A-17). Retention: raw research files 30 days after verified extraction; pseudonymous case evidence at most 90 days after study close (NFR-11, A-28). Operators can disable affected public links and suspend an implicated job, keep minimal audit evidence and verify remediation before reopening (R-82). PROCESS.md (*Operate and support*): kill switches per agent task and per tool, credential revocation, audit export; restore with dispatch paused and reconcile leases, timers, outbox and receipts before enabling workers; rehearse restoring a backup that predates an externally committed action.

**Decision.**
- **Kill switches** in `ops.kill_switch`, checked at run admission, before every tool call and before every job dispatch: per agent task type, per tool, per public link or experience, per job kind. Turning one on is audited; turning it off requires a recorded remediation check (R-82).
- **Retention by data class.** The PRD sets the research values (NFR-11, A-28). The others are pilot defaults set here on 2026-12-01 under DPDP storage limitation (A-37), for client legal review before enrollment (Q-37). SECURITY.md (Stage 2b) cites this table and does not restate it.

| Data class | Retention |
|---|---|
| Raw research files | 30 days after verified extraction (NFR-11) |
| Pseudonymous research evidence, cases, codes, claims, briefs, snapshots | ≤ 90 days after study close, unless withdrawn sooner (NFR-11) |
| Product analytics events (pseudonymous) | Until 90 days after study close; afterwards only aggregate KPI results |
| Agent checkpoints (redacted scratchpads) | 30 days after the run ends |
| Agent run, model-call and tool-call records (metadata, no content) | Product runs: 180 days. Research runs: with the study evidence they reproduce (R-105) |
| Agent artifacts | With the object they support: workspace class with the workspace; `private_member` class deleted when the condition is withdrawn or the member leaves; research class with research evidence |
| Private conditions, notes and private memory | Until the member leaves, or 90 days after the workspace closes, whichever comes first |
| Workspaces, plans, responses and attendance (product records) | While the account is in use; guest accounts with no activity for 12 months are deleted; erasure on request at any time (A-37) |
| Sessions, sign-in links, recovery links, idempotency records | Sessions 30 days after expiry; magic links 24 h after expiry; idempotency records 7 days; revoked recovery links 30 days |
| Logs and traces (redacted, NFR-09) | 30 days |
| Access and security logs (added 2026-12-01, Stage 2b): sign-ins, session and invite events, staff actions, authorisation denials and API request metadata (time, route template, status, actor pseudonym, workspace ID); no request or response bodies | 13 months, in a separate restricted log group. The DPDP Rules 2025 ask every Data Fiduciary to keep access and processing logs for at least one year (in force from 13 May 2027); SECURITY.md, *Personal data*, lists this for the legal review (A6) |
| Audit events | Study close + 12 months; after erasure only non-identifying facts remain (R-89) |
| Backups | Point-in-time recovery 7 days; daily snapshots 35 days, copied to ap-south-2. A withdrawal's "expiring backups" item completes when the last snapshot holding the data expires (R-89) |

- **Availability and recovery:** two tasks each for `web` and `api` behind the ALB; single-AZ RDS with point-in-time recovery and daily snapshots copied to ap-south-2. Restore runbook: restore to a new instance, keep all workers paused, reconcile `ops.job` leases, `ops.outbox` and notification receipts (any send with intent but no receipt stays `unknown`), then enable workers.
- **Drills:** a restore drill before the pilot goes live and once during the pilot, including a backup that predates a sent email; measured RPO and RTO recorded against A-17 in RUNBOOK.md.
- **Secrets:** AWS Secrets Manager; no long-lived keys in containers; database access by IAM authentication; tokens stored hashed.
- **SLOs per key journey.** Targets come from NFR-01–NFR-03, NFR-15 and the budgets in ADR-018 and ADR-022. Monthly error budget is 1% (A-17). OBSERVABILITY.md (Stage 2b) owns the signals, dashboards and alert rules that measure them.

| Journey | SLO |
|---|---|
| J-01 Publish and read | Public page available ≥ 99.0% monthly; main content usable ≤ 3 s at p75 on the A-16 profile; publish → page live ≤ 60 s at p95 |
| J-02 Fix the blocking stop | Command acknowledged ≤ 2 s at p95; proposal run's first AG-UI event ≤ 2 s at p95; run finished (accepted or blocked) ≤ 45 s at p95; ≥ 95% of runs end accepted or blocked rather than failed |
| J-03 On the day and after | Day view ≤ 2 s at p95 online; the cached plan opens offline whenever it was loaded before; outcome prompt sent ≤ 15 min after the scheduled end, outside quiet hours |
| J-04 Correction reaches another group | Published correction visible on the public routes ≤ 60 s at p95 |
| J-05 Plan the next one | Extraction run's first event ≤ 2 s and finish ≤ 60 s at p95 |
| J-08 Research review | Consent-filter lag ≤ 15 min at p95; metrics recomputed on the same snapshot are identical 100% of the time; brief drafted ≤ 24 h after the snapshot freezes |
| Platform | Outbox relay lag ≤ 10 s at p95; due notifications sent ≤ 5 min outside quiet hours; no `unknown` email unreviewed after 24 h |

**Alternatives.** Multi-AZ database from day one: not needed for 99.0% and doubles database cost; revisit for a larger cohort.

**Consequences.** Operators have a switch for every agent capability; restore is a rehearsed procedure, not an improvisation.

**Verification.** Kill-switch tests per task and tool; retention jobs tested with fixtures dated past each limit; restore drill measurements; C04 after restore (an email with intent but no receipt is not resent).

**Rollback.** n/a.

**Amendment, 2026-12-02 (CR-01, applied with [ADR-036](ADR-036-messaging-on-our-stack.md) and [ADR-037](ADR-037-companion-memory-map.md)).**
**Retention, added rows** (the table above is unchanged otherwise; "private memory" in its C3 row means R-69's private note and actual spend, not the memory map):

| Data class | Retention |
|---|---|
| Group messages, private Companion chats and their read state | While the plan is open and 90 days after it closes, then deleted (Q-41, R-147). Erasure at any time clears the person's message bodies, shown as "Message removed" |
| Message reports (snapshot of the reported message) | With the moderation case; the snapshot text is cleared 90 days after the case closes, keeping case ID, decision and times |
| Personal memory entries | Until deleted; deleted after 12 months without use (A-51, R-155); all deleted when memory consent is withdrawn or on erasure |
| Group memory entries | Until deleted; deleted after 12 months without activity in the group (A-51); an author's entries deleted when they leave the group (Q-50) or on erasure |
| Planning groups and group membership | While the group has an open plan or an entry; otherwise 12 months after its last plan closes |
| Memory suggestions (agent artifacts) | With the run's artifacts; never become entries without confirmation |

**Kill switches, added:** `chat_posting` (per workspace or global; reading continues), `memory` (contexts carry no entries, suggestions stop, nothing deleted), and the new Companion task types (`companion.reply_group`, `companion.reply_private`, `companion.suggest_memory`).

**SLOs, added:**

| Journey | SLO |
|---|---|
| Chat (J-02, J-03, J-11) | Message delivered to the other online members ≤ 2 s at p95 (NFR-31); reconnect converges with no lost or doubled message (100% in the nightly test); Companion reply: first run event ≤ 2 s and reply posted ≤ 20 s at p95 |
| J-11 Solo planning | Draft stops from the conversation: first event ≤ 2 s, finished ≤ 60 s at p95 (as J-05's extraction) |
| Platform | Chat digest sent within 15 min of 19:00 IST for 100% of due digests |

Verification adds: retention fixtures dated past each new limit; erasure of a member with messages and entries; restore drill includes chat tables.
