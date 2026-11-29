# Khdm — Palette B Validation & Implementation Plan v0.1

**Date:** 2026-10-20  
**Decision status:** Founder selected Option B as the preferred brand direction. This is not authorization to change Webflow or publish.  
**Selected direction:** Navy–Teal–Amber.

## 1. Decision record

- **DECISION:** Use Option B as the design direction for detailed validation and preparation.
- **NOT AUTHORIZED:** Webflow variable/style/page changes, site publishing, domain/locale/integration changes, or unrelated product edits.
- **Current palette proposal:** Primary `#17324D`; hover `#10263A`; secondary surface `#E7EEF5`; accent `#D9A441`; background `#F7F8FA`; surface `#FFFFFF`; primary text `#18212B`; muted text `#56616D`; link/info `#155E75`; border `#D5DCE3`; success `#166534`; warning text `#92400E`; danger text `#B42318`.

## 2. Pre-implementation validation

### A. Color and contrast checks
- Recalculate contrast from the final semantic tokens using the WCAG relative-luminance formula and retain the calculation method/results in the report.
- Verify normal text >= 4.5:1; large text >= 3:1; meaningful UI component boundaries and focus indicators >= 3:1 where WCAG non-text contrast applies.
- Test actual foreground/background combinations for body text, muted text, links, buttons, button labels, placeholders, validation messages, badges, selected items, hover/focus/active/disabled states.
- Accent `#D9A441` is a decorative/highlight accent by default, not a text color. Do not use white small text on it unless a measured pair passes. Prefer dark text on accent surfaces or a darker tested accent for action controls.
- Verify that disabled states remain discernible while respecting applicable accessibility expectations; do not rely on opacity alone.
- Check focus-visible outline against both the component fill and adjacent surface.

### B. RTL/LTR checks
- Test the same representative components in Arabic RTL and English LTR: global navigation, service cards, course cards/progress, deal cards, buttons, breadcrumbs, forms, errors, pagination, status badges, and focus order.
- Prefer logical layout properties: `margin-inline-start/end`, `padding-inline-start/end`, `border-inline-start/end`, and `text-align: start/end`.
- Check keyboard focus order and visual reading order separately.
- Check mixed Arabic/English content, phone numbers, URLs, currency, dates, and numerals for bidirectional text behavior.
- Icons should only mirror when their meaning is directional. Never communicate status with color alone; include text and/or an icon.
- Ensure error/success messages use text labels in both languages, e.g. “حدث خطأ / Something went wrong”.

### C. Brand and product consistency
- Ensure the same semantic roles are used consistently across marketing pages and future marketplace/course/deal pages.
- Keep primary action, link, informational, and status colors distinct by semantic purpose.
- Check logo compatibility before locking the palette; logo artwork has not yet been validated against Option B.
- Do not infer brand approval from existing Webflow tokens. The existing pale green/blue values may be inherited template values.

## 3. Suggested semantic token mapping

| Token | Proposed value | Usage |
|---|---|---|
| `color-action-primary` | `#17324D` | Main buttons and key actions |
| `color-action-primary-hover` | `#10263A` | Hover/pressed action state |
| `color-surface-subtle` | `#E7EEF5` | Tinted cards/sections |
| `color-accent` | `#D9A441` | Decorative emphasis; use carefully for controls |
| `color-page-background` | `#F7F8FA` | Page background |
| `color-surface` | `#FFFFFF` | Cards/forms |
| `color-text-primary` | `#18212B` | Main text |
| `color-text-muted` | `#56616D` | Secondary text |
| `color-link` | `#155E75` | Text links |
| `color-border` | `#D5DCE3` | Borders; validate non-text contrast in context |
| `color-focus` | `#155E75` | Focus indicator; test on every adjacent surface |
| `color-status-success` | `#166534` | Success text/icon |
| `color-status-warning` | `#92400E` | Warning text/icon |
| `color-status-danger` | `#B42318` | Error text/icon |
| `color-status-info` | `#155E75` | Informational text/icon |

This is a proposed token map only. It must not be written into Webflow before a separate explicit implementation approval.

## 4. Safe migration sequence after separate approval

