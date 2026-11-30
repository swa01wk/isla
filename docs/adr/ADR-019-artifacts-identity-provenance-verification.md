# ADR-019: Immutable, hashed artifacts with provenance; separate service identities; verifiers the agent cannot change

Status: Accepted    Date: 2026-11-30
Owner: Tech lead · Decided by the tech lead (Stage 2a) · Agent decision 8: artifacts, identity, provenance and trusted verification

**Context.** Every place in a proposal carries its source and retrieval time (R-39). No agent approves its own work (R-108). A claim cannot be approved until its citations resolve to permitted evidence (R-103). The reproducibility record stores study, query, codebook, model and prompt versions, snapshot, run ID, retry lineage, cost and review status; deleted sensitive text is never restored (R-105). Every consequential action records actor, time, reason, before and after (NFR-21). PROCESS.md: evidence lifecycle with producer, input versions, digest, classification and readers; a verifier is independent; C13 and C14.

**Decision.**
- **Artifact store:** `agent.artifact` holds metadata for every agent output and evidence object: kind, SHA-256 content hash, producer (run, attempt, skill version), input versions, classification (`public`, `workspace`, `private_member`, `research_pseudonymous`), permitted readers, `supersedes_id` and expiry. Payloads up to 256 KB are stored as JSON in the row; larger ones in the `artifacts` S3 bucket under their hash. Artifacts are immutable; a replacement is a new artifact linked to its predecessor.
- **Promotion:** artifacts are candidates until the control plane accepts them (ADR-013). Accepted options copy their hash into `proposal_option.content_hash`, which approvals bind to (ADR-008).
- **Identities:** each process has its own IAM role and database role (ADR-001, ADR-003). Agent runs act under the worker's service identity plus the run's `TaskContract` scope; they never act as a user. Review and approval records require a human actor: the `research.review` and `core.response` tables reject service identities by constraint.
- **Trusted verifiers:**
  - The **feasibility validator and budget calculator** are deterministic code in `planning`, versioned with the build. Agents can call them but cannot change them; their version is recorded with each result.
  - **Research acceptance:** the codebook and the eval regression fixtures are writable only by the research lead role; the research agent's role has no write grant on them (C13 applies to the research agent).
  - **Excerpt integrity:** a quoted excerpt is a reference (evidence ID plus offsets), resolved from stored evidence at display time; the agent never writes quotation text (R-100, NFR-20).
- **Build provenance:** the CI pipeline records the image digest with the eval and test verdict; deployment promotes only a digest that was verified (C14). Detail in TEST_STRATEGY.md (Stage 3).
- **Deletion:** withdrawal and retention delete payloads and excerpts; metadata keeps only non-identifying audit facts (R-89, R-105).

**Alternatives.** *Storing artifacts only in S3:* weaker querying and transactional linkage. *Content-addressed store without metadata rows:* loses provenance queries. Both rejected.

**Consequences.** Every agent output is traceable to its inputs and producer; storage grows with runs, bounded by retention (ADR-021).

**Verification.** C05 (approval bound to an old content hash → invalid); C13 (research agent writing the codebook or fixtures → denied, release blocked); C14 (deployed digest differs from verified digest → blocked); R-108 (agent identity attempting approval → denied).

**Rollback.** n/a.
