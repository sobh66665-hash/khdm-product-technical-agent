# Khdm — Color Policy Review v0.1

**Date:** 2026-10-20  
**Status:** Draft recommendation — NOT an approved brand decision  
**Source inspected:** Webflow site `khdm`, read-only style and variable inventory  
**Safety:** No Webflow styles, variables, pages, or publishing settings were changed.

## 1. Evidence — current Webflow color tokens

| Token | Current value | Current interpretation |
|---|---|---|
| Primary | `#c1e4c4` | Pale green; likely template accent/surface |
| Secondary | `#c1dbe4` | Pale blue; likely secondary accent/surface |
| Black | `#050505` | Near-black text/background |
| White | `whitesmoke` | Off-white surface/text |
| Light Gray | `#e7e7e9` | Light neutral surface |
| Dark Gray | `hsla(240, 0%, 78%, 1)` | Despite its name, this is a light/mid gray |
| Other | `transparent` | Utility value |

Observed style references include `Button`, `Button Subscribe`, `Background Primary`, `Background Secondary`, `Navbar`, `body`, and message styles. Some styles also use hard-coded colors such as `#050505`, `whitesmoke`, and a pink/red `hsla(0, 100%, 73.33%, 1)`. This indicates the current site has a mix of variables and hard-coded values rather than a verified, complete semantic design-token system.

## 2. Review findings

- **FACT:** The Webflow variable collection is named `default`; the available color tokens match a generic template palette.
- **FACT:** The two accent colors are very light. They can work for tinted panels or decorative accents, but should not be used as small text or as the sole fill for primary actions without a contrast check.
- **FACT:** `Dark Gray` is named as a dark color but its value is approximately a light gray. The name/value mismatch can confuse future design work.
- **FACT:** At least some color uses are hard-coded rather than token-based.
- **NOT VERIFIED:** No approved Khdm brand guideline, logo-color specification, or explicit founder-approved palette was found in the inspected Webflow variables and style records.
- **NOT VERIFIED:** Full WCAG contrast compliance has not been measured across every foreground/background/state combination.

## 3. Provisional policy recommendation

This policy is for review only. Do not apply it to the Webflow site until the founder approves the brand palette and implementation scope.

1. **Use semantic tokens, not raw color values in components.** Define roles such as `color-text-primary`, `color-text-muted`, `color-surface`, `color-surface-subtle`, `color-border`, `color-action-primary`, `color-action-primary-hover`, `color-focus`, `color-success`, `color-warning`, and `color-danger`.
2. **Text and accessibility first.** Use a dark foreground on pale backgrounds and verify contrast for normal text (target at least 4.5:1) and large text (target at least 3:1). UI boundaries and focus indicators should meet applicable non-text contrast requirements. Do not assume the pale green or pale blue passes for text.
3. **Keep primary actions unmistakable.** A primary button must have a verified foreground/background contrast pair, plus visible hover, focus-visible, disabled, and pressed states. Do not use the same color to communicate unrelated statuses.
4. **Treat current pale green and pale blue as provisional surfaces/accents.** They may be retained only if founder-approved and contrast checks support their intended use. They are not confirmed brand colors.
5. **Use semantic status colors separately from brand colors.** Success, warning, error, and informational states need distinct tokens and must not rely on color alone; include text/icon labels.
6. **Normalize names and values.** Rename or replace the `Dark Gray` token only after approval, because its current value is light gray. Avoid a live rename that could break references.
7. **Centralize values.** Replace hard-coded colors with semantic tokens in a controlled future design-system pass; first inventory references and test all breakpoints/states.
8. **RTL and bilingual parity.** Colors, focus indicators, errors, and selected states must remain equally clear in Arabic RTL and English LTR layouts.
9. **Test before implementation.** Create a contrast matrix for every text/action/status pair, inspect desktop/tablet/mobile and hover/focus/disabled states, then run a visual regression check.
10. **No changes without approval.** This review does not authorize edits, publishing, or changing Webflow variables.

## 4. Recommended decision gate

Before adopting a final palette, the founder should approve:
- Brand direction and whether the current green/blue are intended brand colors or leftover template colors.
- Whether the same palette must cover the Webflow marketing site and the future marketplace product.
- The semantic token names and contrast-checked values.
- Whether a designer/brand reference exists that should override this provisional recommendation.

## 5. Ordered next steps

| Order | Work item | Owner | Output / gate |
|---|---|---|---|
| 1 | Confirm whether current green/blue are intentional Khdm brand colors | Founder + Product/Technical Design Agent | Explicit palette decision; no site edits |
| 2 | Inventory all current styles, variables, hard-coded colors, and component states | Product/Technical Design Agent | Color usage map |
| 3 | Draft semantic design tokens and a contrast matrix | Product/Technical Design Agent | Proposed token table with contrast ratios |
| 4 | Review Arabic RTL and English LTR, responsive states, and accessibility | Product/Technical Design Agent | QA checklist and findings |
| 5 | Present final recommendation for founder approval | Agent | Decision brief; implementation remains blocked |
| 6 | Only after approval, create a staging/branch implementation plan | Agent + Founder | Rollback plan and test scope |
| 7 | Apply changes and publish only after separate explicit approval | Founder approval required | Verified QA and release record |

## 6. Overall recommendation

**Do not change colors yet.** First decide whether the current pale green/blue are genuinely Khdm brand colors or inherited template colors. The current palette can be organized into semantic tokens, but the exact brand direction should not be guessed.


## 7. Palette options report

A separate comparison has now been prepared for founder review: [COLOR_PALETTE_OPTIONS_v0.1.md](./COLOR_PALETTE_OPTIONS_v0.1.md). It compares three directions, provides proposed semantic HEX tokens, calculated contrast ratios for representative pairs, RTL/LTR QA requirements, and an implementation plan. Its recommended candidate is Option B (Navy–Teal–Amber), but this is **not** an approved brand decision.

**Execution gate remains unchanged:** no Webflow variables, styles, pages, or publishing settings may be changed until the founder explicitly approves implementation.