1. Export or record the current Webflow variable/style inventory and reference map.
2. Confirm whether a safe staging/preview route exists. If not, prepare a rollback plan and limit the first implementation to reversible, additive token creation.
3. Create semantic tokens without deleting or renaming existing variables.
4. Apply the new tokens to a small, agreed representative component set in preview/staging.
5. Run contrast, keyboard, responsive, RTL/LTR, and visual regression checks.
6. Report the exact changed styles, test results, screenshots where available, and rollback steps.
7. Wait for separate explicit publish approval. Publishing is a distinct decision and is not covered by palette selection.

## 5. Acceptance criteria

- [ ] Option B semantic token map documented.
- [ ] Contrast calculation evidence stored for all approved text/action/status pairs.
- [ ] RTL and LTR test cases documented and executed in a preview environment.
- [ ] Existing hard-coded color inventory mapped to a proposed migration list.
- [ ] No existing variable/reference deleted or renamed without an explicit migration plan.
- [ ] Founder receives a before/after change list and rollback plan before any production publish.
- [ ] Webflow remains unchanged until separate explicit implementation approval.

## 6. Current status

**Completed:** Option B selected as preferred direction; proposal and plan documented.  
**Pending:** Actual rendered RTL/LTR QA, logo review, full hard-coded-color mapping, and any implementation. These require access to a suitable preview/testing path.  
**Webflow:** No changes made; no publish performed.


## 7. Preliminary WCAG contrast calculation — 2026-11-29

**Method:** WCAG relative luminance, sRGB linearization, and contrast ratio `(Llighter + 0.05) / (Ldarker + 0.05)`. These are token-pair calculations only; they do not constitute rendered-component or full accessibility sign-off.

| Foreground / background | Ratio | Preliminary result |
|---|---:|---|
| Primary `#17324D` / white `#FFFFFF` | 13.13:1 | Passes 4.5:1 normal-text threshold |
| Primary `#17324D` / subtle `#E7EEF5` | 11.22:1 | Passes 4.5:1 |
| Hover `#10263A` / white | 15.44:1 | Passes 4.5:1 |
| Primary text `#18212B` / white | 16.26:1 | Passes 4.5:1 |
| Primary text `#18212B` / subtle | 13.90:1 | Passes 4.5:1 |
| Muted text `#56616D` / white | 6.31:1 | Passes 4.5:1 |
| Muted text `#56616D` / subtle | 5.40:1 | Passes 4.5:1 |
| Link/info `#155E75` / white | 7.27:1 | Passes 4.5:1 |
| Link/info `#155E75` / subtle | 6.21:1 | Passes 4.5:1 |
| Success `#166534` / white | 7.13:1 | Passes 4.5:1 |
| Warning `#92400E` / white | 7.09:1 | Passes 4.5:1 |
| Danger `#B42318` / white | 6.57:1 | Passes 4.5:1 |
| White button label / primary | 13.13:1 | Passes 4.5:1 |
| White button label / hover | 15.44:1 | Passes 4.5:1 |
| Dark text `#18212B` / accent `#D9A441` | 7.23:1 | Passes 4.5:1 |
| Border `#D5DCE3` / white | 1.38:1 | Does not meet 3:1 non-text threshold when used alone as a meaningful boundary |
| Accent `#D9A441` / white | 2.25:1 | Does not meet 3:1 non-text threshold; do not use alone as a meaningful control boundary or white-text background |

### Interpretation and limits

- The tested text pairs above pass the WCAG AA 4.5:1 normal-text contrast threshold.
- Accent `#D9A441` is suitable as a decorative accent with dark foreground text, but not as white small-text background or as the sole contrast boundary for an interactive component on white.
- Border `#D5DCE3` is too subtle to serve alone as the only meaningful boundary against white; use an additional shape, label, icon, or stronger border where the boundary conveys information.
- Focus `#155E75` against white is 7.27:1, but focus visibility must still be checked against every adjacent component/surface and in the actual focus-ring geometry.
- These calculations do not validate placeholders, disabled states, badges, selected states, hover/focus/active states, error fields, gradients, images, opacity, or any rendered component unless its exact foreground/background pair is listed above.
- RTL/LTR rendering, keyboard order, logo compatibility, visual regression, and the full hard-coded-color inventory remain pending.

**Status:** Preliminary token-pair contrast calculation documented. This is not final WCAG conformance approval and does not authorize Webflow changes or publishing.
