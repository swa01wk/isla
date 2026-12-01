# ADR-035: Self-host the OpenStreetMap basemap as a PMTiles file; never use the public OSM tile server

Status: Accepted    Date: 2026-12-01
Owner: Tech lead · **Decided by the tech lead on the product owner's delegation of 2026-12-01.** Implements the tile-source option ADR-026 left open ("a commercial or self-hosted OSM tile source set by `MAP_TILE_URL`"); the product owner's decision in ADR-026 (Leaflet and OpenStreetMap now, Google Maps planned) is unchanged.

**Context.** ADR-026 shows the map with Leaflet over the public OpenStreetMap tile server, which may block heavy use, is not for production traffic (RUNBOOK A7), and receives every viewer's IP address and the site's Referer when the map tab opens (SECURITY.md, AR-02). Google Maps (Phase G) waits on billing approval. The pilot's map covers one neighbourhood of Bengaluru; the map is optional and the text route comes first (R-43).

**Decision.**
- **Basemap:** a Protomaps basemap tileset (built from OpenStreetMap) clipped to the Bengaluru bounding box already used for routing (RUNBOOK L3), stored as one PMTiles file with the `pmtiles` CLI and refreshed with the monthly routing extract.
- **Hosting:** served from our own storage. Phase L: the SeaweedFS `media-public` bucket (ADR-031) through the web app's origin. Phase A: S3 behind CloudFront (ap-south-1), with HTTP range requests.
- **Rendering:** `MapView` uses Leaflet with `protomaps-leaflet` (vector tiles drawn to canvas, `flavor: light`, `lang: en`), which also supports Indic scripts for local names. The route line and markers stay Leaflet layers.
- **Attribution:** "© OpenStreetMap contributors" and Protomaps on every map, as ODbL requires.
- **The public OSM tile server is never called**, in any phase. `MAP_TILE_URL` points at our own PMTiles file.
- **Offline:** unchanged; the service worker still caches no map data, and offline shows the text plan (R-61, ADR-033).
- **Phase G** is unchanged: when Google billing is approved, `MapView` swaps to the Google Maps JavaScript API as a whole (ADR-026).

**Alternatives.**
- *A commercial OSM tile provider (MapTiler, Stadia, Thunderforest and others):* simple, but another processor that sees users' IP addresses, outside India, with plan limits and keys. Rejected.
- *Keep the public OSM tile server until Phase G:* against its policy for production and a third-party data flow we do not need. Rejected.
- *MapLibre GL instead of Leaflet:* better vector rendering, but a heavier library and a second map API to keep behind `MapView`. Revisit only if `protomaps-leaflet` falls short.

**Consequences.**
- **Closes AR-02**: no third party sees who opens the map. TH-37 is mitigated by design.
- No tile costs: the file is tens of megabytes and served within CloudFront's free tier.
- One more monthly refresh step and one more pinned library.

**Verification.** A Playwright check that the map tab makes no request to any host other than our own origin (and, in Phase G, Google's); attribution visible; with the PMTiles file missing, the day view still shows the full text route (ADR-026's checks carry over).

**Rollback.** Point `MAP_TILE_URL` back at any raster tile source, or switch to Phase G; nothing stored depends on the basemap.
