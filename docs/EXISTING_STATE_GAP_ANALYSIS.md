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


---

## Founder clarification and scope correction — 2026-10-20

The founder explicitly confirmed that **the current Khdm product source is Webflow only**. The earlier possibility that a separate Lovable app might exist should not be treated as an outstanding source-location question. For the current audit, Webflow is the only identified product source.

### Updated product-state conclusion

- **FACT:** The current identified implementation is the Webflow site described in this report.
- **FACT:** The site inventory contains 14 pages, including the home page, Services, About, Contact, Blog, Privacy Policy, Terms & Conditions, and template utility pages.
- **FACT:** Several pages retain SEO metadata referencing the “Cleaners” Webflow template.
- **FACT:** Site metadata reports no custom domains, primary English locale disabled, no secondary locales, and timezone `Asia/Manila`.
- **FACT:** The connected Webflow metadata does not establish the existence of marketplace application functionality such as user accounts, provider dashboards, course purchases, secure learner video access, project-sale workflows, or a confidential investor room.
- **ASSESSMENT:** Based on the available evidence, the current Webflow source is best classified as a marketing-site/template implementation, not a verified full marketplace implementation.
- **UNVERIFIED:** Page visual content, forms and their destinations, CMS records and collection schemas, custom code, integrations, hosting/publication state, authentication, payment processing, data storage, security controls, and real visitor journeys were not exhaustively inspected in this read-only pass. Do not mark these as definitely missing until their relevant Webflow/CMS/integration surfaces are checked.

### Revised gap matrix

| Requirement area | Current classification | Evidence / next check |
|---|---|---|
| Marketing landing page | Present | Home page and brand-oriented SEO metadata are listed |
| Services marketplace search and provider listings | Unverified / not evidenced | Inspect page content, CMS collections and forms; current page inventory alone does not show a working marketplace |
| Provider registration and dashboard | Unverified / not evidenced | Inspect forms, auth/integrations and any external app destinations |
| Paid courses, lessons and learner progress | Unverified / not evidenced | No course-specific pages appear in the returned page inventory; inspect CMS and integrations before declaring absent |
| Checkout and paid-media access control | Unverified / not evidenced | Inspect payment integrations and access-protection mechanism |
| Instructor grading and certificate verification | Unverified / not evidenced | No supporting implementation evidence found in the inspected metadata |
| Project sale / equity listings | Unverified / not evidenced | Inspect CMS and custom integrations for listing and inquiry workflows |
| Confidential investor due diligence | Unverified / not evidenced | Requires evidence of authenticated access grants, private file storage and access logs |
| Arabic / English application UX and RTL | Gap indicated in site settings | Primary English locale is reported disabled and no secondary locale is returned; inspect Designer/localization settings before final conclusion |
| Legal/policy pages | Pages present; content not validated | Privacy Policy and Terms & Conditions exist, but their text and legal suitability have not been reviewed |
| Domain and launch readiness | Not established | No custom domain returned; current public/live status was not proven by this metadata query |
| Database, backups, monitoring and audit logs | Unverified | Determine whether external systems are connected and inspect them read-only |

### Next safe execution step

Continue a read-only Webflow audit by inspecting available page details, CMS collections/fields/items, forms, assets, and integrations where the connector supports it. Produce an evidence-backed page-by-page checklist and distinguish **Present / Partial / Missing / Unverified**. Do not change page settings, content, locale, domain, custom code, integrations, or publication state. Do not publish.

This section supersedes the earlier request for a Lovable project URL: the founder has confirmed Webflow-only as the current source.


## Additional read-only inspection results — 2026-10-20

### CMS, forms, scripts, and page content

- **CMS collections:** The site exposes one CMS collection, `Blog Posts`. No collections for service providers, professional service listings, courses, lessons, learners, projects, businesses, or investor inquiries were returned.
- **Forms:** Webflow `list_forms` returned zero form definitions. Form submissions were intentionally not queried because they may contain personal data.
- **Custom code/scripts:** No registered scripts were returned. Site-level freeform head and footer code blocks were both empty.
- **Homepage element tree:** The hero copy describes an Arabic professional-services platform. The primary “ابدأ الآن” button is configured to open an external URL on a `manus.computer` domain in a new tab. This destination is a material integration/ownership dependency and must be verified by the founder before the site is treated as a working product entry point. The destination was read only; it was not opened or changed.
- **Services page element tree:** The visible page heading is “Services”; supporting copy and service cards explicitly promote “Expert Cleaning”, “Home Cleaning”, “Recurrent Cleaning”, “Office Cleaning”, and “General Cleaning”. This is direct evidence that the Services page still contains cleaning-template content rather than the professional service categories described in the Khdm PRD.
- **Page metadata:** The site has a single Blog Posts collection and the page inventory contains template utility pages. This is not proof that no external services exist, but no evidence of marketplace data structures or transaction flows was found in the inspected Webflow surfaces.

### Revised evidence-based classification

| Capability | Classification after inspection | Basis |
|---|---|---|
| Brand/marketing homepage | Present | Homepage element tree contains Khdm Arabic headline and professional-services description |
| Services content aligned to Khdm marketplace | Partial / currently misaligned | Services page contains English cleaning-service copy and cleaning offerings |
| Primary homepage CTA routing | Present but dependency unverified | CTA opens external `manus.computer` URL; destination ownership and purpose unknown |
| CMS for blog posts | Present | One `Blog Posts` collection |
| CMS for service listings/providers | Not evidenced; likely missing from current Webflow CMS | Only Blog Posts collection returned; external data source remains unverified |
| Webflow forms | Missing from current Webflow form inventory | Zero form definitions returned |
| Site-level custom scripts | Missing from current Webflow script inventory | Zero registered scripts and empty site head/footer code |
| Course/lesson/learner schema | Not evidenced; likely missing from current Webflow CMS | No relevant CMS collections returned |
| Project-sale/equity/investor schema | Not evidenced; likely missing from current Webflow CMS | No relevant CMS collections returned |
| Private authenticated user dashboards and access control | Unverified | Cannot infer security/auth absence solely from Webflow CMS inventory |
| Payments, video hosting, translation, certificates | Unverified | No connected vendor or implementation evidence inspected in this pass |

### Prioritized findings

1. **P0 — Verify homepage CTA destination.** Confirm whether the external `manus.computer` URL is the intended current app, a temporary prototype, or obsolete. Do not assume it is safe/current; no link was opened.
2. **P1 — Services page mismatch.** The Services page currently presents cleaning services, conflicting with Khdm's professional-services marketplace positioning.
3. **P1 — No marketplace CMS evidence.** The only returned collection is Blog Posts. Provider/service listings, courses, and dealflow have no visible CMS structure in the inspected site.
4. **P1 — No Webflow form definitions.** Lead capture or service/investor inquiry paths are not evidenced by Webflow forms; an external form/backend remains possible but unverified.
5. **P2 — Localization and domain metadata.** Confirm intended locale, timezone, and domain before a launch-readiness decision.
6. **P2 — Legal-page content review.** Privacy and Terms pages exist but require content and jurisdiction review; their existence does not establish legal adequacy.

### Audit boundary

This was a read-only metadata and element-tree inspection. No form submissions, customer records, or private data were retrieved. No content, link, code, locale, domain, integration, CMS item, or publishing setting was changed. The report is an evidence-based gap assessment, not a security penetration test or full external-destination audit.
