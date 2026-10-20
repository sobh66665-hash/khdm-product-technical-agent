# Khdm — Color Palette Options v0.1

**Date:** 2026-10-20  
**Status:** Recommendation for founder review only  
**Scope:** Brand palette proposal and accessibility/RTL-LTR design guidance. **No Webflow changes have been made.**

## FACT

The current Webflow palette observed during read-only inspection includes pale green `#c1e4c4`, pale blue `#c1dbe4`, near-black `#050505`, `whitesmoke`, light gray `#e7e7e9`, and a light gray value named Dark Gray (`hsla(240, 0%, 78%, 1)`). Some styles also use direct color values. The available evidence does not establish whether the green and blue are approved brand colors or inherited template choices.

Contrast figures below are calculated from the proposed HEX values using the WCAG relative-luminance contrast formula. They are design-review calculations, not a substitute for testing actual rendered components, states, opacity, images, or overlays.

## ASSUMPTION

Khdm should feel trustworthy and professional for a multi-sided services marketplace, while also supporting learning products and startup/deal listings. A palette must work across Arabic RTL and English LTR layouts without using color as the only signal for status or meaning.

## OPTION A — Green–Blue Trust

Positioning: approachable, helpful, locally relevant, and service-oriented.

| Semantic role | HEX |
|---|---|
| Primary | `#176B57` |
| Primary hover | `#115544` |
| Secondary / soft green surface | `#DDEFE7` |
| Accent | `#D97745` |
| Page background | `#F7F9F7` |
| Surface / cards | `#FFFFFF` |
| Primary text | `#17211D` |
| Muted text | `#53615B` |
| Link | `#155E75` |
| Border | `#D4DED8` |
| Success | `#166534` |
| Warning text | `#92400E` |
| Danger text | `#B42318` |
| Info | `#155E75` |

Strengths: human and welcoming; preserves a green/blue relationship to the current site while replacing pale colors as action colors.  
Trade-offs: green may feel familiar or generic in service marketplaces; orange accent needs restrained use.

## OPTION B — Navy–Teal–Amber (recommended)

Positioning: credible, professional, and scalable across services, courses, and business/deal listings.

| Semantic role | HEX |
|---|---|
| Primary | `#17324D` |
| Primary hover | `#10263A` |
| Secondary / soft blue surface | `#E7EEF5` |
| Accent | `#D9A441` |
| Page background | `#F7F8FA` |
| Surface / cards | `#FFFFFF` |
| Primary text | `#18212B` |
| Muted text | `#56616D` |
| Link | `#155E75` |
| Border | `#D5DCE3` |
| Success | `#166534` |
| Warning text | `#92400E` |
| Danger text | `#B42318` |
| Info | `#155E75` |

Strengths: strong trust and legibility; supports professional services and dealflow without feeling like a single-category product; the amber accent can draw attention to highlights and progress.  
Trade-offs: navy is common in B2B brands; amber should be an accent, not the default text color or the only indicator of a selected state.

## OPTION C — Indigo–Coral

Positioning: modern, digital-first, and more expressive.

| Semantic role | HEX |
|---|---|
| Primary | `#4338CA` |
| Primary hover / link | `#3730A3` |
| Secondary / soft indigo surface | `#E8E7FF` |
| Accent | `#E76F51` |
| Page background | `#FAF9F7` |
| Surface / cards | `#FFFFFF` |
| Primary text | `#1F2937` |
| Muted text | `#596273` |
| Border | `#D9DCE5` |
| Success | `#166534` |
| Warning text | `#92400E` |
| Danger text | `#B42318` |
| Info | `#3730A3` |

Strengths: distinctive, energetic, and suitable for a digital learning experience.  
Trade-offs: indigo can make the platform feel more like a software/SaaS product than a broad services marketplace; coral should be limited to selected highlights.

## OPTIONS COMPARISON

Scores are qualitative design hypotheses (1 = weak, 5 = strong), not user-research results.

| Criterion | A: Green–Blue | B: Navy–Teal–Amber | C: Indigo–Coral |
|---|---:|---:|---:|
| Trust / professionalism | 4 | 5 | 4 |
| Warmth / approachability | 5 | 4 | 4 |
| Distinctiveness | 3 | 3 | 4 |
| Marketplace fit | 4 | 5 | 4 |
| Courses fit | 4 | 5 | 5 |
| Business/deal listings fit | 4 | 5 | 4 |
| Ease of accessible text pairing | 4 | 5 | 5 |
| Migration complexity | 3 | 3 | 3 |

Migration complexity is similar for all options because the current site contains both named palette values and hard-coded colors; any option needs an inventory and controlled mapping rather than a global blind replacement.

## CONTRAST EVIDENCE

WCAG 2.2 AA targets: at least **4.5:1** for normal text and **3:1** for large text. Non-text controls and meaningful graphical boundaries generally need at least **3:1** against adjacent colors. These checks should be repeated on real components, including hover, focus, disabled, error, selected, and visited states.

