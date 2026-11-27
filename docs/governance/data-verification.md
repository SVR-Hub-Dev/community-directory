# Data Verification

Draft operational procedure under [GOV-001](data-governance.md). Use the [verification record](../templates/verification-record.md) in private storage.

## Intake and review

1. Confirm authority to collect or transfer the information before staging it. Restrict raw source assertions and keep their source identity and date.
2. Identify the real organisation, service, branch, or public place. Reconcile source rows and proposed duplicates manually. An active registration alone does not prove current services.
3. Classify fields as organisational public facts, personal contacts, restricted evidence, or excluded information. Never store household vulnerability records in this directory.
4. Verify each public field or explicitly grouped fields using an appropriate current source. Record method, source, date, verifier, revision, and review deadline. A syntactically valid phone or email does not establish correctness.
5. Resolve conflicts. Unknown values remain empty; inherited draft wording and AI suggestions are not confirmed facts. Do not contact emergency/crisis lines to test them.
6. Obtain a separate recorded collection/publication basis, rights clearance, and required permission. Community groups need authorised office-bearer agreement. Personal details require explicit opt-in, independent review, and channel-specific scope; private home addresses are excluded.
7. Have a second person check safety claims against the responsible authority. A potential community use does not establish official designation or availability.
8. Submit the revision for editorial approval. A material change invalidates the affected previous approvals.

## Decision states

Keep independent states for verification (`unverified`, `confirmed`, `conflicting`, `obsolete`), publication basis (`unknown`, `cleared`, `restricted`, `withdrawn`), rights clearance, and editorial approval. Explicit permission records have separate dates and channels. The eventual schema must support field-level decisions and history rather than use one broad publish checkbox.

A public field passes only with adequate current evidence, a documented publication basis for its channel, current required permission, rights clearance, required independent review, and no blocking dispute or suppression. Consultation publication uses the same checks. An internal reviewer may see restricted assertions only when authorised.

## Review schedule

- Emergency contacts and designations: before every edition, at least every 90 days, before the applicable fire season, and when authoritative notices change them.
- Named contacts, hours, and service availability: at least every six months and when changes are reported.
- Stable identity and descriptions: annually and on relevant change.
- Personal permission: review annually and reconfirm when person, purpose, fields, or channels change. Annual review is not automatic annual permission renewal.

Do not put overdue content into a new edition. Suppress lapsed critical safety claims and expired personal permissions from maintained online outputs. Other overdue online facts require a documented coordinator decision under GOV-001. Import and deployment dates must not masquerade as verification dates.
