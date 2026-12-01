# ADR-007: Venue data: an operator-curated catalogue, self-hosted OSRM on OpenStreetMap, and Google Maps URLs for outbound links

Status: Accepted; amended by [ADR-026](ADR-026-maps-leaflet-osm-now-google-later.md) on 2026-12-01 (map display; planned Google Maps switch)    Date: 2026-11-30
Owner: Tech lead · **Approved by the product owner on 2026-11-30** (Stage 2a thread; Q-08)

**Context.** Proposals must be grounded: every place is a resolved entity with source and retrieval time, and one place ID is used across comparison, itinerary and map link (R-39). Feasibility is validated in code against opening windows, visit duration and route time (R-34); unknown hours or costs stay visible and make an option provisional (R-35); a failed route lookup shows the segment as unverified (R-43). Each stop has an external map link (R-43). Provider terms and venue data rights are enforced and unavailable data is labelled (NFR-30). External venue providers receive only coarse queries (NFR-08; PRD *Separation of duties*). Approved revisions keep their route minutes in history (R-53, R-57). The accepted answer A-08: an operator-curated, verified Indiranagar catalogue plus a maps provider for travel time and outbound links. Google Maps Platform restricts caching of most Routes API content, and Mapbox terms prohibit caching or storing results without a separate agreement, so neither can supply minutes we store in a revision.

**Decision.**
- **Catalogue** (`catalogue` module, `core.venue*` tables): each venue has a stable place ID, name, locality, coarse area, coordinates, category and character tags, price band per person, opening hours by weekday with validity dates, accessibility facts where known (otherwise *unknown*), status (open, closed, unknown) and one or more **source records** (operator visit, creator report, venue website, OpenStreetMap) with retrieval time and a rights flag. Pilot operators curate it through the ops console. A source without confirmed rights is never used in production (NFR-30).
- **Routing:** self-hosted **OSRM** (`routing` container) on an OpenStreetMap extract for Bengaluru, with `foot` and `car` profiles. OSM data is under ODbL: we may store the computed minutes in revisions, with "© OpenStreetMap contributors" attribution wherever route times show. Car times have no live traffic, so they are multiplied by a configurable congestion factor plus a fixed buffer and labelled as estimates. The extract is refreshed monthly; its date is the routing source's freshness.
- **Failure:** when OSRM is unavailable or returns no route, the segment is stored as *unverified*, the option is provisional, and the last approved revision is untouched (R-43, NFR-03).
- **Outbound map links:** Google Maps URLs built from our own coordinates and venue name (`https://www.google.com/maps/search/?api=1&query=<lat>,<lng>`). No API key, nothing fetched from Google, nothing stored from Google.
- **No external venue provider is queried** in the pilot, so no private value can reach one. The routing engine runs inside our network and receives only coordinates.

**Alternatives.**
- *Google Routes API:* traffic-aware, but its results cannot be stored, so revisions would keep only place IDs and recompute minutes on view, and history could change after approval. Rejected.
- *Mapbox Matrix API:* storage prohibited without a commercial agreement; served from the US. Rejected.
- *Valhalla or GraphHopper on OSM:* comparable. OSRM is simpler to run for two fixed profiles; revisit if multimodal transit is needed (travel MVP, X-01).
- *Places data from a commercial provider:* storage restrictions and rights questions for a catalogue we must keep as history; the pilot's area is small enough to curate.

**Consequences.**
- Easier: full rights to store route minutes; no per-call cost; no private value leaves our network for routing.
- Harder: no live traffic; catalogue curation is operator work (an editorial task before launch, owned by pilot operations); the OSM extract needs a refresh job.
- Must now: an ops console for venue curation (part of `catalogue`); attribution on route displays; the congestion factor and buffer recorded as configuration with their source.

**Verification.** R-34 examples (17:00 close, 16:40 arrival, 60-minute visit → blocked, 40-minute shortfall); R-43 failed lookup → unverified segment; R-39 same place ID in card, item and map link; NFR-29 "map-provider failure" release check.

**Rollback.** The `routing` module exposes `estimate_segments(stops, mode)`; a commercial provider can replace OSRM behind it. Stored minutes keep their source label, so history stays truthful across a switch.
