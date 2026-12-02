# DP World Platform: design spec for IT

Prepared 2 Dec 2026 from the prototype `app/DP_World_Platform_DEMO.html` (dummy data).
This sheet lists everything needed to rebuild the screens with the same look and behaviour:
layout, design tokens, components and their states, breakpoints and edge cases.
Screen-by-screen data mapping is in `TAB_MAP.csv`; business rules are in `README.md` §6.

The values below are copied from the page's `:root` CSS. If the two ever differ, the page wins.

## 1. Layout

| Area | Desktop (above 820px) | Phone (820px and below) |
| --- | --- | --- |
| Menu | Left sidebar, 3 groups: Daily work, Data and reports, Reference. Indigo gradient. | Bottom nav, 6 icons with labels, fixed to the bottom. The sidebar is hidden. |
| Header | One row: page title + subtitle, search, role chip + Sign out, data date, help, notifications, theme. | Sticky. 480px and below: the title on its own line, the actions on a second line, no theme toggle (the phone's own light/dark setting applies). |
| Work area | Scrolling panel with the page's sub-tabs at the top. | Full width, 16px side gutters, extra bottom space so the nav never covers content. |
| Map | Right column on Rates & offer, Alliance loops, Overview, Customer requests. 1280px and below: narrower. | A strip 40% of the screen tall above the panel. |
| Ask the guide | Round button, bottom right, with a text label. | 48px icon-only circle above the bottom nav. |

Sub-tabs: a segmented control (`.subsw`) at the top of the work area. Sales see fewer sub-tabs
(no Handover to ops, no Carrier documents) and never see buy rates or profit.

## 2. Design tokens

### Colour (light / dark)

| Token | Light | Dark | Use |
| --- | --- | --- | --- |
| `--bg` | #f3f5f8 | #0b1320 | Page background (under the decorative gradient) |
| `--surface` / `--surface-2` | #ffffff / #f7f9fb | #111c2c / #0e1826 | Cards, inputs / table heads, insets |
| `--line` / `--line-2` | #dfe4ea / #c9d2dc | #22324a / #2e4260 | Dividers / input and button borders |
| `--ink` | #152235 | #e7edf5 | Main text |
| `--muted` | #5d6b7d | #9aa9bd | Secondary text (passes AA) |
| `--faint` | #8794a5 | #6f8098 | Borders and icons only, never text |
| `--accent` / `--accent-ink` / `--accent-soft` | #3e3c90 / #ffffff / #ecebf6 | #9693ea / #0a0a22 / #25244f | DP World indigo: primary buttons, links, selected states |
| `--nav` / `--nav-2` | #17163f / #272661 | #0a0a22 / #1d1c4a | Sidebar, bottom nav, toast |
| `--good` / `--good-soft` | #1d7a4b / #e5f3eb | #4cc488 / #12301f | Valid, won, done |
| `--warn` / `--warn-soft` | #965300 / #fbf0de | #f0b04a / #33260f | Ends soon, TBA, waiting |
| `--bad` / `--bad-soft` | #b4282f / #fae8e9 | #f07a7f / #3a1719 | Expired, breached, lost, delete |
| `--notify` | #c4313a | #c4313a | Count badges (white text) |
| `--focus` | #3e3c90 | #b3b0f2 | Keyboard focus ring |

Map colours (`--map-*`, `--ocean*`, `--route`, `--alt`, `--truck`, `--egypt`) are for the globe only.

### Type

Font: Inter (body), IBM Plex Mono (request numbers, codes). Weights 400, 500, 600, 700.

| Token | Size | Use |
| --- | --- | --- |
| `--fs-xs` | 12px | Chips, table meta, captions (the smallest text anywhere) |
| `--fs-sm` | 13px | Buttons, table cells, form labels |
| `--fs-md` | 14px | Body text |
| `--fs-lg` | 16px | Card titles (lead); page title on phones |
| `--fs-xl` | 20px | KPI numbers |
| `--fs-2xl` | 24px | Screen title on desktop, large KPI numbers |

Table headers: `--fs-xs`, 600, uppercase, letter-spacing .06em, `--muted` on `--surface-2`.
Tile and KPI labels use the same label style; tile figures use IBM Plex Mono with tabular numerals.
Fields and buttons: at least 36px tall on desktop, 44px on touch screens.

### Spacing, radius, shadow

- Spacing: `--sp-0` 2 · `--sp-1` 4 · `--sp-1h` 6 · `--sp-2` 8 · `--sp-2h` 10 · `--sp-3` 12 · `--sp-4` 16 · `--sp-5` 20 · `--sp-6` 24 · `--sp-8` 32 (px).
- Radius: `--r-xs` 4 · `--r-sm` 6 · `--r-md` 8 (buttons) · `--r-lg` 12 (cards) · `--r-xl` 16 (panels) · `--r-pill` (chips).
- Shadow: `--shadow-sm` cards · `--shadow-md` toast, menus, floating button · `--shadow-lg` dialogs.

## 3. Components

| Component | Class | Variants / props | States |
| --- | --- | --- | --- |
| Button | `.mini` (small), `.btn` (normal) | secondary (default), primary (`.ok` / `.primary`), danger (`.bad`) | hover (accent border; primary darker), pressed (moves 1px), focus ring, disabled (50% opacity, no hover) |
| Segmented control | `.seg`, `.subsw` | `aria-pressed` on the chosen button | hover, selected (white raised), focus |
| Chip / filter | `.csChip`, `.pill`, `.chip` | count inside, `aria-pressed` | selected (accent fill), disabled |
| Status tag | `.tago` `.tagb` `.tagf` `.tagr` `.tagt` | colour = meaning (good / warn / bad / info) | static |
| Card | `.card` | nested card is more opaque | none |
| KPI tile | `.kpis` > item | number, label, hint; red border = needs action | none |
| Table | `.tbl-wrap` > `table` | sticky header in the Rates Hub; sticky first column on phones | row hover, selected row |
| Empty state | `.empty` | title (`b`) + one line of help | none |
| Toast | `.toast` (`#mailToast`) | one line of text | shows 4.5 s, fades out; announced to screen readers |
| Status line | `.note[aria-live]` next to the action | "Copied", "Saved", "Added…" | announced to screen readers |
| Dialog | `.uiDlg` via `uiConfirm(text)` / `uiPrompt(text, value)` | confirm (OK / Cancel) or question with a text box (Save / Cancel) | modal; Enter = OK / Save, Esc = Cancel; focus goes to the box or OK; returns the same answers as the browser's confirm / prompt |
| Notification drawer | `.drawer` | list of alerts | open / closed, closes with the × button |
| Ask the guide | `.askFab` + `.askPanel` | text button (desktop), icon only (phone) | open / closed (`aria-expanded`) |

Sizes: buttons at least 32px tall on desktop and 44px on touch screens; fields 44px on touch screens;
checkboxes 20px on touch screens.

## 4. Breakpoints

| Width | What changes |
| --- | --- |
| above 1280px | Full layout: sidebar, work area, map column |
| 1280px and below | Narrower map column |
| 1020px / 900px / 860px | Two-column blocks (Inbox list and case, forms) become one column |
| 820px and below | Phone layout: bottom nav, sticky header, map strip, sticky first table column, icon-only Ask |
| 600px / 560px | Smaller table padding, KPI tiles in 2 columns |
| 480px and below | Header on two lines, theme toggle hidden |

Tested at 375px (phone) and 1440px (desktop). No horizontal page scroll at any width; wide
tables scroll inside their own box.

## 5. Accessibility (WCAG 2.1 AA)

- Text contrast at least 4.5:1 in light and dark (checked on every screen; 0 failures).
- One visible focus ring (`--focus`, 2px) on every control. "Skip to the work area" link first.
- Every field has a name: a `<label>`, an `aria-label`, or the column header (helper script at the end of the page).
- Action results are announced (`aria-live="polite"`); the toast has `role="status"`.
- `prefers-reduced-motion`: animations off. `prefers-color-scheme: dark`: dark tokens with an explicit page background.
- Icon-only buttons have `aria-label` (help, notifications, theme, Ask, close).

## 6. Edge cases to keep

- **Sales view:** buy rates, profit and the Handover / Carrier documents sub-tabs are never sent to Sales. In production the server must not send them at all (the prototype only hides them).
- **TBA rows:** a rate with missing validity, transit, THC or free time shows "TBA" highlighted; picking it shows a warning. Never the lowest rate.
- **RSCT terminal:** red label for information only; no reordering, no warning.
- **Long names:** case subjects wrap in the Inbox list; table cells do not wrap and the table scrolls.
- **Empty lists:** use the `.empty` pattern with one line saying what to do next.
- **Large numbers:** money uses thousands separators and the currency code (USD 1,470).
- **Offline / outside working hours:** the Inbox says the SLA clocks are paused until 09:00 (Sun–Thu, Cairo).
- **Mail:** the tool never opens a mail client; mail buttons copy the text, and sending goes through the shared mailbox (Microsoft Graph in production).

## 7. Known design debt

- 217 inline `style="…"` attributes are left in the screen templates (one-off values, or values built from data). The 330 repeated spacing ones are now utility classes (`.u-mt2`, `.u-m-b2h`, `.u-tr`…). A rebuild should turn the rest into component classes.
