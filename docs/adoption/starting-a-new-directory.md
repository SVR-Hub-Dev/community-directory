# Starting a New Directory

Each adopting organisation is responsible for its own records, legal assessment, permissions, and publication decisions. Reusing code or a handbook does not transfer the Hub's approvals or consent.

## Adoption sequence

1. Select an identifiable software release and matching handbook version. Confirm the [licences](../../LICENSING.md) permit the proposed reuse; licensing remains unresolved in this initial workspace.
2. Copy the [adoption checklist](../templates/adoption-checklist.md) into the organisation's private records system. Appoint a Data Custodian, Publisher, deputy, and technical administrator through the appropriate authority.
3. Define purpose, scope, sources, budget, support hours, and who controls data. Obtain local legal and insurance review. Adopt policies using exact versions and record any local differences and reasons.
4. Establish a private approval register and evidence storage. Do not copy the Hub's completed records, real source files, credentials, logos, legal advice, or committee resolutions into the new deployment.
5. Set up separate operator-controlled hosting and database accounts initially, using fictional data for public contributor demonstrations. Configure identity, colours, front matter, localities, notices, contacts, and review rules; confirm branding rights.
6. Authorise and reconcile the new operator's actual source data. Verify fields, obtain required channel permissions, and record independent checks. Maintain real operational data separately from fixtures.
7. Run acceptance checks for private-field exclusion, authorised publishing, layout and accessibility, corrections, withdrawals, backup recovery, and rollback. Keep evidence privately.
8. Produce and approve the first edition using the [release procedure](../governance/publication-approval.md), then publish and schedule ongoing work.

## Updates and contributions

Keep local content and branding as configuration rather than code forks where practical. Contribute generic fixes upstream after removing private data. Record the installed software and policy versions; review migrations and changes to field selection, permissions, or templates before upgrading. Take a recoverable backup and trial changes privately.

When a policy changes upstream, the operator decides whether and how to adopt it, obtains local advice when needed, and records a new resolution. A code update does not automatically amend adopted policy or renew a person's permission.

Shared hosting for multiple operators is future work. It needs explicit contracts and responsibility boundaries, isolated access and storage, cross-operator tests, per-operator policy and approval history, and a safe export/exit process. Separate databases and deployments reduce the initial coordination burden but still require secure configuration.
