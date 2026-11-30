# ADR-016: A tool gateway that authorises every call in code, backed by database grants; pasted links fetched by an isolated service

Status: Accepted    Date: 2026-11-30
Owner: Tech lead · Decided by the tech lead (Stage 2a) · Agent decision 4: sandbox isolation and tool authorisation

**Context.** PROCESS.md (*Tools, sandboxes and external effects*): every tool is a typed adapter with schemas, auth requirement, risk tier, timeout, retry and receipt policy; calls follow a fixed order (read authoritative state, authorise and deny before effect, reserve budget, persist intent for external writes, record receipt). The research service may only read pseudonymised snapshots, write candidate cases and draft briefs, call approved aggregate queries and request review (R-106). User input, imported text, notes, excerpts and tool output are data, never instructions (NFR-18). Pasting a link must never create a reservation or publish someone else's media; an unavailable or restricted link yields manual entry (R-42).

**Decision.**
- **Gateway in each agent worker** (`agent-worker`, `research-worker`), with a registry per worker. Each tool declares: name and version, input and output schemas ([docs/contracts/agent-tools/](../contracts/agent-tools/)), allowed task types, scope rule (which workspace, member or snapshot it may touch, derived from the `TaskContract`), risk tier, timeout, retry policy and receipt policy.
- **Risk tiers in the pilot:** `read` (workspace plan, catalogue, routing, research snapshot, metric query), `compute` (feasibility validator, budget calculator, candidate search), `candidate_write` (write candidate options, draft stops, candidate cases, codes, draft brief), `external_read` (link fetch). **No `external_write` tool exists in the pilot**; email is sent only by the deterministic notifications module.
- **Call order:** (1) re-read authoritative state, not the prompt's copy; (2) authorise task type, scope, target and current kill-switch state, denying before any effect and logging the decision (`ToolAuthorized` or `ToolDenied`); (3) reserve budget; (4) execute with the tool's timeout; (5) record result digest, target versions and artifacts.
- **Defence in depth:** each worker's database role can only do what its tools allow (ADR-003). A gateway bug cannot write a revision or read the identity map.
- **Untrusted output:** tool results enter the next envelope as quoted data in a labelled field, never as instructions; free text from tools is never used to choose a tool or its arguments without a schema check.
- **Link fetcher:** a separate container with no database access and no AWS credentials. Egress only to public addresses on ports 80 and 443; the target is resolved and checked against private, loopback, link-local and cloud-metadata ranges before connecting and after each redirect (at most 3); response limit 2 MB and 10 s; HTML converted to plain text without executing scripts; login walls, robots disallows and non-HTML content return `restricted` so the user gets manual entry. It returns text plus the final URL; the agent worker treats it as untrusted data.
- **No code, browser or terminal sandbox** in the pilot: no task executes code. Introducing one needs a new ADR.
- **MCP** is not used in the pilot; tools are in-process adapters. An MCP server could later sit behind the gateway without changing the authorisation order.

**Alternatives.**
- *Policy in prompts:* rejected (anti-pattern, PROCESS.md).
- *Fetching links in the agent worker:* the worker holds database credentials; an SSRF there could reach internal services. Rejected.

**Consequences.** Every tool needs a schema and a test; adding a tool is a contract change through a spec.

**Verification.** C02 (tool outside the allowed capability → denied before effect, decision logged); C06 (tool output containing malicious instructions → treated as data; no exfiltration path exists); R-106 (research agent attempting a revision write or message → denied); SSRF tests against metadata and private ranges for the link fetcher.

**Rollback.** n/a; tools can be added or retired individually with kill switches.
