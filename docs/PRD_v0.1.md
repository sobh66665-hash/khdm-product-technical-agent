# Khdm Product Requirements Document (PRD) — v0.1 Draft

**Status:** Draft for founder review  
**Prepared:** 2026-10-20  
**Scope:** Product specification only; no live-system changes authorized.

## 1. Evidence and confidence

- **FACT:** The agent repository defines three product areas: professional services, paid courses, and startup/project sale or equity-stake listings.
- **FACT:** Target markets are Egypt, Saudi Arabia, UAE, Jordan, and Lebanon. This is a target-market list, not confirmation that launch, payments, or legal operation are available in every country.
- **FACT:** The current task context says the existing Webflow site is a marketing/template site, not a verified complete marketplace application.
- **GAP:** The actual application source, live user journeys, database schema, hosting setup, payment-provider status, and current authentication/authorization rules have not been inspected in this task. This PRD is therefore a baseline draft, not an audit of the live product.
- **ASSUMPTION:** A mobile-first, Arabic-first experience with RTL support is the initial UX priority; English is also required.
- **DECISION NEEDED:** Confirm which country is the first operational pilot and which functions are in the first release.

## 2. Product vision

Build a multilingual marketplace where people can discover and offer professional services, purchase structured courses, and explore verified project/business opportunities. Keep the three domains clearly separated in navigation and permissions while allowing a shared account where practical.

## 3. Personas

1. **Visitor / buyer:** Searches services, reviews providers, contacts them directly, or purchases a course.
2. **Service provider:** Creates a public profile, publishes service listings, maintains availability/contact details, and manages inquiries received through direct channels.
3. **Instructor:** Publishes course materials, defines assessment criteria, reviews learner projects, and issues completion certificates when requirements are met.
4. **Learner:** Purchases a course, watches lessons, downloads permitted materials, submits a project, and checks assessment/certificate status.
5. **Project owner / seller:** Creates a project or business listing, chooses full sale or equity stake, controls confidential information, and responds to qualified inquiries.
6. **Investor / buyer:** Browses opportunities, requests additional information, and records interest without receiving confidential material automatically.
7. **Moderator / operations administrator:** Reviews reports and listings, handles abuse, and manages disputes within explicitly granted permissions.
8. **Platform administrator:** Manages configuration and access with least privilege and auditable actions.

## 4. Product areas and MVP boundaries

### A. Professional services marketplace

**MVP capabilities**
- Browse and search service categories and listings.
- Filter by country/city and relevant service attributes.
- View provider profile, service details, indicative pricing where supplied, languages, and contact preferences.
- Provider registration and profile/listing creation and editing.
- Direct contact through provider-approved phone/WhatsApp/external channels; no in-app chat assumed for MVP.
- Report listing/profile and moderation workflow.

**Acceptance criteria**
- Search results respect selected country and available filters.
- Public pages expose only fields explicitly marked public.
- Contact links are validated and presented safely.
- A provider can edit only their own profile/listings; authorization is enforced server-side.

### B. Paid courses and training

**MVP capabilities**
- Instructor profile and course landing page with price, language, learning outcomes, prerequisites, lesson list, assessment rubric, and refund/terms information.
- Multiple video lessons; each lesson duration must be 2–45 minutes.
- Course attachments in an allowlisted set of common document formats, with file-size limits.
- Paid enrollment and access control after confirmed payment.
- Lesson progress, project submission, instructor assessment against published criteria, and certificate status.
- Certificate validation page or unique verification code; certificate wording must not imply external accreditation unless independently verified.

**Acceptance criteria**
- A learner cannot access paid media merely by guessing a URL.
- Lesson duration and upload restrictions are validated on the server.
- The assessment rubric is visible before project submission.
- Certificate issuance requires defined completion and assessment conditions and leaves an audit record.
- Automatic transcription/subtitle translation is a **candidate capability** until supported languages, accuracy, cost, and vendor availability are verified.

### C. Projects, startups, and business opportunities

