# Changelog

All notable changes are recorded here, generated from Conventional Commits. Versions follow Semantic Versioning.

## [Unreleased]

### Documentation
- Stage 2a design: ARCHITECTURE.md (C4 1–3, data model, write path, NFR quality scenarios, R-xx → component table), AGENT_ARCHITECTURE.md, ADR-001–ADR-021, and contracts 0.1.0 (OpenAPI for `api` and `research-api`, domain, execution and analytics event schemas, agent task, envelope, result and tool schemas, AG-UI contract, PostgreSQL DDL draft) with validation scripts.
- Stage 2a amendments: ADR-024 (local-first MVP, AWS target), ADR-025 (GPT-6 Luna through the OpenAI API), ADR-026 (Leaflet and OpenStreetMap now, Google Maps planned); ADR-022 caps recomputed; contracts 0.1.1 add `google_place_id`; RUNBOOK setup replanned by phase.
- Stage 2a gaps closed: ADR-022 (cost caps), ADR-023 (Terraform); model IDs, AG-UI fields, retention and SLOs pinned; OpenAPI validated against the official 3.1 schema; DB draft adds private-condition write functions, RLS and indexes; RUNBOOK pre-pilot setup checklist and catalogue intake template.
- Stage 2c screens v1: design tokens (`docs/design/tokens.md`, WCAG 2.2 AA contrast check) and the Claude Design canvas (journey map, what it solves, eight journey pages, 47 screens with notes), in client review; canvas generator in `docs/design/canvas-v1/`.
- CR-01 applied (chat space, Companion conversation, memory map): REQUIREMENTS v1.1 (R-137–R-155, NFR-31–NFR-32, J-11, US-21–US-27, AS-09–AS-12, D-06, KPI-15, F-23–F-25; 12 items changed), Q-38–Q-51, ADR-036 (messaging on our stack), ADR-037 (memory map; supersedes ADR-017 in part), ten ADRs amended; architecture, agent, security, observability, privacy notice and UI design updated (S-48–S-52); contracts 0.2.0 (22 operations, 15 domain and 6 analytics events, chat AG-UI events and components, three task types, chat and memory tables with 36 new DB checks).
- CR-01 screens on the canvas: S-48 Group chat, S-49 Companion private chat, S-50 Plan an outing, S-51 Report a message, S-52 What Isla remembers (mobile and desktop, with key states); S-10, S-15, S-16, S-18, S-22, S-28, S-30–S-35 revised (Chat tab, Ask Isla privately, memory chips, chat on the day, reported messages, chat kill switches); J-02, J-03, J-05, J-09 pages updated and J-11 added; five chat contrast pairs added to tokens.md (no colour changed).
- Journey sync audit: `docs/design/check_canvas_sync.py`; J-04.b2 and J-04.b3 step rows; canvas fixes (broken My plans link, a private-condition leak in the S-16 run text, chat timeline order, S-50 draft matching S-29, **Plan an outing** on Explore, mobile More menu, frames in step order).
