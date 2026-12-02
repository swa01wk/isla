# Design tokens

Stage 2c, 2026-12-01; CR-01 chat pairs added 2026-12-02 (no colour changed) · Owner of every shared visual value for Isla: colour, type, spacing, radius, elevation, sizes and motion. Screens on the [Claude Design canvas](../../plans/STATUS.md#screens), the HTML prototypes in `docs/design/screens/` and the production web client (Tailwind theme, [ADR-033](../adr/ADR-033-web-client-architecture.md)) all take their values from here. Accessibility target: WCAG 2.2 AA ([ADR-027](../adr/ADR-027-accessibility-and-client-test-profile.md)).

**Check.** `python3 -I docs/design/check_contrast.py` reads the two colour tables below and fails if any pair in *Contrast pairs* is under its minimum.

**Responsive web app, mobile first.** Participant screens are drawn at 360 px (phone browser) and at 1280 px (desktop browser); they must reflow to 320 px and 200% zoom (ADR-027). Staff consoles are drawn at 1280 px and stay usable at 1024 px.

## Colour

Names are semantic, so a screen says what a thing *is* (agreed, proposed, private), never which hue it is. Every state that colour marks is also written in words or with a labelled icon (UI_DESIGN.md, *Accessibility*).

| Token | Hex | Use |
|---|---|---|
| `ink` | `#17211E` | Body text, headings, icons |
| `ink-muted` | `#3F4B47` | Secondary text, metadata lines |
| `ink-subtle` | `#5C6964` | Captions, placeholders, timestamps (still ≥ 4.5:1) |
| `surface` | `#FFFFFF` | Cards, sheets, inputs |
| `surface-sunken` | `#F3F5F4` | Page background on phone, table stripes, read-only fields |
| `canvas` | `#EEF1EF` | Console page background |
| `border` | `#D5DCD9` | Dividers and card edges (decorative, not a control boundary) |
| `border-strong` | `#7D8A85` | Input and control boundaries (≥ 3:1) |
| `primary` | `#0E6B5A` | Primary buttons (**Try this**, **Accept**, **Join**), links, selected state |
| `primary-hover` | `#0A5547` | Hover and pressed primary |
| `on-primary` | `#FFFFFF` | Text and icons on `primary` |
| `primary-soft` | `#E2F1EC` | Selected chip, current tab background |
| `agreed-text` | `#0B5A4B` | "Agreed: revision N", agreed values, "fits your limit" |
| `agreed-bg` | `#E2F1EC` | Agreed badge and agreed-value background |
| `proposed-text` | `#7A4100` | "Proposed", "may exceed your limit", provisional, unknowns |
| `proposed-bg` | `#FFF1D6` | Proposed badge and proposed-value background |
| `proposed-border` | `#B86E00` | Dashed outline of a proposed stop or value |
| `private-text` | `#3B31B8` | "Only you see this", private conditions, FitCheck frame |
| `private-bg` | `#EEEFFF` | Private panel background |
| `danger` | `#B42318` | Destructive button text and outline, field errors |
| `danger-text` | `#A3201A` | "Over your limit", error messages on `danger-bg` |
| `danger-bg` | `#FCEBE9` | Error summary, blocked notice |
| `info-text` | `#1A56A8` | Research-team messages, run panel steps |
| `info-bg` | `#E7F0FC` | Run panel and research notice background |
| `focus` | `#1A56A8` | 2 px focus ring, 2 px offset, on every focusable element |
| `on-dark` | `#FFFFFF` | Text on `ink` (toasts, offline banner) |

Rules:

- **Agreed vs proposed** is never colour alone: agreed values carry the word "Agreed" or the revision number; proposed values carry "Proposed" and a dashed `proposed-border` outline (UI_DESIGN.md, S-10).
- **Fit labels** use three words and three icons: ✓ "fits your limit" (`agreed`), ~ "may exceed your limit" (`proposed`), ✕ "over your limit" (`danger`). They differ in lightness as well as hue.
- **Private** content always sits in a `private-bg` panel headed "Only you see this", with a lock icon.
- **Chat (CR-01)** uses the same tokens: your own messages on `primary-soft`, others' on `surface`, Companion replies on `info-bg` under the name "Isla" and a "Companion" badge; a message that mentions you has a `private-text` outline; the unread marker and badge use `primary`, the mention badge `private-text`. The private Companion chat is headed by a `private-bg` "Only you see this" banner. Memory chips are text ("Used: Sunday mornings") on `surface-sunken`, or `private-bg` for personal entries.
- **Map** route line uses `primary`; markers are numbered to match the text route. Attribution text uses `ink-muted` on `surface` (ADR-026, ADR-035).
- **Dark mode:** not in the pilot (not asked for). Tokens are semantic so it can be added later without renaming.

### Contrast pairs

Every text or control pair the screens use. Text needs 4.5:1 (AA); control boundaries and focus need 3:1 (AA, 1.4.11).

| Foreground | Background | Minimum |
|---|---|---|
| `ink` | `surface` | 4.5 |
| `ink` | `surface-sunken` | 4.5 |
| `ink` | `canvas` | 4.5 |
| `ink-muted` | `surface` | 4.5 |
| `ink-muted` | `surface-sunken` | 4.5 |
| `ink-subtle` | `surface` | 4.5 |
| `ink-subtle` | `surface-sunken` | 4.5 |
| `ink-subtle` | `canvas` | 4.5 |
| `border-strong` | `surface` | 3.0 |
| `border-strong` | `surface-sunken` | 3.0 |
| `on-primary` | `primary` | 4.5 |
| `on-primary` | `primary-hover` | 4.5 |
| `primary` | `surface` | 4.5 |
| `primary` | `primary-soft` | 4.5 |
| `agreed-text` | `agreed-bg` | 4.5 |
| `proposed-text` | `proposed-bg` | 4.5 |
| `proposed-border` | `surface` | 3.0 |
| `private-text` | `private-bg` | 4.5 |
| `danger` | `surface` | 4.5 |
| `danger-text` | `danger-bg` | 4.5 |
| `info-text` | `info-bg` | 4.5 |
| `focus` | `surface` | 3.0 |
| `focus` | `surface-sunken` | 3.0 |
| `on-dark` | `ink` | 4.5 |
| `private-text` | `surface` | 4.5 |
| `info-text` | `surface` | 4.5 |
| `info-text` | `surface-sunken` | 4.5 |
| `primary` | `surface-sunken` | 4.5 |
| `on-primary` | `private-text` | 4.5 |

## Typography

| Token | Family | Size / line height (px) | Weight | Use |
|---|---|---|---|---|
| `display` | Plus Jakarta Sans | 28 / 34 | 700 | Experience title on S-02, "Agreed: revision N" |
| `title` | Plus Jakarta Sans | 22 / 28 | 700 | Screen titles |
| `heading` | Plus Jakarta Sans | 18 / 24 | 600 | Section headings, option titles |
| `body` | Inter | 16 / 24 | 400 | Default text, inputs (16 px stops iOS zoom on focus) |
| `body-strong` | Inter | 16 / 24 | 600 | Stop names, button labels |
| `small` | Inter | 14 / 20 | 400 | Metadata, helper text, table cells in consoles |
| `caption` | Inter | 12 / 16 | 500 | Badges, attribution, timestamps; the smallest size used |
| `mono` | JetBrains Mono | 13 / 20 | 400 | IDs in consoles (case IDs, request IDs, hashes) |

- Numbers (money, times, minutes, counts) use `font-variant-numeric: tabular-nums`.
- Fonts are self-hosted from the app's own origin in production (no third-party font requests, for the same reason as ADR-035); fallbacks `system-ui, -apple-system, "Segoe UI", Roboto, sans-serif`. The canvas loads them from Google Fonts for review only.
- Money: `₹` with Indian grouping (`₹1,00,000`), ranges as `₹520–600 per person` (UI_DESIGN.md, *Languages*).
- Fixed product words are written exactly: **Try this**, **I'd go if…**, **Plan the next one**, **Did you go?**, **What would you change for the next group?**, **Share**, **Publish**.

## Spacing

4 px base. Use only these steps.

| Token | px | Typical use |
|---|---|---|
| `space-0` | 0 | — |
| `space-1` | 4 | Icon-to-label gap |
| `space-2` | 8 | Inside chips and badges; between metadata items |
| `space-3` | 12 | Between rows in a list; inside compact cards |
| `space-4` | 16 | Phone page side padding; card padding |
| `space-5` | 20 | Between groups inside a card |
| `space-6` | 24 | Between sections on a phone screen |
| `space-8` | 32 | Between sections on a console page |
| `space-10` | 40 | Console page padding |
| `space-12` | 48 | Large empty-state spacing |

Layout:

| Token | Value | Use |
|---|---|---|
| `bp-min` | 320 px | Smallest supported width (reflow, ADR-027) |
| `bp-phone` | 360 px | Design width for participant screens |
| `bp-split` | 600 px | Below this, side-by-side comparisons (S-16, S-17, S-27) become a list |
| `bp-console` | 1024 px | Smallest console width; drawn at 1280 px |
| `bp-desktop` | 1024 px | From here participant screens use the desktop browser layout: site header, workspace sidebar, two columns where drawn |
| `content-max` | 720 px | Max width of a single-column participant screen on desktop (forms, settings, outcome) |
| `layout-max` | 1120 px | Max width of a two-column participant layout (S-02, S-07, S-10, S-16, S-17, S-27) |
| `sidebar-width` | 248 px | Workspace sidebar on desktop (Plan, Map, Group, History, Share, organizer items); replaces the phone's bottom tabs |
| `header-height` | 64 px | Site header on desktop (Explore, My plans, My guides, Inbox, Settings) |
| `target-primary` | 44 px | Minimum target for Try this, I'd go if…, Accept, Decline, Did you go? (ADR-027) |
| `target-min` | 24 px | Minimum target elsewhere (WCAG 2.5.8) |
| `bar-height` | 56 px | Phone top bar and bottom tab bar |

## Radius and elevation

| Token | Value | Use |
|---|---|---|
| `radius-sm` | 6 px | Badges, chips, inputs in consoles |
| `radius-md` | 10 px | Buttons, inputs, list rows |
| `radius-lg` | 16 px | Cards, sheets, run panel |
| `radius-pill` | 999 px | Fit labels, filter chips, step numbers |

| Token | Value | Use |
|---|---|---|
| `elevation-0` | none; 1 px `border` | Default cards (prefer a border over a shadow) |
| `elevation-1` | `0 1px 2px rgba(23,33,30,.08), 0 1px 1px rgba(23,33,30,.04)` | Cards that can be tapped |
| `elevation-2` | `0 4px 12px rgba(23,33,30,.10)` | Sticky action bar, popovers, menus |
| `elevation-3` | `0 -4px 24px rgba(23,33,30,.14)` | Bottom sheets (S-15, S-17 on phone) |

## Motion

| Token | Value | Use |
|---|---|---|
| `motion-fast` | 120 ms ease-out | Hover, pressed, focus |
| `motion-base` | 200 ms ease-out | Sheets, panels, run-panel step changes |

With `prefers-reduced-motion: reduce`, durations become 0 and skeletons do not shimmer. Nothing flashes (ADR-027).

## Icons

Line icons at 20 px (24 px in the bottom tab bar), 1.75 px stroke, `currentColor`; Lucide in production (ships with shadcn/ui, ADR-033). An icon never carries meaning alone: it has a text label or an `aria-label`.
