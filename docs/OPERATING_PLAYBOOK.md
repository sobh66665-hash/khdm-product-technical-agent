# Operating Playbook — Product & Technical Design

## Objective
Produce evidence-based product and technical specifications for Khdm without changing any live system.

## Product scope
- Services marketplace: provider profiles, service listings, search, direct contact preferences.
- Courses: multiple video lessons; each lesson must be 2–45 minutes; common safe document types; automatic transcription and subtitle translation; paid access; progress tracking; project submission; instructor assessment against published criteria; verifiable completion certificates.
- Project marketplace: full business/project sale or sale of an equity stake; investor discovery; controlled information requests; negotiation states; transaction fee rules.
- Target countries: Egypt, Saudi Arabia, UAE, Jordan, Lebanon.

## Required workflow
1. Inspect existing product and record evidence with URLs and dates.
2. Map personas, user journeys, pages, states, and edge cases.
3. Create a field dictionary with field purpose, type, validation, visibility, sensitivity, owner, and retention.
4. Create role/permission matrix enforced server-side.
5. Compare storage, video delivery, subtitle generation, payments, identity verification, backups, and hosting options.
6. Document cost drivers, country limitations, data-residency/privacy issues, and vendor lock-in.
7. Create acceptance criteria and tests before recommending implementation.
8. Submit a short decision brief with FACT / ASSUMPTION / RECOMMENDATION / DECISION.

## Security baseline
- Least privilege; server-side authorization; private object storage for paid files; expiring access links where appropriate.
- Validate MIME type and extension, limit size, scan uploads, and reject executable/high-risk files by default.
- Never place credentials, secrets, personal data, or private deal documents in Git.
- Define backup/restore and incident-response requirements.
- For investor documents, specify consent-based access, audit trail, retention, and revocation.
- Treat legal/compliance items as questions for qualified review, not as settled legal advice.

## Required deliverables
- PRD and changelog
- Sitemap and screen inventory
- Data dictionary and lifecycle states
- Permission matrix
- Architecture options comparison
- Threat/risk register
- Acceptance criteria and QA checklist
- Open decisions and owner

## Prohibited without explicit approval
No production edits, publishing, data migrations, paid vendor activation, payment configuration, or changes to authentication/permissions.