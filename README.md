# Community Directory

A proposed open-source SvelteKit application for maintaining community information and producing A5 directory PDFs. The first implementation extends a spreadsheet proof of concept under the auspices of Snowy Valleys Resilience Hub Incorporated.

**Current status:** documentation and governance preparation. The application, database, approval workflow, hosting, and public directory have not been implemented. Governance documents are drafts; no committee adoption, listing permission, or launch approval is implied.

## Start here

- [Handbook and document status](docs/README.md)
- [Recorded implementation plan and progress](planning/IMPLEMENTATION_PLAN.md)
- [Live launch Project](https://github.com/users/SVR-Hub-Dev/projects/1) (private; authorised account required)
- [Launch issues](https://github.com/SVR-Hub-Dev/community-directory/issues)
- [Roadmap and task ownership](planning/roadmap.md)
- [Launch checklist](planning/go-live-checklist.md)
- [Canonical data governance draft](docs/governance/data-governance.md)
- [Approval records and private evidence](docs/governance/approval-records.md)
- [Adoption by another organisation](docs/adoption/starting-a-new-directory.md)

## Repository boundaries

Reusable guidance, blank templates, and application source belong here. Completed consent forms, legal advice, committee records, real directory records, and credentials belong in approved private storage outside this repository. The source workbook and sample PDF currently in the workspace are excluded by `.gitignore`; exclusion does not remove any existing Git history or make publication safe by itself.

See [repository publication checks](docs/guides/hosting-and-backups.md) before making a remote public. The [licensing decision](LICENSING.md) remains open; do not assume the original workbook, PDF, photographs, or branding can be redistributed.

## Working on the project

Read [CONTRIBUTING.md](CONTRIBUTING.md). Start with a task in the [launch issues](https://github.com/SVR-Hub-Dev/community-directory/issues) and use the private launch Project for current status. Each task has a stable ID, dependencies, an owner role, acceptance criteria, and an evidence requirement. The [CSV backlog](planning/launch-backlog.csv) is the dated initial baseline, with issue URLs. Named appointments and dates remain to be assigned.

There is currently no application installation command. The planned stack is SvelteKit, TypeScript, Supabase, Netlify, and a separate PDF publishing process; the [overview](docs/overview.md) describes the proposed components.
