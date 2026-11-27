# GitHub Project Setup

Status: prepared locally; no remote repository, issues, Project, branch protections, or memberships have been configured by this work. The workspace's `.git` metadata does not identify a repository. The repository destination is pending user input.

## Setup sequence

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

These instructions describe configuration still to perform. Repository code review is separate from committee, personal permission, and edition sign-off.
