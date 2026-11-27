# GitHub Project Setup

Status: repository connection, 16 launch issues, and private Project configured and verified on 27 November 2026.

## Actual configuration

| Item | Record |
| --- | --- |
| Repository | [SVR-Hub-Dev/community-directory](https://github.com/SVR-Hub-Dev/community-directory), public |
| Project | [Community Directory Launch](https://github.com/users/SVR-Hub-Dev/projects/1), private |
| Board view | [Launch board](https://github.com/users/SVR-Hub-Dev/projects/1/views/2) |
| Issues | LIVE-001 through LIVE-016 map to [issues 1 through 16](https://github.com/SVR-Hub-Dev/community-directory/issues) |
| Status options | Todo, In Progress, Done, Blocked, In review |
| Task metadata | Task ID, Stage, Owner role, Assignees, Due date, Dependencies, Acceptance role, Evidence reference |
| Views | Launch board, All launch tasks, Authority, Build, Data, Trial, Release; the default view is also retained |
| Initial task state | All Todo; no named assignees, due dates, or completed evidence references |
| Mapping | [github-task-map.json](github-task-map.json) records exact issue, Project, view, and field IDs |
| Status authority | The live Project; the CSV and generated checklist are the dated setup baseline |

The generic task issues are public; the Project's configuration and future operational metadata are private. Neither is a store for completed consent evidence, legal advice, or confidential records. Private Project access does not make its linked public issues private.

Verification read the Project back through GitHub and checked item count, open issue state, task IDs, owner/acceptance roles, stages, prerequisite references, status, blank assignee/date/evidence fields, repository link, view layouts and stage filters, and private visibility. An unauthenticated request to the Project URL returned HTTP 404. Other collaborators' access has not been granted or verified; add appointed people through an authorised access decision.

The administrator CLI was used after the GitHub connector returned an integration permission error. The user authorised the missing Projects scope. Branch protections, active CODEOWNERS, software/documentation licensing, named role appointments, and provider accounts remain outstanding in the launch backlog.

## Reproduction and future setup sequence

1. Identify the actual owner/repository and operator-controlled administration arrangements. Complete the [repository publication review](../docs/guides/hosting-and-backups.md) and [licensing decision](../LICENSING.md) before making its contents public. Do not publish the raw source files in this workspace.
2. Push the reviewed documentation to that repository using a usable checkout. Configure actual maintainers and required pull request review. Adapt `.github/CODEOWNERS.example` into an active ownership file only after verifying the named users or teams exist and have appropriate access.
3. Create a GitHub Project under the agreed owner. Use a private board for operational task details; public software tasks can remain public and refer to private completion evidence only through cleared IDs.
4. Add fields for Task ID, Status, Owner role, Assignee, Due date, Dependencies, Acceptance role, and Evidence reference. Never place private evidence URLs, names from permission forms, or legal advice in public fields.
5. Generate draft issue bodies using `python3 scripts/launch_backlog.py --issue-dir /tmp/community-directory-launch-issues`. Review their visibility and content before creating issues. CSV is the portable baseline, not a claim that GitHub offers direct CSV import for these custom fields.
6. Create one issue per LIVE task in dependency order, preserving the task ID in its title. Search for the ID first to avoid duplicates. Sensitive deliverables can be private Project draft items or issues in a separate private operations repository; keep detailed evidence in the private records system.
7. Add the issues to the Project, translate LIVE dependencies into issue links, assign appointed owners and actual dates, and create stage views. Acceptance criteria and evidence requirements are already in each generated body.
8. Record repository/Project URLs, task-to-issue mappings, configuration date, and the private access register. Verify an authorised reviewer can use the board and an unauthorised person cannot see private items.
9. Record the handover of status authority in the roadmap. Retain the CSV as the starting baseline and export current statuses periodically. Completed issue status must still be supported by an actual approval where required.

## References

- [GitHub Project creation](https://docs.github.com/en/issues/planning-and-tracking-with-projects/creating-projects/creating-a-project)
- [GitHub Projects and custom fields](https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/about-projects)
- [Required reviews and branch protection](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)

The sequence above is reusable setup guidance. The actual configuration table records which parts have been performed here; the remaining work stays in the launch issues. Repository code review is separate from committee, personal permission, and edition sign-off.