| Palette | Foreground on background | Contrast | Result for normal text |
|---|---|---:|---|
| A | `#176B57` on `#FFFFFF` | 6.41:1 | Pass |
| A | `#176B57` on `#DDEFE7` | 5.36:1 | Pass |
| A | `#17211D` on `#F7F9F7` | 15.61:1 | Pass |
| A | `#53615B` on `#FFFFFF` | 6.50:1 | Pass |
| A | `#155E75` on `#FFFFFF` | 7.27:1 | Pass |
| A | `#FFFFFF` on `#176B57` | 6.41:1 | Pass |
| A | `#FFFFFF` on `#B45309` (dark amber alternative) | 5.02:1 | Pass |
| B | `#17324D` on `#FFFFFF` | 13.13:1 | Pass |
| B | `#17324D` on `#E7EEF5` | 11.22:1 | Pass |
| B | `#18212B` on `#F7F8FA` | 15.30:1 | Pass |
| B | `#56616D` on `#FFFFFF` | 6.31:1 | Pass |
| B | `#155E75` on `#FFFFFF` | 7.27:1 | Pass |
| B | `#FFFFFF` on `#17324D` | 13.13:1 | Pass |
| B | `#FFFFFF` on `#92400E` (warning text background) | 7.09:1 | Pass |
| C | `#4338CA` on `#FFFFFF` | 7.90:1 | Pass |
| C | `#4338CA` on `#E8E7FF` | 6.51:1 | Pass |
| C | `#1F2937` on `#FAF9F7` | 13.95:1 | Pass |
| C | `#596273` on `#FFFFFF` | 6.14:1 | Pass |
| C | `#3730A3` on `#FFFFFF` | 9.93:1 | Pass |
| C | `#FFFFFF` on `#4338CA` | 7.90:1 | Pass |
| C | `#FFFFFF` on `#9A3412` (dark coral alternative) | 7.31:1 | Pass |

**Accent caution:** The accent colors `#D9A441` and `#E76F51` are not approved for small white text without separate contrast validation. Prefer dark text on light accent surfaces, or use a tested darker shade for text-bearing buttons. Color values alone do not prove focus rings or component borders pass non-text contrast.

## RTL / LTR SUPPORT

The palette itself is direction-neutral. Direction support must be validated in the component/layout system.

- Use logical CSS properties such as `margin-inline-start`, `padding-inline-end`, `border-inline-start`, and `text-align: start`; avoid hard-coded left/right assumptions.
- In Arabic RTL, verify navigation order, breadcrumbs, form labels/errors, icons paired with text, cards, course progress, pagination, and focus order.
- In English LTR, verify the same components mirror correctly without duplicated or reversed content.
- Do not mirror directional symbols that are not directional (e.g. brand marks); mirror only icons whose meaning changes with direction.
- Maintain visible keyboard focus with a high-contrast outline and adequate offset in both directions.
- Use text/icon/shape plus color for status (e.g. “مكتمل / Complete”), never color alone.
- Test mixed Arabic/English strings, phone numbers, prices, dates, and URLs using appropriate bidi isolation where needed.
- Contrast calculations are the same in RTL and LTR; layout and focus order still require manual visual and keyboard testing.

## RECOMMENDATION

Recommend **Option B — Navy–Teal–Amber** as the first candidate for founder review. It provides the strongest broad professional positioning across services, learning, and business listings, with high-contrast text pairings. This is a design recommendation, not a decision or implementation authorization. Option A is the warmer alternative if the desired brand personality is more community-oriented; Option C is the more expressive alternative if Khdm prioritizes a digital-learning feel.

## DECISION NEEDED

Founder to choose one:
- **A:** Green–Blue Trust
- **B:** Navy–Teal–Amber (recommended)
- **C:** Indigo–Coral
- **Revise:** request a different direction or adjustments

Even after a palette is chosen, the current instruction is to make **no Webflow changes until explicit approval of implementation**.

## IMPLEMENTATION PLAN (only after approval)

1. Confirm the selected palette and the allowed implementation scope.
2. Inventory Webflow variables and every high-impact hard-coded color; map old-to-new roles.
3. Create semantic tokens additively and preserve existing variables/references.
4. Update a limited set of representative components in a safe preview/staging path, if available.
5. Run contrast checks for text, links, buttons, forms, status, focus, hover, disabled, and error states.
6. Test representative pages in Arabic RTL and English LTR, desktop and mobile.
7. Report screenshots/evidence and remaining gaps for review.
8. Publish only after a separate explicit publishing approval.

## LIMITATIONS

- This is a proposal, not a full accessibility audit.
- Contrast figures cover the listed solid HEX pairs only; opacity, gradients, imagery, overlays, browser rendering, and actual component boundaries require additional checks.
- No Webflow styles, variables, pages, content, or publishing settings were changed while preparing this report.
