# Governance Reconciliation

Decision ID: ADR-0002. Date: 27 November 2026. Status: implementation baseline, awaiting committee adoption of GOV-001.

## Context

The previous integrity and governance plans overlap but differ on verification levels, consent, review periods, approvals, and offshore hosting. Leaving both active would allow contradictory publication decisions.

## Canonical draft

[GOV-001 v0.1](../governance/data-governance.md) is the consolidated draft. Both original plans and proposals are preserved unchanged in the [archive](../../planning/archive/2026-11-27/README.md), with checksums. Original paths point to current documents.

| Earlier difference or assumption | Reconciled implementation requirement |
| --- | --- |
| Source-checked but unconfirmed material could enter a consultation edition | Public consultation uses the same fact, permission, rights, and safety checks as a final edition. Restricted review can contain clearly identified assertions. |
| Data Custodian versus data lead | Use Data Custodian consistently. Publisher and Custodian are different people for edition sign-off; personal contacts and safety claims require independent review. |
| Consent for all fields versus entity-based exemptions | Evaluate collection and publication per field and channel. Personal contacts require explicit permission under project policy; community groups need an authorised office-bearer's agreement. Organisational facts still require a documented publication basis. |
| Home-based business addresses could be permitted | Exclude private home addresses; use a general locality or approved public business premises. |
| One annual review interval with three-month grace | Safety information: before each edition and at least every 90 days, and before the applicable fire season. Changing contacts/hours: six months. Stable identity: annually. Personal permission reviewed annually and on material change. Overdue content cannot enter a new edition. |
| Fixed takedown deadlines could be read as statutory requirements | Publish achievable monitoring hours and targets after resourcing them. Promptly restrict plausible privacy/safety issues; routine acknowledgement target two business days and resolution target ten. Statutory requirements are determined separately. |
| Sydney hosting means no offshore handling | Assess all data flows, subprocessors, support, logs, email, CI, and backups; region alone does not establish compliance. |
| MX records, working websites, or an active ABN establish a real current service | Format and technical checks flag problems; human evidence establishes identity and service claims. Do not reject a genuine informal group for lacking an ABN. |
| Weekly database pings or edition snapshots replace operational resilience | Use provider-supported availability choices, private backups, restore drills, and independent published snapshots. No artificial activity requirement is adopted. |
| A licence for code or directory publication also covers open data | Code, documentation, data exports, and third-party assets need separate rights decisions. |

## Items retained from both plans

Retain committee adoption, a documented transfer arrangement with the original custodian and rights holders, legal and insurance review, field provenance, permission evidence, controlled publishing, independent emergency review, accessibility checks, private records, access tests, and correction and recovery drills.

## Consequences

Existing software assumptions are design inputs, not deployed controls. The committee must approve the final policy version and practical review/response targets. Any departure from the canonical requirements must be recorded and reviewed before publication; ordinary task completion cannot waive a legal or permission requirement.
