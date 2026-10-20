# Khdm Existing-State Gap Analysis — Read-only Baseline

**Checked:** 2026-10-20  
**Status:** Initial evidence snapshot; not a full application audit.  
**Constraint:** Read-only inspection only. No Webflow edits, publishing, Lovable edits, integrations, or configuration changes were performed.

## Executive summary

The connected Webflow account exposes one site named **خدمة** (`khdm`), but the available page inventory strongly indicates it remains based on a cleaning-services Webflow template. The accessible Lovable workspaces did not expose a project named Khdm/خدمة; projects found included Loqta and a separate Founder Pipeline CRM. Therefore, the actual Khdm application source and deployed runtime have not yet been identified in the connected tools.

**Recommendation:** Keep Webflow as a marketing site as previously decided; do not attempt to turn the template into the marketplace app until the real application source and integration plan are identified.

## Evidence table

| Area | Observed fact | Status | Implication / next step |
|---|---|---|---|
| Webflow site | Site ID `6abbcbc917f0599f0c9eff65`, display name `خدمة`, short name `khdm` | Verified | Use this site as the marketing-site reference only |
| Custom domains | No custom domains returned | Verified in current connection | Confirm intended production domain with founder; no change made |
| Locale | Primary locale reports English; locale is disabled in site metadata; no secondary locales returned | Verified in current connection | Arabic/English live localization is not verified; inspect design and localization setup before promising bilingual functionality |
| Timezone | Site metadata reports `Asia/Manila` | Verified in current connection | Confirm whether intentional; do not change without approval |
| Site pages | 14 pages returned, including home, Services, About, Contact, Blog, Terms & Conditions, Privacy Policy, and template utility pages | Verified | Inventory is marketing-template shaped, not evidence of a complete marketplace application |
| Template signals | SEO descriptions/titles on Services, About, Blog, Terms, Privacy and other pages reference “Cleaners” / cleaning-service Webflow template | Verified | Replace/template adaptation requires founder-approved marketing scope; no edits made |
| Webflow publishing | Page records show `shouldPublish: true`; no custom domains returned by site details | Observed metadata only | This does not prove current live deployment or that recent edits were published; verify publication state separately before launch decisions |
| Lovable workspaces | Three accessible workspaces; project listings include Loqta, Loqta Finance Hub, fashion marketplace projects, and Founder Pipeline CRM, but no Khdm/خدمة project | Verified within connected workspaces | Actual Khdm app may be in another account/workspace/repository or not yet built; ask founder for the correct project URL/ID or repository |
| GitHub | Search of installed repositories for “khdm” returned the four private agent repositories, not an identifiable marketplace application repository | Verified within installed-repository search | Need actual app repo or source location for code-level audit |
| Authentication / database / payments / file storage | Not inspected because application project/source was not identified | Unverified | Do not claim these capabilities exist; obtain access and perform read-only review |
| Courses / certificates | No application-level evidence inspected | Unverified | Compare against PRD only after source/runtime is identified |
| Project sale / equity dealflow | No application-level evidence inspected | Unverified | Keep fee and deal workflows as draft requirements pending technical and legal review |

## Current state vs PRD

| Capability | Current evidence status |
|---|---|
| Marketing landing page | Present in Webflow page inventory |
| Services marketplace search/listing backend | Unverified |
| Provider registration and dashboard | Unverified |
| Role-based server-side authorization | Unverified |
| Paid course catalog, lessons and progress | Unverified |
| Paid media protection and course checkout | Unverified |
| Instructor project grading and certificate verification | Unverified |
| Project/business sale and equity listings | Unverified |
| Confidential investor diligence room | Unverified |
| Multi-country account, currency and payment support | Unverified |
| Arabic/English app UX and RTL | Unverified |
| Audit logging, backups and monitoring | Unverified |

## Risk register

1. **Critical — Wrong project/source:** Product work may be planned against a marketing site rather than the actual application. Mitigation: identify the authoritative app URL, Lovable project ID, GitHub repository, or owner workspace before any implementation.
2. **High — Template content may misrepresent the product:** Cleaning-template SEO text remains on several Webflow pages. Mitigation: keep site unpublished or marketing-only until founder approves content and publishing plan; this report does not determine current public availability.
3. **High — Localization uncertainty:** Site metadata indicates English primary locale disabled and no secondary locale. Mitigation: validate actual locale settings and design before making bilingual launch claims.
4. **High — Country/payment readiness unknown:** No verified country-specific payments, payouts, identity checks, taxes, or data-residency evidence. Mitigation: country-by-country capability and legal review.
5. **High — Sensitive dealflow controls unknown:** No verified authorization, access grants, document expiry, or audit trail. Mitigation: do not store or expose confidential deal documents until access controls are tested.
6. **Medium — Timezone mismatch risk:** `Asia/Manila` appears in site metadata. Mitigation: confirm intended timezone before scheduling or interpreting date/time-sensitive operations.

## Required inputs to continue the technical audit

- The authoritative Khdm application URL or Lovable project ID (if an app exists).
- The app's GitHub repository URL (if code is managed in GitHub).
- Confirmation whether Webflow is only the marketing site, as previously planned.
- First intended operational country and whether the first release is services-only or includes courses/dealflow.

## Next safe action

Once the actual app source is identified, inspect project metadata and source files read-only, then produce a line-by-line **Existing / Partial / Missing / Unverified** matrix against PRD v0.1. No production changes, publishing, payments configuration, or external communication are authorized by this report.
