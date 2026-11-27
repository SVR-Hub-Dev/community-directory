# Community Directory Handbook

This handbook is the reusable source of truth for the application design and operating process. The [implementation plan](../planning/IMPLEMENTATION_PLAN.md) records the completed documentation work. The [private GitHub launch Project](https://github.com/users/SVR-Hub-Dev/projects/1) and [public launch issues](https://github.com/SVR-Hub-Dev/community-directory/issues) track work still needed before operation; the [CSV backlog](../planning/launch-backlog.csv) preserves its dated setup baseline.

## Current documents

| Document | Purpose | Status |
| --- | --- | --- |
| [Overview](overview.md) | Scope, architecture, and repository boundaries | Proposed design |
| [Data governance](governance/data-governance.md) | Canonical consolidated requirements, GOV-001 v0.1 | Draft, not adopted |
| [Responsibilities](governance/responsibilities.md) | Role appointments and authority | Draft procedure |
| [Data verification](governance/data-verification.md) | Editor procedure and publication checks | Draft procedure |
| [Publication approval](governance/publication-approval.md) | Edition review and release | Draft procedure |
| [Corrections and withdrawals](governance/corrections-and-withdrawals.md) | Changes, suppression, and incidents | Draft procedure |
| [Approval records](governance/approval-records.md) | Private register, evidence, and sign-off history | Draft procedure |
| [Editor guide](guides/editors.md) | Day-to-day verification work | Draft guide |
| [Publisher guide](guides/publishers.md) | Edition checks and approval evidence | Draft guide |
| [Hosting and backups](guides/hosting-and-backups.md) | Accounts, private storage, recovery, and repository publication | Draft guide |
| [Adoption guide](adoption/starting-a-new-directory.md) | Replication by another organisation | Draft guide |
| [Templates](templates/README.md) | Blank adaptable records | Templates, no approvals recorded |
| [Decisions](decisions/README.md) | Why the documentation is organised this way | Design decisions, not committee resolutions |

## How document control works

Markdown here is canonical. Reusable procedures explain what people must do; completed evidence stays in the operator's private records system. The application will eventually maintain listing and edition approvals, but that feature is not built yet.

Documents in `planning/archive/` are historical source drafts. Files at their former locations are redirects. The former compliance plans are reconciled in [decision 0002](decisions/0002-governance-reconciliation.md). Use GOV-001 and its linked procedures for implementation; ask the Data Custodian to resolve any conflict before adoption or publication.

For an adopted policy, record document ID, version, content hash, adoption date, resolution, and next review in the private register. A repository merge changes the draft; it does not automatically change an adopted policy. Keep an access-controlled copy of the exact adopted version until its retention period ends.

SveltePress is deferred. If added, it will render this handbook from one source, with links to the relevant software/documentation version. It will not store private evidence or serve as an approval register.
