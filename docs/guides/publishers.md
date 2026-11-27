# Publisher Guide

The publishing application is not implemented. This guide defines the manual procedure and later application acceptance requirements.

1. Confirm delegation, applicable adopted policy, and the [launch prerequisites](../../planning/go-live-checklist.md). A Publisher must be different from the edition's Data Custodian.
2. Request the field-level release report described in [publication approval](../governance/publication-approval.md). Review exclusions, conflicts, permission channels, rights, overdue fields, and independent checks.
3. Freeze an allowed public snapshot. Record its ID, revisions, scope, hash, policy version, and template/software version. Preserve the exact snapshot privately.
4. Generate the website/search data and PDF from that snapshot. Inspect references, repeat contacts, page breaks, contents/index numbers, links, and accessibility. Use identical input data for both outputs.
5. Run access, private-field exclusion, withdrawal, restore, and rollback checks. Resolve blockers before requesting release approval.
6. Complete the [edition sign-off](../templates/edition-signoff.md) in private storage. Obtain Data Custodian readiness and your explicit release decision on the exact artifacts, plus required independent reviews. Approval conditions must be fulfilled.
7. Deploy only the approved artifacts. Compare live hashes/identities and record time and deployment ID. Confirm correction contact and monitoring.
8. For a material change or withdrawal, create a new revision and decision history. Never use an old deployment to reintroduce suppressed content.
