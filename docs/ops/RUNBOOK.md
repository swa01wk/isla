# Runbook: Isla

## Pre-pilot setup (owner actions)

These items need the client's AWS accounts, a domain they own, or physical venue visits, so they cannot be done from the repo. Each must be done before the milestone named. Tick each off here with the date.

| # | Action | Owner | Needed before | Steps | Done |
|---|---|---|---|---|---|
| 1 | SES production access and a verified sending domain | Tech lead | M0 exit (staging email) | In the staging and production accounts (ap-south-1): verify the sending domain; publish the SPF, DKIM and DMARC records; request production access, describing the use case (sign-in links, recovery links and opted-in notifications only, with one-click opt-out); record the approval date here (ADR-002, ADR-009) | |
| 2 | Bedrock model access on the India profile | Tech lead | M0 exit (first real run in staging) | Enable Anthropic model access in ap-south-1; confirm `in.anthropic.claude-sonnet-5` and `in.anthropic.claude-haiku-4-5-20251001-v1:0` with `aws bedrock list-inference-profiles --region ap-south-1`; confirm model invocation logging is off; check service quotas for both profiles (ADR-018) | |
| 3 | Seed the budget policy | Tech lead | First real agent run | Load the ADR-022 values into `ops.budget_policy`; confirm admission accepts a run (ADR-022) | |
| 4 | Review the planning exchange rate | Product lead | Monthly during the pilot | Compare ₹90/USD with the month's rate; if it is lower than the actual rate, update ADR-022's caps by configuration change (ADR-022) | |
| 5 | Curate the Indiranagar catalogue | Pilot operator | Recruiting (Pilot setup) | Visit and verify venues; enter each with its sources and rights flags using [catalogue-intake-template.csv](catalogue-intake-template.csv); import it through the ops console; at least enough same-category alternatives near each seeded guide's stops for substitutes to exist (ADR-007, ADR-020) | |
| 6 | OSM extract for routing | Tech lead | M0 exit | Download the Bengaluru OpenStreetMap extract, build OSRM `foot` and `car` profiles, record the extract date; schedule a monthly refresh (ADR-007) | |
| 7 | Client legal review | Product owner | Enrollment | Review DPDP obligations (A-37) and ADR-021's retention table with counsel; record the outcome in STATUS.md (Q-37) | |

## Deploy

## Rollback

## Alerts and responses

## Common failures

## Agent controls

## Backups and recovery

## On-call and escalation
