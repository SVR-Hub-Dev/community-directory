# Community Directory Go Live Checklist

Dated setup baseline: 27 November 2026. Current task status, assignees, and dates are maintained in the [GitHub launch Project](https://github.com/users/SVR-Hub-Dev/projects/1). The checkboxes below preserve the initial backlog; they are not a live status mirror. Generate this baseline from [the CSV](launch-backlog.csv) with `python3 scripts/launch_backlog.py --write-checklist`.

Owner roles are not named appointments. Check a task only when its acceptance criteria and required evidence are met; an unchecked task is not an approval.

- [ ] **[LIVE-001 Approve the project and appoint responsible people](https://github.com/SVR-Hub-Dev/community-directory/issues/1)**
  - Owner: Committee. Status: `not_started`. Prerequisites: none.
  - Complete when: Project scope, budget, Data Custodian, deputy, Publisher, and delegated authority are recorded.
  - Accepted by: Committee. Evidence: Private committee resolution and appointment references.

- [ ] **[LIVE-002 Agree the source material handover](https://github.com/SVR-Hub-Dev/community-directory/issues/2)**
  - Owner: Data Custodian. Status: `not_started`. Prerequisites: LIVE-001.
  - Complete when: Original custodian and relevant rights holders confirm collection/transfer, reuse, asset and branding arrangements in writing.
  - Accepted by: Data Custodian. Evidence: Private signed transfer and rights references; unresolved material excluded.

- [ ] **[LIVE-003 Complete legal and insurance reviews](https://github.com/SVR-Hub-Dev/community-directory/issues/3)**
  - Owner: Data Custodian and Treasurer. Status: `not_started`. Prerequisites: LIVE-001.
  - Complete when: Applicable obligations, provider handling, policy questions, insurance coverage, and resulting actions are recorded and resolved for the proposed operation.
  - Accepted by: Committee. Evidence: Private advice, insurer response, and completed actions register.

- [ ] **[LIVE-004 Adopt operating policies and private records arrangements](https://github.com/SVR-Hub-Dev/community-directory/issues/4)**
  - Owner: Data Custodian. Status: `not_started`. Prerequisites: LIVE-002;LIVE-003.
  - Complete when: Committee adopts exact policy versions; notices, response hours, retention, private storage, and approval register are established.
  - Accepted by: Committee. Evidence: Resolution, adopted versions and hashes, private storage/access decisions, and register setup record.

- [ ] **[LIVE-005 Set up project accounts and repository](https://github.com/SVR-Hub-Dev/community-directory/issues/5)**
  - Owner: Technical administrator. Status: `not_started`. Prerequisites: LIVE-001;LIVE-002;LIVE-003.
  - Complete when: Operator-controlled accounts, repository destination, agreed code/documentation licences, review settings, GitHub board, named access, and private backups are configured and checked.
  - Accepted by: Data Custodian and maintainer. Evidence: Private access/provider records and reviewed repository/licence/board configuration evidence.

- [ ] **[LIVE-006 Build and demonstrate the core application privately](https://github.com/SVR-Hub-Dev/community-directory/issues/6)**
  - Owner: Maintainer. Status: `not_started`. Prerequisites: LIVE-005.
  - Complete when: Editing, verification/permission events, publication gate, corrections, search, audit history, and PDF pipeline work on fictional fixtures; previews are restricted as needed.
  - Accepted by: Maintainer and Data Custodian. Evidence: Reviewed implementation and appropriate check results; no claim of real-data clearance.

- [ ] **[LIVE-007 Import and reconcile authorised spreadsheet data](https://github.com/SVR-Hub-Dev/community-directory/issues/7)**
  - Owner: Directory coordinator. Status: `not_started`. Prerequisites: LIVE-002;LIVE-003;LIVE-004;LIVE-005;LIVE-006.
  - Complete when: Restricted staging accounts for all 215 listing rows and 27 corrections, with provenance, duplicate decisions, unknowns, and exclusions.
  - Accepted by: Data Custodian. Evidence: Private import reconciliation, authorised source references, and repeat-import check.

- [ ] **[LIVE-008 Verify real listing information](https://github.com/SVR-Hub-Dev/community-directory/issues/8)**
  - Owner: Verifiers. Status: `not_started`. Prerequisites: LIVE-007.
  - Complete when: Every intended public field has adequate current evidence, a named verifier, revision, and review date; unsupported values are omitted.
  - Accepted by: Directory coordinator. Evidence: Private field verification records and resolved conflict queue.

- [ ] **[LIVE-009 Obtain publication permissions and asset rights](https://github.com/SVR-Hub-Dev/community-directory/issues/9)**
  - Owner: Data Custodian. Status: `not_started`. Prerequisites: LIVE-004;LIVE-007.
  - Complete when: Documented publication bases and required personal/group permissions cover exact fields and channels; asset rights are cleared and excluded fields recorded.
  - Accepted by: Data Custodian and independent reviewer. Evidence: Private permission responses, representative authority, rights references, and independent reviews.

- [ ] **[LIVE-010 Independently review emergency information](https://github.com/SVR-Hub-Dev/community-directory/issues/10)**
  - Owner: Independent reviewer. Status: `not_started`. Prerequisites: LIVE-008.
  - Complete when: All proposed safety-related fields and reference sections match current authoritative sources and conditions, with independent review.
  - Accepted by: Data Custodian. Evidence: Private source and second-review records tied to exact revisions.

- [ ] **[LIVE-011 Produce and inspect a trial website and PDF](https://github.com/SVR-Hub-Dev/community-directory/issues/11)**
  - Owner: Publisher and maintainer. Status: `not_started`. Prerequisites: LIVE-006;LIVE-008;LIVE-009;LIVE-010.
  - Complete when: Web/search and A5 PDF use one approved snapshot; references, layout, links, and accessibility are checked.
  - Accepted by: Publisher. Evidence: Private trial manifest, artifact hashes, and inspection results.

- [ ] **[LIVE-012 Test access protection, withdrawals, and recovery](https://github.com/SVR-Hub-Dev/community-directory/issues/12)**
  - Owner: Technical administrator. Status: `not_started`. Prerequisites: LIVE-011.
  - Complete when: Anonymous/cross-directory/private-field checks, withdrawal across all outputs, backup restore, safe rollback, and repository history/log review pass.
  - Accepted by: Maintainer and Data Custodian. Evidence: Private check and drill results with outstanding failures resolved.

- [ ] **[LIVE-013 Run controlled community review and resolve feedback](https://github.com/SVR-Hub-Dev/community-directory/issues/13)**
  - Owner: Directory coordinator. Status: `not_started`. Prerequisites: LIVE-011;LIVE-012.
  - Complete when: Authorised reviewers assess the trial; corrections are verified and permission changes resolved; public consultation if used passes the same publication checks.
  - Accepted by: Data Custodian. Evidence: Private feedback resolutions and required fresh revision approvals.

- [ ] **[LIVE-014 Prepare the launch edition and operational cover](https://github.com/SVR-Hub-Dev/community-directory/issues/14)**
  - Owner: Publisher and Data Custodian. Status: `not_started`. Prerequisites: LIVE-013.
  - Complete when: Rechecked launch content and artifacts are frozen; monitored corrections, review calendar, incident cover, costs, and backups have named resourcing.
  - Accepted by: Data Custodian. Evidence: Private readiness report, current artifact manifest, and operational roster.

- [ ] **[LIVE-015 Record final launch and edition sign-offs](https://github.com/SVR-Hub-Dev/community-directory/issues/15)**
  - Owner: Publisher. Status: `not_started`. Prerequisites: LIVE-014.
  - Complete when: Different delegated Custodian and Publisher approve exact artifacts; personal/safety reviews and all launch requirements are complete with no unmet conditions.
  - Accepted by: Data Custodian and Publisher. Evidence: Private edition sign-off, actual responses, approval-register IDs, and release manifest.

- [ ] **[LIVE-016 Publish and verify the live service](https://github.com/SVR-Hub-Dev/community-directory/issues/16)**
  - Owner: Technical administrator. Status: `not_started`. Prerequisites: LIVE-015.
  - Complete when: Only approved artifacts are deployed; live identity/hashes, links, correction contact, and monitoring are checked and recorded.
  - Accepted by: Publisher. Evidence: Private deployment confirmation and live-service checks; public release summary where cleared.

Only real, sufficiently verified information with a documented publication basis may go live. An approved subset can launch while unresolved records remain private.

See the [roadmap](roadmap.md), [canonical governance draft](../docs/governance/data-governance.md), and [approval procedure](../docs/governance/approval-records.md).
