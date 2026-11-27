# Hosting, Private Records, and Backups

Draft operational guide. Accounts, regions, and controls described here are requirements to configure and verify, not a report that they already exist.

## Accounts and providers

Use operator-controlled accounts or a documented transfer arrangement, named administrators, least privilege, MFA for privileged access, and a deputy. Keep an access register and remove departing volunteers promptly. Record domain ownership and account recovery instructions privately.

Assess Supabase, Netlify, email, CI, monitoring, backups, and any AI provider before real data processing. Record region, support/subprocessor access, data flows, contractual terms, retention/deletion, costs, and incident responsibilities. Do not infer all handling stays in Australia from a Sydney database selection. Confirm actual free-tier limits and availability at setup time; do not rely on historical proposal figures.

## Private records

Select private storage with role-based access, version history, backups, and retention controls. Follow [approval records](../governance/approval-records.md). Establish this before collecting permission evidence. A folder called `private` inside a public repository is not an appropriate private system.

## Backups and recovery

Back up database schema/data, stored files, approval manifests, private evidence, and required configuration separately. Encrypt private backups and restrict recovery access. Agree retention and expiry with the Data Custodian, including legal holds. Keep an independent copy and document ownership.

Rehearse recovery before launch and at least quarterly under the initial policy. Reconcile withdrawals, approval history, and expired permissions before allowing a restored environment to publish. A published snapshot is a useful edition record but does not replace a recoverable operational backup.

## Review before repository publication

- Confirm licences and redistribution rights for code, handbook, templates, and included assets.
- Inspect the actual Git index, all intended files, history, releases, issues, and build artifacts for real directory data, credentials, legal advice, and completed evidence. `.gitignore` only helps with untracked files; it cannot remove tracked content or prior commits.
- Confirm the supplied workbook and sample PDF remain outside the published repository. Do not delete the source material merely to make a check pass; agree its private custody.
- Use fictional fixtures in public examples and access-controlled previews for authorised real-data trials. `noindex` does not protect private records.
- Configure branch review requirements with actual maintainers after the repository is identified. Do not treat an example ownership file as enforced policy.
- Establish a private correction/security reporting channel. Do not direct private reports into public issues.

The repository was initialised and the documentation foundation pushed on 27 November 2026. The raw workbook and sample PDF are ignored and absent from the tracked file list. Continue the publication review for each change; this check does not establish that future commits or remote artifacts are free of private data. See the [setup record](../../planning/github-project-setup.md) for the actual GitHub configuration and remaining work.
