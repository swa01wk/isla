# Runbook: Isla

## Pre-pilot setup (owner actions)

Three phases ([ADR-024](../adr/ADR-024-local-first-mvp-aws-target.md)). Tick each item with the date. The original seven items map as follows:
- SES → A2
- model access → L2, L7, A3
- OSM extract → L3
- budget seeding → L4, A4
- exchange rate → L8
- catalogue → L6
- legal review → A6

### Phase L: local MVP (now)

| # | Action | Owner | Needed before | Steps | Done |
|---|---|---|---|---|---|
| L1 | Local stack | Tech lead | M0 exit | `compose.yaml` with `postgres:17`, SeaweedFS (S3 API, ADR-031), Mailpit, `osrm-foot`, `osrm-car`, the OpenTelemetry collector, Jaeger, Prometheus, Loki and Grafana (ADR-030), plus the app services from one image. `make up` starts it; `make seed` loads roles (`schema.sql`), the budget policy and synthetic fixtures. `.env.example` is committed; `.env` is git-ignored | |
| L2 | OpenAI development project | Tech lead | First real model call | Create project `isla-dev`; put its key in `.env` as `OPENAI_API_KEY`; set a monthly spend limit of $25; confirm the adapter sends `store: false` and the capability's reasoning effort (ADR-025). **Synthetic or team data only** | |
| L3 | Bengaluru routing extract | Tech lead | M0 exit | `curl -LO https://download.geofabrik.de/asia/india/southern-zone-latest.osm.pbf` (check the path on Geofabrik); `osmium extract -b 77.45,12.80,77.80,13.15 southern-zone-latest.osm.pbf -o bengaluru.osm.pbf`; for each profile (`foot`, `car`), copy to `bengaluru-<profile>.osm.pbf` and run `osrm-extract -p /opt/<profile>.lua`, `osrm-partition`, `osrm-customize` in `ghcr.io/project-osrm/osrm-backend`; serve with `osrm-routed --algorithm mld`. Record the extract date in `.env` (`ROUTING_EXTRACT_DATE`); refresh monthly (ADR-007) | |
| L4 | Budget policy, local | Tech lead | First real agent run | `make seed` loads ADR-022's values into `ops.budget_policy`; check that admission accepts a run and refuses one after the cap is lowered to zero | |
| L5 | Self-hosted basemap | Tech lead | First map spec | With the `pmtiles` CLI, extract the Protomaps basemap for the L3 bounding box (`77.45,12.80,77.80,13.15`) to `bengaluru.pmtiles`; upload to the `media-public` bucket; set `MAP_TILE_URL` to it and `BASEMAP_BUILD_DATE`; refresh monthly with L3. Never use the public OSM tile server (ADR-035). Attribution on every map; the service worker excludes map data; no prefetching (ADR-026) | |
| L6 | Curate the Indiranagar catalogue | Pilot operator | Recruiting; useful for local demos now | Visit and verify venues; fill [catalogue-intake-template.csv](catalogue-intake-template.csv) (leave `google_place_id` blank until Phase G); import through the ops console. Aim for same-category alternatives near every seeded guide's stops, so substitutes exist (ADR-007, ADR-020). Venue facts are not personal data, so they may be used locally | |
| L7 | Apply for OpenAI retention controls | Product owner with tech lead | Start now; approval needed before participant data | Request Zero Data Retention (or Modified Abuse Monitoring) for the organisation that will own the production project; record the request date and outcome here (ADR-025). Approval needs OpenAI's prior review, so start early | |
| L8 | Exchange-rate review | Product lead | Monthly | Compare ₹90/USD with the month's rate; if the actual rate is higher, raise ADR-022's caps by configuration change | |

### Phase A: AWS (cut-over milestone, before recruiting)

| # | Action | Owner | Steps | Done |
|---|---|---|---|---|
| A1 | AWS accounts and Terraform | Tech lead | Create dev, staging and prod accounts under one organisation in ap-south-1; bootstrap Terraform state per account; `terraform plan` clean (ADR-023) | |
| A2 | SES production access | Tech lead | Verify the sending domain; publish SPF, DKIM and DMARC; request production access, describing sign-in links, recovery links and opted-in notifications with one-click opt-out (ADR-009). Set `EMAIL_SENDER=ses`. Create the role mailbox `privacy@{domain}` for the grievance officer (SECURITY.md, PRIVACY_NOTICE.md) | |
| A3 | OpenAI production project | Tech lead | Create a **new** project with **India** data residency (residency is chosen at project creation); confirm the retention control from L7 applies to it; sign OpenAI's data processing agreement; store the key in Secrets Manager; spend limit at the study cap (ADR-025) | |
| A4 | Budget policy, AWS | Tech lead | Seed `ops.budget_policy` from ADR-022 in staging and production | |
| A5 | Restore drill | Tech lead | Restore to a new instance with workers paused; reconcile jobs, outbox and email receipts; record RPO and RTO against A-17 (ADR-021) | |
| A6 | Client legal review | Product owner | Send [LEGAL_REVIEW_PACKET.md](LEGAL_REVIEW_PACKET.md) (summary, seven questions, cover email), [PRIVACY_NOTICE.md](../product/PRIVACY_NOTICE.md) and SECURITY.md, *Personal data*, to counsel. Fill the notice placeholders (Fiduciary, postal address, domain, date). Record the answers in STATUS.md (Q-37) and switch on the legal-hold fallback if counsel asks for it | |
| A7 | Basemap on AWS | Tech lead | Upload `bengaluru.pmtiles` to the production `media-public` bucket behind CloudFront (range requests allowed); check the map tab calls no other host (ADR-035). Decided 2026-12-01: self-hosted, so no tile provider or cost | |
| A8 | Participant-data gate | Product owner | Sign off when A1–A7 are done, the AWS E2E suite passes, L6 is ready, and `python3 -I docs/product/check_notice.py` passes (no placeholders left in the notice). The sign-off PR sets `PARTICIPANT_JOIN_ENABLED=true` (SECURITY.md). Only then recruit (ADR-024) | |

### Phase G: Google Maps (when the product owner approves Google Maps Platform billing)

| # | Action | Owner | Steps | Done |
|---|---|---|---|---|
| G1 | Google Cloud project | Product owner (account), tech lead (setup) | Sign up for the Google Cloud Free Trial ($300 for 90 days, card required; the account is closed if it is not upgraded by then). Use India pricing if eligible (larger free caps per SKU). Create only one billing account. Enable the Maps JavaScript API, Places API and Routes API; a browser key restricted by HTTP referrer and a server key restricted to the API service; a billing budget with alerts | |
| G2 | Link venues | Pilot operator | Match each venue to its Google `place_id` in the ops console (`PlaceLinker`); operators confirm each match | |
| G3 | Swap the map | Tech lead | Switch `MapView` to Google Maps; turn on `live_eta` on the day view, labelled live and never stored; add `query_place_id` to outbound links; follow Google's attribution rules (ADR-026) | |

## Deploy

## Rollback

## Alerts and responses

## Common failures

## Agent controls

## Backups and recovery

## On-call and escalation
