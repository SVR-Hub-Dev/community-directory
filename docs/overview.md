# Project Overview

The application will extend the Tumbarumba Region and Upper Murray spreadsheet proof of concept into a maintained directory and repeatable A5 PDF editions. Snowy Valleys Resilience Hub Incorporated is the proposed first operator. Other organisations should be able to adopt the code and operating templates without receiving its private records.

## Initial scope

- One directory deployment with configurable identity, locality ordering, categories, and front matter.
- Real verified operational records; a separate fictional demonstration dataset for contributors.
- An invited editor workspace, source and permission tracking, corrections, and an approval process.
- A public searchable directory and versioned A5 PDFs generated from the same approved snapshot.
- Separate deployments and databases for early adopters. Shared hosting for several operators requires additional access and governance design.

## Planned components

| Component | Purpose |
| --- | --- |
| SvelteKit and TypeScript | Website, editorial workflow, validation, and print templates |
| Supabase | Editorial PostgreSQL database, editor accounts, and restricted file storage |
| Netlify | Website hosting and small server operations |
| HTML print templates, Paged.js, and Playwright | A5 layout and PDF rendering outside ordinary web requests |
| Public repository | Code, handbook, fictional fixtures, and blank templates |
| Private records system | Agreements, adopted policies, legal advice, permission evidence, and release decisions |

These are proposed choices; no application or hosting configuration currently exists. Validate dependencies and actual account limits when implementation begins. Prove import reconciliation and booklet pagination before expanding the editor interface.

## Planning and evidence

Use the [roadmap](../planning/roadmap.md) and [launch backlog](../planning/launch-backlog.csv). The [governance draft](governance/data-governance.md) supplies the publication requirements. The [approval procedure](governance/approval-records.md) defines evidence of decisions.

Original proposals are preserved in the [historical archive](../planning/archive/2026-11-27/README.md). They retain alternatives and old assumptions, including hosting and library details that must not be treated as current deployment instructions.
