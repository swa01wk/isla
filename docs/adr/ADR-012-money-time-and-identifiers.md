# ADR-012: Money, time and identifier conventions in data and contracts

Status: Accepted    Date: 2026-11-30
Owner: Tech lead · Decided by the tech lead (Stage 2a)

**Context.** Contracts publish numeric precision and rounding; amounts are in major units; pilot currency INR (NFR-24, Q-14). Budget arithmetic produces per-item and per-person ranges, distinguishes shared from individual charges and reprices when party size changes (R-38). A range that straddles a member's limit is uncertain (R-35). Times are stored in UTC with local date and timezone; correct across midnight (NFR-23). Outcomes are attributed to the local outing end date, weeks start Monday 00:00 Asia/Kolkata (R-118). The same place ID is used everywhere (R-39); itinerary items keep stable IDs across moves (PRD *Canonical travel entities*).

**Decision.**
- **Money in contracts:** `{"amount": "620.00", "currency": "INR"}`: the amount is a decimal **string** in major units with exactly two decimal places; currency is ISO 4217. Ranges are `{"min": Money, "max": Money}`. In PostgreSQL: `numeric(12,2)` plus a `char(3)` currency.
- **Arithmetic:** in exact decimals. Per-person shares are computed exactly and then rounded **half-up to the whole rupee for display**. For ranges, the minimum rounds down and the maximum rounds up, so a displayed range never hides a straddle. Fit against a private limit uses the unrounded values. Where a split leaves a remainder, the display says so (₹1,000 among 3 shows "₹333–334 each").
- **Unknown is not zero:** an unknown amount is `null` with an explicit `unknown: true`, never `0` (R-27, R-38).
- **Time:** instants are `timestamptz` and RFC 3339 with offset in contracts. Plan items carry a local date, local start and end times (`HH:MM`) and the workspace's IANA timezone (pilot: `Asia/Kolkata`). Analytics and outcomes keep `occurred_at` (UTC), the local date and the timezone; weekly metrics bucket by local date (R-118).
- **Identifiers:** UUIDv7 for all entity IDs (time-ordered, unguessable enough for internal use but never used as a capability). Capability links (invites, recovery links, magic links) use separate random 256-bit tokens, stored hashed. Revision numbers are per-workspace integers. Moderation cases have a human-readable ID (`MC-2026-0001`). Itinerary items have stable IDs across moves; stops in published versions have stable **source stop IDs** across versions (R-71).

**Alternatives.**
- *Integer paise (minor units):* exact, but NFR-24 asks for major units. Rejected for the contract; the decimal string is exact too.
- *JSON numbers for money:* risk of binary floating-point errors in clients. Rejected.

**Consequences.** Every contract and table follows these shapes; the budget calculator has property tests for rounding and straddling.

**Verification.** R-38 examples (₹1,600 shared plus four ₹300 admissions → ₹2,800, ₹700 each; party size 4 → 5 reprices shared items); NFR-24 (₹1,000 among 3); NFR-23 (an outing ending 23:30 IST belongs to that local date).

**Rollback.** Cheap before M1; after that, a contract major version.
