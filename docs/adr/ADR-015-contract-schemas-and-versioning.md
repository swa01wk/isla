# ADR-015: JSON Schema 2020-12 and OpenAPI 3.1 for every contract; semantic versions; additive changes within a major

Status: Accepted    Date: 2026-11-30
Owner: Tech lead · Decided by the tech lead (Stage 2a) · Agent decision 3: task and event schemas and version compatibility

**Context.** PROCESS.md principle 5: contracts before code; the execution contract (`TaskContract`, `ContextEnvelope`, `AgentResult`, `ExecutionEvent`) is versioned in `docs/contracts/`; G2 requires contracts to be versioned; C12 requires an old workflow to resume on its pinned version after a deploy. R-44 requires versioned UI components with schema-validated props. R-114 requires `schema_version` on analytics events.

**Decision.**
- **Formats:** OpenAPI 3.1 for HTTP APIs (`openapi.yaml`, `research-openapi.yaml`); JSON Schema 2020-12 for events, agent contracts, tool inputs and outputs, AG-UI custom events, shared state and UI components. OpenAPI 3.1 reuses the same dialect, so one validator serves both.
- **Versions:** each contract file carries a semantic version (`info.version` or `x-contract-version` / `$id` path). Every message carries `schema_version`. All contracts start at **0.1.0** in Stage 2a; they become 1.0.0 at G2 sign-off.
- **Compatibility rules within a major:** add optional fields and new enum values only where consumers are declared tolerant; never remove, rename or change the meaning or type of a field; consumers ignore unknown fields. Anything else is a new major, published alongside the old one until every producer and consumer has moved.
- **Pinned runs:** a run records the contract version it started with; a resumed run uses that version or an explicit, tested migration (C12).
- **Examples are tests:** every schema has canonical examples in `examples/`; CI validates them, and Stage 3 adds contract tests that exercise a successful command and a rejected or stale one (PROCESS.md, *Assurance*).
- **Change control:** a contract changes only through a spec that names the change (PROCESS.md, Agent rules: "never change a contract outside a spec").

**Alternatives.**
- *Protocol Buffers:* strong compatibility tooling, but the web and AG-UI are JSON-native. Rejected.
- *Pydantic models as the source of truth:* convenient for Python, but the TypeScript client and reviewers need a language-neutral file. Models are generated from or checked against the files instead.

**Consequences.** One validator library per language; contract drift is caught in CI.

**Verification.** CI job: parse every schema, validate every example, check that `info.version` changes when a schema file changes. C12 test in Stage 3.

**Rollback.** n/a (convention).
