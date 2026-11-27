# Launch Roadmap

The documentation foundation is recorded in the [implementation plan](IMPLEMENTATION_PLAN.md). Application development and all organisational launch work remain outstanding.

The [CSV backlog](launch-backlog.csv) is the task source of truth until an identified GitHub repository and Project are configured. The [launch checklist](go-live-checklist.md) is generated from it. Owner roles are proposed responsibilities, not named appointments; due dates and assignees remain unset.

## Stages

| Stage | Tasks | Exit condition |
| --- | --- | --- |
| Authority and handling | LIVE-001 to LIVE-004 | Operator, transfers, applicable legal actions, and policies settled |
| Accounts and application | LIVE-005 to LIVE-006 | Secure account setup and working private application |
| Real data and permissions | LIVE-007 to LIVE-010 | Reconciliation, sources, channel permissions, and independent safety checks |
| Trial and acceptance | LIVE-011 to LIVE-013 | Matching web/PDF trial, technical checks, and controlled feedback resolved |
| Release | LIVE-014 to LIVE-016 | Resourced operations, exact-edition sign-off, and checked public deployment |

Dependencies identify prerequisites for completing a deliverable; they need not prohibit all preparatory work. Fictional-data prototyping can proceed while legal work is pending. Real-data processing and publication must satisfy the relevant handling and approval requirements first.

Use statuses `not_started`, `in_progress`, `blocked`, `in_review`, and `done`. Record the blocking dependency and next action when blocked. A task is `done` only when its acceptance criteria and required approval evidence exist. Legal clearance, committee adoption, or consent cannot be manufactured by closing an issue.

## Working method

1. Assign a named owner and due date to an available task after appointment.
2. Keep software/process discussion public only when it contains no private evidence or identifying details.
3. Keep completed evidence and approval IDs in the private register. A public task can reference only a cleared, non-sensitive ID.
4. Ask the named acceptance role to review the outcome; record completion evidence privately and an appropriate public summary.
5. Update the CSV and regenerate the checklist with `python3 scripts/launch_backlog.py --write-checklist`.

When GitHub is configured, follow the [board setup](github-project-setup.md), record its URL, and make it the task-status authority. Mark the CSV as a dated baseline rather than maintaining two independently editable status registers. Continue exporting board snapshots for portability.

The two compliance drafts are now historical. [GOV-001](../docs/governance/data-governance.md) and its [reconciliation decision](../docs/decisions/0002-governance-reconciliation.md) provide one implementation baseline pending committee adoption.
