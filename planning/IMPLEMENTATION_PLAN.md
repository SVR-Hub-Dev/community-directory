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
2. [ ] Inventory source plans and identify conflicts or misleading assumptions.
3. [ ] Add the repository entry point, documentation index, overview, and decision record.
4. [ ] Establish one canonical governance draft and archive superseded planning documents with redirects.
5. [ ] Add role-specific editor, publisher, hosting, correction, and approval procedures.
6. [ ] Add blank verification, permission, approval-register, and edition-signoff templates.
7. [ ] Add a replicable adoption guide and adoption checklist.
8. [ ] Create an ordered launch backlog and GitHub issue and pull request templates.
9. [ ] Add source-data exclusions and document a repository publication review.
10. [ ] Validate local links, backlog dependencies, template structure, and document consistency.
11. [ ] Record the results, unresolved decisions, and external setup work here.

## Completion criteria

- A reader can start at the README and find the current policy draft, launch tasks, and relevant template.
- Superseded policies cannot reasonably be mistaken for the canonical draft.
- Every launch task has an ID, owner role, dependency list, completion criteria, and approval/evidence requirement.
- Templates distinguish organisational approvals from code reviews and identify the approved version and channels.
- No completed approval, legal conclusion, hosting configuration, or GitHub setting is falsely represented as established.
- Another organisation can follow a documented adoption process without receiving the Hub's private records.

## Progress and handoff

Status: implementation in progress.

GitHub setup: no repository identity has yet been established in this workspace. The local `.git` directory has no visible repository metadata. Prepare reviewable files and the backlog before any external setup. A GitHub Project or issue publication is not complete until it exists and has been verified.

Private records: document the structure and responsibilities, but do not create a private folder inside the public repository or populate approval records with real people or evidence.

Remaining organisational decisions include named role appointments, private storage selection, legal advice, policy adoption, code and documentation licensing, and publication approval. These are launch prerequisites rather than blockers to preparing the documentation.
