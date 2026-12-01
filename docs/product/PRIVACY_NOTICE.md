# Privacy notice and consent wording: Isla pilot (draft for legal review)

Status: **Draft, 2026-12-01**, written by the tech lead on the product owner's delegation, for the client legal review (RUNBOOK A6) before enrolment. Not in use until counsel and the product owner approve it. English only (NFR-26).
Owner: product owner. Controls behind each statement: [SECURITY.md, Personal data](../architecture/SECURITY.md#personal-data-and-retention). Retention periods: [ADR-021](../adr/ADR-021-operational-security-retention-slos-dr.md); if either changes, change both.

**Placeholders to fill before use:** `{Fiduciary}`, `{postal address}`, `{domain}`, `{date}`. `{author}` in the consent wording is filled by the app at run time. `python3 -I docs/product/check_notice.py` fails while any placeholder remains, and RUNBOOK A8 (the participant-data gate) requires it to pass.

**Decided 2026-12-01** (tech lead, on the product owner's delegation):
- **Data Fiduciary:** the legal entity that runs the pilot. If no company exists by enrolment, the individual running the pilot is the Data Fiduciary (the Act's "person" includes an individual) and is named here; counsel confirms (question 5).
- **Grievance officer:** a role, held by the product owner until someone else is appointed (Q-31), reached at the `privacy@{domain}` mailbox that the product owner monitors. The notice names the role and the mailbox; a personal name is added when someone is appointed.
- **Domain:** the sending domain chosen at RUNBOOK A2; the mailbox is created at the same time.
- **Date:** the date the notice is published to participants.

---

## Isla privacy notice

Last updated {date}.

**Who we are.** Isla is run by {Fiduciary}, {postal address}. We decide how your personal data is used, so under India's Digital Personal Data Protection Act, 2023 we are the "Data Fiduciary". Isla is a small pilot in Bengaluru for adults (18 and over).

**What Isla does.** It helps friends act on an outing someone has already tried: one person shares a plan, a guest can privately say which stop doesn't work for them, and the group agrees a change and goes.

### What we collect and why

| When you… | We collect | Why |
|---|---|---|
| Read a guide | Nothing that identifies you. If cookies are allowed, a first-party cookie notes which link brought you; no fingerprinting | To count how guides are found |
| Sign in or confirm your email | Your email address | To send your sign-in link and, only if you turn it on, plan updates |
| Join a plan | The name you choose to show, your consent and that you are 18 or over | So the group can see who has joined, and to keep Isla adults only |
| Answer a plan | Your answers (accept, decline, suggest a change, "I'd go if…") | So the group can agree a plan |
| Use "I'd go if…" | Your private condition (for example a spending limit or a time) and any private note | So Isla can check options against it. **Only you can see it.** The organizer and the group see only that a stop has a condition, never what it is or who set it |
| Publish a guide or a correction | What you write, the date you went, what you spent, an optional photo | To show it to the audience you choose |
| Say whether you went | Your answer, and which stops you joined | To know whether outings happened. **No one else in the group sees your answer** |
| Take part in the research (optional) | Notes from an interview or your answers, which we label with a code instead of your name | To learn whether Isla helps groups go out. Separate consent; you can say no and still use everything |

**We never collect** your contacts, your phone number, your location or GPS, your group chats, or a profile of you. We do not score individuals or sell data, and we do not use your data to train AI models.

### Who sees what

- **Your group** sees the plan, who has joined and who has accepted, by name.
- **Only you** see your private conditions, your notes and your attendance answer.
- **People who wrote a guide** see only an aggregate count, never who tried it: "Tried by at least one group" until three groups have gone, then the number.
- **Isla's small team** handles support, moderation and the study. They cannot see your private conditions.

### Service providers and where data is processed

| Provider | What for | Where |
|---|---|---|
| Amazon Web Services | Hosting, database, storage, email | Mumbai (ap-south-1); backup copies in Hyderabad (ap-south-2) |
| OpenAI | The AI features ("Isla Companion" and the research assistant) | Stored in India; **processed in the United States or Europe**. Requests are not stored for later use and are not used to train models. The Companion never receives your private limit, only plan facts; a private note is sent only if you ask Isla to read it for you |
| Google Maps (only if we switch maps later) | Maps and travel times | Google's infrastructure; we will update this notice first |

Maps today are drawn from OpenStreetMap data that Isla hosts itself, so no map company sees who opens the map.

### How long we keep data

| Data | Kept for |
|---|---|
| Private conditions and notes | Until you leave the plan, or 90 days after the plan closes, whichever is first |
| Plans, answers and attendance | While you use Isla; guest accounts unused for 12 months are deleted |
| Research notes and coded cases | Raw files 30 days after the notes are taken from them; coded evidence at most 90 days after the study ends |
| Records of who accessed or changed data (security and audit logs) | 13 months, as the DPDP Rules require for such logs |
| Backups | Up to 35 days |

### Your rights

You can:
- **see** the personal data we hold about you and how we use it;
- **correct or update** it;
- **ask us to erase** it, and **withdraw any consent** at any time, as easily as you gave it (from *Privacy and consent* in the app). Withdrawing does not undo what was lawfully done before;
- **nominate** someone to exercise these rights if you die or cannot act;
- **complain** to our grievance officer, and if you are not satisfied, to the Data Protection Board of India.

**Grievance officer:** the Grievance Officer for Isla (currently Isla's product owner), privacy@{domain}. We will acknowledge within 7 days and resolve within 30 days.

**Changes.** If we change how we use your data, we will tell you in the app before the change applies.

---

## Consent wording

Each consent is a separate, unticked choice. Taking part never implies research.

**Join a plan (required to join):**
> ☐ I'm 18 or over.
> ☐ I agree to join this plan. The group will see my name, whether I've answered and whether I've accepted. My private conditions and whether I went stay private. ([Privacy notice](#isla-privacy-notice))

**Research (optional, asked separately, at joining or after the outing):**
> ☐ I agree that Isla's research team may use my answers and any interview notes, labelled with a code instead of my name, to study whether Isla helps groups go out. I can withdraw at any time from *Privacy and consent*, and my evidence will be removed. Saying no doesn't change anything else in the app.

**Recording (optional, only for interviews):**
> ☐ I agree to this interview being recorded. The recording is deleted 30 days after notes are taken from it.

**Public credit (optional, when someone else's correction mentions you):**
> ☐ I agree that {author} may name me in their public correction of this guide.

**Email updates (optional):**
> ☐ Email me when I'm invited, when the agreed plan changes, or when the group is asked whether they went. Never between 9 pm and 9 am.

## Questions for counsel

1. Does the notice meet the itemised-notice requirement as drafted, and does the cross-border statement suffice while no country is restricted under Section 16?
2. Rule 8(3) minimum retention: is keeping access and audit logs for 13 months enough, with shorter purpose-limited periods for content data and erasure on request? If not, SECURITY.md describes a ready fallback (a sealed legal-hold store).
3. Is a self-declared 18+ confirmation adequate for an adults-only pilot?
4. Is the 30-day grievance resolution commitment consistent with the Rules' timelines?
5. If no company has been formed by enrolment, can the individual running the pilot act as the Data Fiduciary, and is a role-based grievance contact (role plus a monitored mailbox, no personal name) enough under Rule 9?
