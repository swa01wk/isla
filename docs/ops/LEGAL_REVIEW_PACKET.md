# Legal review packet: Isla pilot (RUNBOOK A6)

Prepared 2026-12-01 by the tech lead on the product owner's delegation. Send this file, [PRIVACY_NOTICE.md](../product/PRIVACY_NOTICE.md) and [SECURITY.md, *Personal data and retention*](../architecture/SECURITY.md#personal-data-and-retention) to counsel. Record the answers in STATUS.md (Q-37) and update the documents they affect.

**Needed by:** before recruiting. Enrolment cannot start until this review is recorded (the participant-data gate, RUNBOOK A8). It is not needed for the local MVP, which uses only made-up data.

## What Isla is, in one paragraph

A mobile web app for a small study in Bengaluru (eight friend groups of four to six adults, up to five local creators, about six weeks). One person shares an outing someone has already tried; a guest can privately say which stop doesn't work for them (for example a spending limit); an AI assistant suggests the smallest change; the group agrees and goes, and afterwards each person privately says whether they went. A separate, optional research track studies whether the app helps groups go out.

## What we decided, for counsel to confirm or correct

| Topic | Our position | Where it is written |
|---|---|---|
| Law and timing | The DPDP Act 2023 and Rules 2025 apply; most obligations commence 13 May 2027, but the pilot is built to meet them now | SECURITY.md |
| Notice and consent | Itemised English notice; four separate consents (taking part, research, recording, public credit); research never implied by taking part | PRIVACY_NOTICE.md |
| Adults only | Self-declared 18+ at joining | PRIVACY_NOTICE.md |
| Retention | Content data on short, purpose-limited periods; access, security and audit logs kept 13 months; erasure on request. Ready fallback: expired data held in a sealed legal-hold store for 13 months | SECURITY.md; ADR-021 |
| Cross-border processing | AI requests processed by OpenAI in the US or Europe (stored in India, not kept, not used for training), minimised so no names, emails or private limits are sent; disclosed in the notice | SECURITY.md; ADR-025 |
| Hosting | AWS Mumbai, backups in Hyderabad | ADR-002 |
| Grievance contact | A role (Grievance Officer, held by the product owner) and a monitored mailbox; 7-day acknowledgement, 30-day resolution | PRIVACY_NOTICE.md |
| Data Fiduciary | The legal entity running the pilot, or the individual running it if no company exists | PRIVACY_NOTICE.md |

## Questions

1. Does the draft notice meet the itemised-notice requirement, and is the cross-border statement sufficient while no country is restricted under Section 16?
2. Rule 8(3): is keeping the processing record (access, security and audit logs) for 13 months enough, with shorter periods for content data and erasure on request? Or should we switch on the legal-hold fallback?
3. Is a self-declared 18+ confirmation adequate for an adults-only pilot?
4. Is a 30-day grievance resolution commitment consistent with the Rules?
5. Can an individual act as the Data Fiduciary if no company is formed by enrolment, and is a role-based grievance contact (role plus a monitored mailbox) enough under Rule 9?
6. Is anything needed with OpenAI beyond its data processing agreement and approved retention controls (Zero Data Retention or Modified Abuse Monitoring)?
7. Do the research consents and the study's design need anything further (for example ethics review), given that participants are adults recruited from friend groups?

## Cover email (draft)

> **Subject:** Privacy review for a small Bengaluru app pilot (DPDP), needed before recruiting
>
> Hello,
>
> We're preparing a six-week pilot of Isla, a mobile web app that helps groups of friends in Bengaluru agree on and go on outings. About 40 adults will take part, with an optional research track. We'd like your review of our DPDP approach before we recruit anyone.
>
> Attached: a one-page summary with seven questions, our draft privacy notice and consent wording, and the personal-data section of our security design. The questions that matter most are on minimum retention under Rule 8(3) and on AI processing outside India.
>
> Could you let us know your availability and an estimate? Recruiting waits on your review.
>
> Thank you,
> {product owner}
