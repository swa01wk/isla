# ADR-026: Map display with Leaflet and OpenStreetMap tiles now; a planned switch to Google Maps

Status: Accepted; tile source set by [ADR-035](ADR-035-self-hosted-osm-basemap-pmtiles.md) (self-hosted PMTiles, never the public OSM server)    Date: 2026-12-01
Owner: Tech lead · **Decided by the product owner on 2026-12-01** ("we can use Leaflet and OpenStreetMap as of now, but plan for Google Maps"). Amends ADR-007 by adding map display; ADR-007's catalogue, OSRM routing and stored route minutes are unchanged.

**Context.** ADR-007 covers venue data, OSRM routing and outbound Google Maps links, but no map in the app. The pilot now wants a map of the plan's stops. Two sets of terms shape the choice.

OpenStreetMap's public tile server:
- It may block heavy or inappropriate use without notice.
- It requires a valid Referer.
- It does not permit offline use.
- It asks applications making heavy use to run their own tile servers or use a third-party provider.

Google Maps Platform:
- Customers may cache Google IDs such as `place_id` from Places, Directions, Geolocation and Routes.
- Directions and Distance Matrix content must not be used with a non-Google map.
- Some cached Google coordinates must be deleted after 30 consecutive days.

R-43 needs a text route and links for every stop, and R-61's offline plan is read-only.

**Decision.**

*Now (Phase L and the early pilot):*
- **Leaflet** renders the day's stops and the OSRM route line (our own data) over OpenStreetMap tiles, with "© OpenStreetMap contributors" attribution.
- The map is an enhancement. The text route list stays the primary view and works without it (R-43, NFR-13).
- **Tile use within policy:**
  - The tile URL is configuration (`MAP_TILE_URL`), never hard-coded.
  - Browsers send their normal Referer.
  - No prefetching.
  - The service worker **never caches tiles**: offline, the day view shows the text plan only (R-61).
- **Trigger to leave the public tile server:** before production traffic. At that point, either the Google switch below or a commercial or self-hosted OSM tile source set by `MAP_TILE_URL`.

*Planned switch to Google Maps (Phase G), when the product owner approves Google Maps Platform billing:*

| Concern | Now | Phase G |
|---|---|---|
| Map display | Leaflet + OSM tiles behind a `MapView` component | Google Maps JavaScript API behind the same `MapView` interface. Swapped as a whole, because Google route content may not appear on a non-Google map |
| Place identity | Catalogue place IDs (`plc_…`) | Each venue also linked to a Google `place_id`, which may be stored. Operators confirm the match in the ops console; our catalogue facts remain the source |
| Route minutes stored in revisions | OSRM (ADR-007) | Still OSRM, so history never depends on content we may not keep |
| Live travel times on the day | None | Google Routes API, shown on the Google map only, labelled live, never stored in revisions |
| Outbound links | Google Maps URLs (ADR-007) | Same, with `query_place_id` added |

- **Ports, built now so the switch stays small:**
  - `MapView` in the web app (markers, route line, fit-to-bounds, attribution);
  - `RoutingProvider` on the server (`estimate_segments` → OSRM; `live_eta` added in Phase G);
  - `PlaceLinker` in the ops console.
- **Schema now:** a nullable `google_place_id` on venues and an optional field in the place contract, so linking can start before the switch.

**Alternatives.**
- *MapLibre GL with vector tiles:* smoother maps; heavier for a small pilot. Possible as a `MAP_TILE_URL` and `MapView` change later.
- *Google Maps from day one:* billing and key management before the MVP needs them. Deferred by the product owner.
- *Mapbox:* a third licensing regime. Rejected.

**Consequences.**
- Easier: no map keys or billing for the MVP; the map never blocks a journey.
- Harder: the public tile server is not for production volume, so the switch has a real deadline. Google content cannot be mixed into the Leaflet map.
- Must now: the `MapView` and `RoutingProvider` interfaces in the first map-related spec, and the `google_place_id` column (added to the DB draft).

**Verification.**
- A Playwright check that the service worker cache holds no tile URLs.
- Attribution is visible on every map.
- With tiles blocked, the day view still shows the full text route.
- Phase G: the same check suite passes with the Google `MapView`.

**Rollback.** Point `MAP_TILE_URL` elsewhere, or keep Leaflet; nothing stored depends on the map provider.
