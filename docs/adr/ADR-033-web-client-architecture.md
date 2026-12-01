# ADR-033: Web client: generated API client, one stream client, registry validated against the contract, a small service worker, shadcn/ui on Radix

Status: Accepted; amended 2026-12-02 by CR-01 (chat views)    Date: 2026-12-01
Owner: Tech lead · Decided by the tech lead (Stage 2b)

**Context.** ADR-004 makes the workspace a client app over the API and SSE streams, with server-rendered public pages and a service worker for a read-only cached plan (R-61). ADR-008 fixes the streams and AG-UI vocabulary; ADR-026 puts maps behind `MapView`. The UI must render only registry components with schema-validated props and fall back to readable facts (R-44); it must rebuild run and workspace state after a reconnect (C10); no edit may be queued offline (R-61); every control works by keyboard (NFR-13, ADR-027); copy is English (NFR-26) and money is INR (Q-14). UI_DESIGN.md (Stage 2b) needs these choices to describe states consistently.

**Decision.**
- **API access:** a TypeScript client generated from `docs/contracts/openapi.yaml` (types plus a thin fetch wrapper). Server state is held in TanStack Query; every command sends an `Idempotency-Key` and, for workspace changes, `If-Match: "rev-<n>"`. A `409 stale_revision` always routes to the same "the plan changed" screen state (R-54).
- **One stream client** (`web.stream_client`) for both streams: native `EventSource` with `Last-Event-ID` resume, a sequence check that drops duplicates, a reducer that applies `STATE_SNAPSHOT` and JSON Patch `STATE_DELTA` to a typed store, and handlers for the `isla.*` custom events. It closes on `isla.access.ended`. The AG-UI event types come from `@ag-ui/core`; Isla's own schemas from `docs/contracts/agui/`.
- **Registry validation in the browser:** `UiPayload` and component props are validated with Ajv against `docs/contracts/agui/components.schema.json` (the same JSON Schema the server uses). Invalid or unknown components render `Fallback` and no actions.
- **Commands never ride on events.** Actions in a rendered payload call `POST /v1/actions/{id}/execute`; responses go to the REST API.
- **Service worker:** a small hand-written worker, not a framework plugin, so its rules stay visible: it caches the app shell, the last day-view response per workspace (with its revision and fetch time) and nothing else. It never caches map tiles (ADR-026), API mutations or other members' data, and it never queues a request. A cached plan is cleared when the member leaves, is removed, or signs out.
- **Components:** shadcn/ui (copied into the repo) on Radix primitives, styled with Tailwind using `docs/design/tokens.md`. Radix supplies focus management and ARIA patterns for dialogs, menus and radio groups.
- **Maps:** `MapView` wraps Leaflet through react-leaflet, loaded only on the client and only when the map tab is opened, so it never delays the text route (R-43, NFR-01).
- **Copy and formatting:** one English message catalogue (keys per screen); `Intl` with locale `en-IN` and time zone `Asia/Kolkata`, so ₹1,00,000 uses Indian digit grouping; money strings come from the server already rounded (ADR-012) and are never recomputed in the browser.

**Alternatives.**
- *WebSocket or a third-party realtime client:* rejected in ADR-008.
- *Next.js server actions for commands:* would split the command path between the API and the web server and bypass the contract tests. Rejected; the web server only renders.
- *A PWA plugin (Serwist and similar):* more caching by default than R-61 allows. Rejected for the pilot.
- *Zod schemas hand-written for the registry:* a second source of truth. Rejected in favour of validating against the contract file.

**Consequences.** The web app depends on the contract files at build time; a contract change regenerates the client and re-runs the recorded streams.

**Verification.** C10 (reconnect converges); R-44 (invalid payload → Fallback, no action); R-61 (offline view read-only, no request queued, no tile URLs in the cache: ADR-026's check); NFR-13 via ADR-027's axe runs.

**Rollback.** Each part sits behind a small module (`api`, `stream_client`, `registry`, `sw`, `MapView`) and can be replaced alone.

**Amendment, 2026-12-02 (CR-01, applied with [ADR-036](ADR-036-messaging-on-our-stack.md) and [ADR-037](ADR-037-companion-memory-map.md)).**
- **Chat views** (S-48 group chat, S-49 private Companion chat, S-50 solo start): a virtualised message list (TanStack Virtual) that keeps place when history pages in; the one stream client gains the conversation stream (ADR-008, amended) with the same cursor, snapshot and duplicate rules; optimistic send shows "Sending…" with the client message ID as the `Idempotency-Key`, then the server's `seq` orders it; a failed send stays in the composer with Retry, never re-sent automatically.
- **Rendering:** message text is plain text escaped by React; URLs are linkified with `rel="noopener noreferrer nofollow"`; no link previews; plan cards and Companion components render only from the registry (R-44). @mentions use an accessible combobox (Radix), keyboard-operable (ADR-027).
- **Offline (R-61, S-22):** the service worker now also caches the last 50 messages of the **group** chat for plans the member has opened, read-only, with the time of the last refresh. It never caches a private Companion chat or memory, never queues a message, and clears chat caches with the plan (leave, removal, sign-out).
- **Memory surfaces:** memory chips on cited entries, the save prompt and S-52 use registry components (`MemoryChips`, `MemorySuggestion`); the confirm action is a server-issued grant like any other.
- Verification adds: offline chat is read-only and nothing is queued; the cache holds no private chat (R-61 test extended); C10 for the conversation stream.