**MVP capabilities**
- Listing type: full sale or equity-stake sale.
- Public teaser fields separated from confidential diligence materials.
- Seller identity/authority checks proportionate to transaction risk, subject to legal review.
- Investor interest request, seller approval/rejection, controlled Q&A, and access log for confidential files.
- Listing states: Draft → Submitted → Under Review → Published → Paused/Closed/Rejected.
- Inquiry states: Submitted → Screening → Seller Review → Access Approved/Declined → Due Diligence → Negotiation → Closed/Withdrawn.

**Fee concept — not yet approved as enforceable policy**
- Proposed fee: 2.5% of transaction value.
- Proposed minimum total fee: USD 40 for transactions below USD 1,600.
- Proposed split: 50% upfront, minimum USD 20, and the balance on completion.
- **GAP:** Define the fee calculation for equity sales, cancellations, failed deals, refunds, currency conversion, taxes, escrow/collection, and evidence of closing. Obtain qualified legal and tax review before implementation or public claims.

**Acceptance criteria**
- Confidential files are inaccessible until explicit seller authorization and are logged.
- Listing owner can revoke access where technically and legally appropriate.
- Platform records material state changes and fee-related events.
- No automatic promise of deal completion, investor commitment, valuation accuracy, or legal verification.

## 5. Shared account, country, language, and currency

- Arabic and English interface; Arabic screens support RTL layout.
- Country and city are explicit structured fields, not inferred from currency.
- Store monetary values with amount and ISO currency code; do not silently convert or combine currencies.
- Display timezone-aware timestamps and localize date/number formats.
- Country availability for payments, identity checks, payouts, taxes, and data residency must be validated before each country is enabled.
- Prefer a country pilot over assuming all five markets can launch together.

## 6. Initial screen inventory

| Area | Screen | Primary actions | Access |
|---|---|---|---|
| Shared | Home / choose marketplace area | Enter services, courses, or projects | Public |
| Shared | Sign up / sign in / recovery | Create and access account | Guest |
| Shared | Account & country/language settings | Update preferences and contact details | Authenticated |
| Services | Category/search results | Search, filter, open listing | Public |
| Services | Provider profile & service detail | View services, report, contact externally | Public |
| Services | Provider dashboard | Manage profile and listings | Provider |
| Services | Create/edit service | Save draft, preview, submit | Provider |
| Courses | Course catalog/search | Filter and view course | Public |
| Courses | Course detail/checkout | Review terms and purchase | Public / buyer |
| Courses | Learning player | Watch lessons, download allowed files, track progress | Enrolled learner |
| Courses | Project submission | Upload/link work and submit | Enrolled learner |
| Courses | Instructor course editor | Manage lessons, resources, rubric, pricing | Instructor |
| Courses | Assessment workspace | Review submission, score, feedback, certificate decision | Instructor |
| Projects | Opportunity directory/detail | Browse public teaser, request information | Public / investor |
| Projects | Seller listing wizard | Create full-sale/equity listing and manage documents | Seller |
| Projects | Investor inquiry workspace | Submit questions and track requests | Investor / seller |
| Projects | Restricted diligence room | Access approved files and Q&A | Approved parties only |
| Shared ops | Report/moderation queue | Review reports, restrict content, record decision | Moderator |
| Shared ops | Admin & audit log | Manage roles, review actions and events | Authorized admin |

## 7. Core data entities (initial)

- User, Role, RoleAssignment, Country, City, LanguagePreference
- ProviderProfile, ServiceCategory, ServiceListing, ContactChannel, ListingReport
- InstructorProfile, Course, CourseSection, Lesson, CourseAsset, Enrollment, PaymentAttempt, LessonProgress
- ProjectSubmission, AssessmentRubric, AssessmentCriterion, Assessment, Certificate, CertificateVerification
- OpportunityListing, Ownership/AuthorityEvidence, ConfidentialDocument, InvestorInquiry, InquiryMessage, AccessGrant, AccessAuditEvent
- FeeRule (versioned), TransactionRecord, Refund/DisputeRecord
- ModerationCase, AdminAuditEvent, ConsentRecord

**Data rules:** define owner, purpose, sensitivity, validation, retention, deletion/export path, and public/private visibility for every field before schema implementation. Keep payment-card data with a compliant payment provider; do not store secrets in application records or Git.

## 8. Permission principles

