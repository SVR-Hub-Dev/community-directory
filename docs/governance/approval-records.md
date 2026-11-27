# Approval Records and Private Evidence

Draft procedure under [GOV-001](data-governance.md). Begin with this procedure before the application exists.

## Private system of record

The Data Custodian selects Hub-controlled document storage with named access, version history, backups, and an approved retention schedule. Keep it outside this repository and its working directory. A separate private Git repository is optional for technical records, but is not the default location for consent forms or legal advice.

Within that private system, establish:

```text
operator-records/
  governance/          resolutions, delegations, and adopted policy versions
  agreements/         transfer, provider, and asset permissions
  advice/             legal and insurance records with restricted access
  verification/       minimal source evidence by listing and revision
  permissions/        publication permission and withdrawal evidence
  editions/           snapshots, approval manifests, and approved artifacts
  corrections/        complaints, decisions, and notification records
  registers/          approval register, access register, and retention schedule
```

This is a proposed private storage structure, not a directory to create inside the public repository. Access is limited by role; ordinary editors do not need access to all legal advice or complaints. Reference documents by stable private IDs rather than exposing shared links in public issues.

## Three decision types

| Decision | Subject | Evidence |
| --- | --- | --- |
| Organisational adoption | Exact policy version or project delegation | Committee resolution and preserved adopted copy |
| Listing verification and permission | Listing revision, fields, and channels | Verified source records, representative authority, and permission response |
| Edition release | Frozen snapshot and exact web/PDF artifacts | Data Custodian and Publisher decisions, independent reviews, and release manifest |

Use the blank [approval register](../templates/approval-register.csv), [verification record](../templates/verification-record.md), and [edition sign-off](../templates/edition-signoff.md). Copy them into private storage before completing them. Blank fields mean no decision recorded, not implied approval.

## Record a sign-off

1. Assign an ID scoped to the operator, such as `{operator}-APR-{year}-{sequence}`. Record the approver's named identity, current role, and delegation reference.
2. Identify the exact subject: document ID/version, listing revision and fields, or edition snapshot and artifact hashes. Keep a preserved copy as well as its hash. A hash identifies bytes, not their owner or approver.
3. Give the approver access to the subject and required evidence through the private system. Request an explicit decision: approved, rejected, or changes required. Record conditions and scope.
4. Preserve the actual response: authenticated action, signed form, retained approval email, or committee resolution. An editor transcribing a decision records themselves as recorder; they must not impersonate the approver. Confirm oral decisions through a retained written response before release.
5. Record time with timezone, evidence IDs, policy version, review/expiry trigger, and links to related decisions in the private register.
6. Treat approval with unmet conditions as blocked. An independent checker verifies evidence and authority before publication. Do not use a pre-ticked box or task closure as approval.
7. Export and back up the register and supporting evidence according to the approved schedule. Version history and independent copies help detect alteration; do not describe an editable spreadsheet as immutable.

## Changes and withdrawals

Do not silently overwrite an approved subject or decision. Give changed content a new revision and obtain fresh approval for the affected fields or edition. Preserve the previous record and add a superseding, revocation, or withdrawal event, linked by ID. Assess whether withdrawals invalidate public artifacts and apply the [withdrawal procedure](corrections-and-withdrawals.md).

The register's event types are `decision`, `supersession`, and `withdrawal`. Decisions are `approved`, `rejected`, or `changes_required`; withdrawal events record `withdrawn`. A supersession event identifies the replacement approval in `related_approval_id`. Effective status is derived from the history, scope, conditions, and expiry, not merely the latest cell value.

## Later application implementation

Use authenticated accounts and server-side authorisation. Store decisions as separate events referring to exact revisions, with organisation ID, authenticated actor, role at the time, timestamps, evidence references, and policy version. Prevent ordinary editors from updating or deleting approval history. Restrict privileged access, log administrative changes, and maintain independent backups; database administrators still require oversight.

Migrate the private register with a reconciliation report, preserve original evidence IDs and historical actor/recorder distinctions, and obtain Data Custodian acceptance. Keep committee resolutions and legal advice in the organisation's records system. Define one authoritative register for each decision class after migration so spreadsheets and database records cannot diverge.

Code reviews and protected branches govern software changes. They do not replace listing permission, a committee resolution, or an edition release decision.
