# Khdm — Ordered Execution Plan v0.1

**Date:** 2026-10-20  
**Status:** Working order for founder review  
**Operating mode:** Read-only discovery and documentation. No Webflow edits, publishing, integrations, payment setup, or external outreach without separate explicit approval.

## Guiding decision

The currently identified Khdm source is the Webflow site. Treat it as the current website/source for inspection, but do not assume it is a complete marketplace application. Keep the product PRD as a target-state specification and label implementation evidence honestly.

## Priority order

### P0 — Confirm scope and protect against wrong implementation
1. **Keep a clear source-of-truth statement:** Webflow is the only confirmed current Khdm source. Do not ask again for a Lovable URL unless the founder changes this fact.
2. **Finish read-only Webflow inventory:** inspect page trees, style variables, CMS schema/items, assets, forms and integration surfaces that are available. Do not read personal form submissions unless separately needed and approved.
3. **Verify external CTA destination:** the Home page's “ابدأ الآن” link points to `manus.computer`. Record destination details and purpose only after founder approval to open/test the external destination; do not edit it.
4. **Maintain the gap matrix:** classify each requirement as Present / Partial / Missing / Unverified, with evidence and date. Do not classify backend functionality as missing based only on page inventory.

### P1 — Brand and UX decisions before redesign
5. **Color policy review:** read `COLOR_POLICY_REVIEW_v0.1.md`; founder must confirm whether pale green `#c1e4c4` and pale blue `#c1dbe4` are intentional brand colors or template leftovers.
6. **Agent review and contrast matrix:** Product & Technical Design Agent to inventory hard-coded colors, semantic token candidates, contrast ratios, and states. Tracked in GitHub issue #1. This is pending agent/founder review; opening the issue does not mean an independent agent has completed it.
7. **Approve design direction:** confirm logo/brand reference, Arabic-first RTL and English LTR, typography, and whether one design system should cover both the marketing site and future marketplace.
8. **Finalize UX scope:** decide first pilot country and first release boundary (services-only vs. courses and/or dealflow). This affects navigation, content, localization, payment and compliance work.

### P2 — Product specification and feasibility
9. Complete user journeys and screen inventory for the approved MVP.
10. Complete data dictionary, role/permission matrix, privacy/data lifecycle, and audit-event requirements.
11. Compare implementation options for authentication, listings/search, payments, paid video/file protection, instructor grading/certificates, and confidential dealflow.
12. Validate country-specific payment, identity, tax, privacy and legal dependencies with qualified providers/advisers; do not treat draft fee concepts as approved policies.
13. Create acceptance criteria, test plan, accessibility checklist, backup/restore plan, and risk register.

### P3 — Implementation planning, only after decisions
14. Prepare a staged implementation plan with estimate, dependencies, rollback approach, and test environment.
15. Obtain explicit approval for a named change set.
16. Implement in a non-production/staging context where possible; verify mobile, RTL/LTR, contrast, permissions, and end-to-end flows.
17. Present evidence and request separate approval before any production publish or customer-facing activation.

## Immediate next action

Continue read-only inventory and update the gap report. In parallel, ask the Product & Technical Design Agent to complete the color-token and contrast review in GitHub issue #1. The founder's only immediate brand decision is whether the current green/blue palette is intentional; no live changes are needed to make that decision.
