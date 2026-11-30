# ADR-004: Next.js web app, FastAPI backend and Python workers in one repository

Status: Accepted    Date: 2026-11-30
Owner: Tech lead · Decided by the tech lead (Stage 2a)

**Context.** The PRD proposes Next.js, React, TypeScript, Tailwind and shadcn/ui for the web, and FastAPI for identity, authorisation and the API (*Service architecture*). The public experience page must be usable within 3 s on a mid-range phone (NFR-01); ordinary actions acknowledge within 2 s (NFR-02); the client renders a typed component registry with keyboard navigation and deep links (R-44, NFR-13); a cached plan works read-only offline (R-61). Agent code is Python-friendly (Bedrock SDK, JSON Schema validation).

**Decision.**
- **Web:** Next.js (App Router) with React and TypeScript, Tailwind and shadcn/ui. Public experience pages and the collection are server-rendered with short CDN caching keyed by version, so a cold link renders without client data fetching. The workspace is a client app over the API and SSE streams. A service worker caches the last loaded plan for read-only offline use (R-61) and never queues edits.
- **API:** FastAPI on Python with Pydantic models. The OpenAPI files in `docs/contracts/` are the source of truth; contract tests in CI fail when the served schema drifts from them. The TypeScript client is generated from the same files.
- **Workers:** the same Python package, run as separate processes (ADR-001).
- **Data access:** SQLAlchemy 2 Core and ORM with Alembic migrations (ADR-003).
- **Exact versions** are pinned in TECH_STACK.md (Stage 2b).

**Alternatives.**
- *A single TypeScript stack (Next.js API routes or NestJS):* fewer languages, but weaker fit for the agent, research and data work, and it departs from the PRD's proposal without a reason.
- *A native mobile app:* the PRD launches as a mobile web link (*MVP decision*). Rejected.
- *A single-page app without server rendering:* would struggle to meet NFR-01 on a cold link. Rejected.

**Consequences.**
- Easier: contracts shared through generated clients; one language for backend, workers and agents.
- Harder: two toolchains (Node and Python). Docker and `make` hide this locally (PROCESS.md, CI/CD).
- Must now: the contract-drift test and client generation in M0.

**Verification.** NFR-01 Lighthouse run on the A-16 profile against a staging experience page; contract test comparing the served OpenAPI with `docs/contracts/openapi.yaml`.

**Rollback.** Moderate. Frontend and backend are separated by the HTTP contract, so either side can be replaced without touching the other.
