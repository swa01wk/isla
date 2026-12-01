# Changelog

All notable changes are recorded here, generated from Conventional Commits. Versions follow Semantic Versioning.

## [Unreleased]

### Documentation
- Stage 2a design: ARCHITECTURE.md (C4 1–3, data model, write path, NFR quality scenarios, R-xx → component table), AGENT_ARCHITECTURE.md, ADR-001–ADR-021, and contracts 0.1.0 (OpenAPI for `api` and `research-api`, domain, execution and analytics event schemas, agent task, envelope, result and tool schemas, AG-UI contract, PostgreSQL DDL draft) with validation scripts.
- Stage 2a amendments: ADR-024 (local-first MVP, AWS target), ADR-025 (GPT-6 Luna through the OpenAI API), ADR-026 (Leaflet and OpenStreetMap now, Google Maps planned); ADR-022 caps recomputed; contracts 0.1.1 add `google_place_id`; RUNBOOK setup replanned by phase.
- Stage 2a gaps closed: ADR-022 (cost caps), ADR-023 (Terraform); model IDs, AG-UI fields, retention and SLOs pinned; OpenAPI validated against the official 3.1 schema; DB draft adds private-condition write functions, RLS and indexes; RUNBOOK pre-pilot setup checklist and catalogue intake template.
- Stage 2c screens v1: design tokens (`docs/design/tokens.md`, WCAG 2.2 AA contrast check) and the Claude Design canvas (journey map, what it solves, eight journey pages, 47 screens with notes), in client review; canvas generator in `docs/design/canvas-v1/`.
