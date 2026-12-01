# ADR-027: WCAG 2.2 AA for every pilot screen; one device, network and browser profile for performance and E2E tests

Status: Accepted    Date: 2026-12-01
Owner: Tech lead · Decided by the tech lead (Stage 2b; Q-15, Q-16)

**Context.** NFR-13 requires keyboard-accessible forms, visible focus, labelled errors, text alternatives for maps and images, a usable narrow-screen layout and no gesture-only or visual-only cue, with "target WCAG 2.2 AA for pilot screens (A-15)". NFR-01 and NFR-02 set 3 s and 2 s targets "on a representative mid-range phone and mobile connection (A-16)"; NFR-27 sets the browser matrix. Q-15 and Q-16 left the reference standard and the test profile to the tech lead; A-15 and A-16 were accepted at G1. The pilot's guests arrive by link on their own phones, often on mobile data (PRD *MVP decision*), and some use only a keyboard (US-05).

**Decision.**

*Accessibility (Q-15).*
- **Conformance target:** WCAG 2.2 Level AA for every pilot screen, including the ops and research consoles. The consoles are staff-only, but the same component library makes AA cheap there.
- **Isla rules beyond AA**, because the pilot journeys depend on them:
  - The text route list is the primary view of any route. The map is an enhancement and never the only place a fact appears (R-43, ADR-026).
  - Primary consumer actions (Try this, I'd go if…, Accept, Decline, Did you go?) have targets of at least 44 × 44 CSS px. AA's 24 × 24 minimum applies elsewhere.
  - Layouts reflow without loss at 320 CSS px wide and at 200% text zoom.
  - Live updates from the streams are announced through one polite live region per screen; only errors and lost access use an assertive announcement. Focus never moves because of a stream event.
  - Server-issued action grants expire (ADR-008). An expired grant never loses what the person entered: the screen fetches a fresh grant and asks them to confirm again, which satisfies *Timing Adjustable* (2.2.1).
  - Motion respects `prefers-reduced-motion`; nothing flashes.
- **Verification:** axe-core runs in Playwright on every screen in every designed state (UI_DESIGN.md); any violation at the `serious` or `critical` impact level fails CI. Each milestone exit adds a manual pass: keyboard only; VoiceOver on iOS Safari; TalkBack on Android Chrome; NVDA with Firefox on desktop for the consoles. Findings go to the milestone's G4 checklist.

*Client test profile (Q-16).*
- **Device and network (A-16):** Lighthouse mobile emulation of a Moto G Power-class Android phone with its default 4× CPU slowdown, and Lighthouse's *Slow 4G* throttling (150 ms RTT, about 1.6 Mbps down, 750 kbps up).
- **"Usable within 3 s" (NFR-01)** means, on that profile, largest contentful paint ≤ 3.0 s and total blocking time ≤ 300 ms, measured as the p75 of 10 cold loads of each public page in the nightly run. In Phase A, the same LCP is also collected from real visits by a first-party beacon (OBSERVABILITY.md) and the SLO uses the field value.
- **"Acknowledged within 2 s" (NFR-02)** is measured from the tap to the pending-confirmed state in Playwright on the same throttling, p95 over the nightly run.
- **Browser matrix (NFR-27):** Playwright runs every pilot journey on Chromium, WebKit and Firefox in CI, with mobile viewports for Chromium and WebKit. Each milestone exit adds a manual smoke run on one real iPhone (current iOS Safari) and one real mid-range Android phone (current Chrome), recorded in the G4 checklist. The previous major versions of mobile Safari and Chrome are covered by the manual run when a team device has them, otherwise by the WebKit and Chromium engines in CI.
- TEST_STRATEGY.md (Stage 3) schedules these runs; it does not change the profile.

**Alternatives.**
- *WCAG 2.1 AA:* the most common legal reference, but 2.2 adds target size, focus-not-obscured and redundant-entry rules that matter for a phone-first guest flow. Rejected.
- *WCAG 2.2 AAA:* not achievable in full for map and media content, and not asked for. Rejected.
- *A real-device cloud (BrowserStack, Sauce Labs) in CI:* covers more devices but costs about $100–$200 a month and is not needed for eight groups. Revisit before a larger cohort.
- *Field data only (no lab profile):* the pilot has too few visits for a stable p75 early on. The lab profile gives a repeatable gate from M0.

**Consequences.** The component library (ADR-033) must ship accessible primitives; every screen state in UI_DESIGN.md needs an automated axe run; the nightly Lighthouse run needs the public pages seeded with synthetic guides.

**Verification.** NFR-13 acceptance (keyboard-only and 320 px guest follows an invite end to end); NFR-01 and NFR-02 measured on this profile; axe report attached to each milestone exit.

**Rollback.** Changing the profile or the target is a configuration change in the test suite plus an update to this ADR.