- Deny by default; enforce authorization on the server for every private record and file.
- Users may edit only records they own or are explicitly delegated to manage.
- Instructors access learner submissions only for their courses.
- Investors see public teaser data by default; seller-approved grants are required for confidential materials.
- Moderators and administrators receive separate, auditable permissions; avoid shared admin accounts.
- Record access grants, revocations, certificate issuance, moderation actions, and transaction-fee changes.

## 9. Non-functional requirements and security

- Mobile-first responsive design; accessible contrast, keyboard navigation, and clear validation errors.
- Arabic RTL and English LTR layouts tested across key journeys.
- Upload protection: MIME/extension allowlist, size limits, malware scanning, private storage for restricted content, and safe download headers.
- Rate limiting and abuse controls for authentication, search, contact links, and inquiry submission.
- Backups with documented restore tests; incident response and audit-log retention.
- Privacy notices, consent, retention, deletion, and cross-border data handling reviewed per country.
- Payment webhooks verified server-side and made idempotent; enrollment and paid access rely on confirmed payment status.
- Performance targets and service-level objectives to be defined after stack and baseline are known.

## 10. Vendor/architecture investigation (not selected)

Compare options for:
- Application hosting and database
- Object storage and video streaming
- Subtitle/transcription/translation
- Payments and country-specific settlement
- Identity/business verification
- Email/SMS/WhatsApp notification
- Monitoring, analytics, backups, and malware scanning

For each option, document supported countries, Arabic support, data location, security controls, expected cost drivers, transaction fees, scale limits, portability, and integration effort. No paid vendor should be activated as part of this draft.

## 11. Product analytics

Track at minimum:
- Search → listing view → contact click (services)
- Course view → checkout start → payment success → first lesson → completion → project submission → pass/certificate
- Project view → information request → seller approval → diligence start → completed/withdrawn
- Listing approval/rejection time, reports per listing, failed payments, access-denied events, support cases
- Break down by country, language, marketplace area, device, and acquisition source where lawful and privacy-appropriate.

Define event names, owner, retention, and consent requirements before instrumentation.

## 12. Release gates

1. Confirm first pilot country and initial marketplace area.
2. Inspect the actual app source and deployed environment read-only; map what already exists versus this PRD.
3. Confirm identity/account model and server-side role enforcement.
4. Verify payment, media, and file-storage capabilities by country.
5. Obtain legal/tax review for marketplace terms, paid courses/certificates, privacy, and deal fees.
6. Review screen inventory and user journeys with founder.
7. Convert approved scope into acceptance tests and a staged implementation plan.
8. Only after separate explicit approval: implement changes in a non-production branch/environment, test, and seek approval before deployment.

## 13. Open decisions

| ID | Decision | Recommended default | Owner |
|---|---|---|---|
| D-01 | First operational country | Choose one pilot before enabling multi-country operations | Founder |
| D-02 | First-release scope | Services marketplace first; treat courses and dealflow as separately gated modules unless founder chooses otherwise | Founder |
| D-03 | Account model | One account with role-based capabilities, subject to security review | Product/Founder |
| D-04 | Direct contact | Phone/WhatsApp/external channel only for initial services MVP | Founder |
| D-05 | Course certificates | Completion certificate with verifiable ID; no accreditation claim without evidence | Founder + legal reviewer |
| D-06 | Deal fee policy | Keep proposed fee as draft until legal, tax, collection, and cancellation rules are defined | Founder + legal reviewer |
| D-07 | Subtitles/translation | Treat as vendor-dependent capability pending language, quality, cost, and privacy evaluation | Technical |
| D-08 | Existing stack and app status | Read-only inspection required; currently unverified in this task | Technical |
| D-09 | Privacy/data residency | Country-by-country assessment before activation | Technical + legal reviewer |

## 14. Immediate next actions

1. Obtain read-only access to the actual Khdm application repository/project and inspect the current build, database, auth, storage, payments, and Webflow handoff.
2. Convert this baseline into a gap analysis: Existing / Partial / Missing / Unverified.
3. Review D-01 and D-02 with the founder before choosing implementation order.

**Change log**
- v0.1 (2026-10-20): Initial baseline drafted from the approved agent scope and known project context. No production systems changed.
