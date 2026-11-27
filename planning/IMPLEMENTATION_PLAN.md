# Documentation and Governance Implementation Plan

Recorded 27 November 2026, before implementation.

## Objective and scope

Implement the agreed documentation structure for the community directory: one repository for reusable application guidance and templates, an actionable launch backlog, and instructions for keeping the Hub's private evidence and approvals outside the public repository. This work organises the project; it does not build the directory application, obtain legal advice, adopt policies on the committee's behalf, or authorise a public launch.

## Agreed decisions

- Markdown in this repository is the documentation source of truth.
- Public guidance, blank templates, and implementation plans belong here; completed permissions, legal advice, committee records, and real directory data belong in Hub-controlled private storage.
- Reconcile the existing compliance plans into one canonical draft. Preserve originals as historical drafts and leave pointers at their old paths.
- Track deliverables with stable task IDs, prerequisites, owners, acceptance criteria, and evidence references. Prepare a local backlog and GitHub issue templates; connect it to a GitHub Project when an identified repository and appropriate tools are available.
- Approval records identify the exact revision, approver, decision, date, conditions, and private evidence. A completed task or merged pull request does not substitute for an organisational approval.
- Other organisations reuse the handbook and blank templates, then make their own appointments, assessments, and approvals. Separate deployments and databases are the initial adoption model.
- Defer SveltePress until the handbook structure settles. A later site must render canonical Markdown without maintaining duplicate content.

## Implementation sequence

1. [x] Record this plan before changing existing documents.
2. [x] Inventory source plans and identify conflicts or misleading assumptions.
3. [x] Add the repository entry point, documentation index, overview, and decision record.
4. [x] Establish one canonical governance draft and archive superseded planning documents with redirects.
5. [x] Add role-specific editor, publisher, hosting, correction, and approval procedures.
6. [x] Add blank verification, permission, approval-register, and edition-signoff templates.
7. [x] Add a replicable adoption guide and adoption checklist.
8. [x] Create an ordered launch backlog and GitHub issue and pull request templates.
9. [x] Add source-data exclusions and document a repository publication review.
10. [x] Validate local links, backlog dependencies, template structure, and document consistency.
11. [x] Record the results, unresolved decisions, and external setup work here.

## Completion criteria

- A reader can start at the README and find the current policy draft, launch tasks, and relevant template.
- Superseded policies cannot reasonably be mistaken for the canonical draft.
- Every launch task has an ID, owner role, dependency list, completion criteria, and approval/evidence requirement.
- Templates distinguish organisational approvals from code reviews and identify the approved version and channels.
- No completed approval, legal conclusion, hosting configuration, or GitHub setting is falsely represented as established.
- Another organisation can follow a documented adoption process without receiving the Hub's private records.

## Progress and handoff

Status: documentation foundation and GitHub launch tracking setup complete, verified 27 November 2026. Organisational launch work remains outstanding.

Repository: [SVR-Hub-Dev/community-directory](https://github.com/SVR-Hub-Dev/community-directory). The user initialised Git and pushed the documentation foundation on `main` as commit `4976633`. The supplied XLSX and sample PDF are ignored and absent from the tracked file list.

Launch issues LIVE-001 through LIVE-016 have been created as [issues 1 through 16](https://github.com/SVR-Hub-Dev/community-directory/issues), with prerequisites, owner roles, acceptance criteria, and evidence requirements. The exact mapping is recorded in [github-task-map.json](github-task-map.json). No launch task or organisational approval has been marked complete by this documentation work.

The private [Community Directory Launch board](https://github.com/users/SVR-Hub-Dev/projects/1/views/2) is linked to the repository and contains all 16 issues. It has Status, Task ID, Stage, Owner role, Assignees, Due date, Dependencies, Acceptance role, and Evidence reference fields, with board, complete-table, and five stage views. All tasks start in Todo; named assignments, dates, and evidence references are deliberately unset. The board is the current status authority; the CSV and generated checklist are the dated initial baseline.

The user authorised the CLI's Projects scope. The GitHub connector could not write issues, so the authenticated administrator CLI performed the requested setup. Read-back verification confirmed 16 open issues in the Project, correct metadata and dependencies, required layouts and stage filters, private visibility, repository linkage, and an anonymous HTTP 404 for the Project URL. No private operational evidence was uploaded.

Verification completed: current relative document links; five archived source SHA256 checksums; blank CSV template structure; 16 unique ordered tasks with valid dependencies; generated checklist and issue-body consistency; Python syntax; and exclusion of the raw XLSX/PDF from tracked files. Historical source drafts remain unchanged.

## GitHub follow-up completion

- [x] Confirm the repository destination and usable local Git connection.
- [x] Search for existing LIVE tasks before issue creation; no duplicates were found.
- [x] Create and read back issues LIVE-001 through LIVE-016, preserving dependencies and acceptance requirements.
- [x] Create a private Project, link the repository, and populate fields and views.
- [x] Record issue and Project mappings and hand current task status over to GitHub.
- [x] Verify private visibility and blank private-evidence fields.

Branch protection, active CODEOWNERS, named role appointments, licences, hosting, and private backups have not been configured by this follow-up. They remain part of the launch issues; issue LIVE-005 is not complete merely because its repository and board portions exist.

Private records: document the structure and responsibilities, but do not create a private folder inside the public repository or populate approval records with real people or evidence.

Remaining organisational decisions include named role appointments, private storage selection, legal advice, policy adoption, code and documentation licensing, and publication approval. These are launch prerequisites rather than blockers to preparing the documentation.
