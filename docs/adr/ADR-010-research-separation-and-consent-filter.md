# ADR-010: Research runs behind a consent filter, in separate processes, schemas, buckets and keys

Status: Accepted    Date: 2026-11-30
Owner: Tech lead · Decided by the tech lead (Stage 2a)

**Context.** The PRD's *Separation of duties*: the consumer app owns activity and workspace state; a consent filter produces a study-specific evidence stream; analytics owns queries; model workers interpret bounded evidence; reviewers approve. Separate service identities, storage access and audit logs (NFR-22). A missing research service must not prevent an outing (NFR-14). Consent enforcement fails closed (NFR-10). Declining research keeps the full social experience and keeps the person's records out of research (R-88). The research service reads only pseudonymised, consent-scoped snapshots and cannot update plans, message members, read private chats, browse profiles, publish, alter allocation or change prices (R-106). Withdrawal propagates to every store (R-89, R-104). Raw research files are deleted 30 days after verified extraction (NFR-11).

**Decision.**
- **Processes:** `consent-filter`, `research-api` and `research-worker` are separate deployments of the Python codebase with their own IAM and database roles (ADR-001, ADR-003).
- **One way in:** the consent filter is the only writer of product-derived evidence into `research.evidence`. It consumes product events from the outbox, checks each person's research consent and its scope, maps user IDs to study pseudonyms through `research_identity.pseudonym_map` (readable only by the filter), and writes pseudonymous evidence. Interview notes and founder intervention logs enter through `research-api` intake, which applies the same consent check (R-97).
- **Fail closed:** if consent state cannot be read or evaluated, the filter stops ingesting, records the gap and raises an alert. Nothing is ingested on a guess (NFR-10).
- **No path back:** research roles have no grants on `core`, `private` or `research_identity`. The research agent's tool gateway (ADR-016) has no tools that write plans, send messages or change allocation; the database grants make those calls impossible even if the gateway is wrong (R-106).
- **Storage:** raw research files live in their own S3 bucket with its own KMS key, readable only by the research-lead and reviewer roles through `research-api`. A lifecycle job deletes each file 30 days after its extraction is verified and records the deletion (NFR-11).
- **Audit:** research actions write to `ops.audit_event` with `domain = research` and are exported to a separate log group.
- **Withdrawal:** a withdrawal creates a checklist task covering source files, excerpts, search indexes, pending jobs, briefs and expiring backups (R-89). Evidence is hidden from readers in the same transaction (R-104); each store is then completed and checked off.
- **Independence from outings:** the consumer app never calls research services synchronously. If research is down, outings proceed and the filter catches up from the outbox later.
- **Discovery (Q-27):** discovery runs on manual forms. Their records enter through the same intake once the pipeline exists.

**Alternatives.**
- *A separate database for research:* stronger isolation, but a second database to run and back up, and cross-database event delivery. Schemas, roles and keys meet NFR-22 for the pilot. Revisit for a larger study.
- *Research reading product tables through views:* simpler, but makes consent a query filter rather than a gate, and a mistake leaks directly. Rejected.

**Consequences.**
- Easier: consent is enforced at one choke point; research access is provably limited by grants.
- Harder: the filter must handle redelivery, late consent changes and withdrawal, and must be tested adversarially.
- Must now: the research acceptance fixtures (PRD *Research acceptance*) become eval and integration tests: duplicate case, contradiction, missing dates, founder-assisted outing, withdrawn source, instruction embedded in an excerpt.

**Verification.** NFR-10: consent store unavailable → nothing ingested, alert fires. R-88: a member who declined research has no evidence rows and the brief shows the coverage limit. NFR-22: research roles denied on `core` and `research_identity`. R-106: research agent asking to write a revision is denied before any effect.

**Rollback.** Moving research to its own database later is a data copy plus connection change; the filter's output contract stays the same.
