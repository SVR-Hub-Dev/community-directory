# Documentation and Records Structure

Decision ID: ADR-0001. Date: 27 November 2026. Status: accepted for documentation implementation by the user's instruction; organisational adoption remains pending.

## Context

The project needs an operating handbook, task planning, traceable sign-offs, and a way for another organisation to adopt the process. Several draft proposals exist, while the application and formal governance arrangements do not yet exist.

## Decision

Keep reusable Markdown in `docs/` within the application repository. Keep the roadmap, launch checklist, backlog, and historical plans in `planning/`. Use GitHub Issues and a Project once the repository is identified. Until then the CSV backlog is the working task register.

Completed approvals and evidence belong in Hub-controlled private storage outside the repository. Start with a private approval register and retained source records; migrate listing and edition decisions into the application when that workflow is implemented. Keep committee resolutions and legal advice in the organisation's records system.

Defer SveltePress until the handbook stabilises. Later publishing must consume canonical documents rather than introduce a second editable copy. Start adopters with separate deployments and databases.

## Consequences

Documents and templates are portable. Operators retain responsibility for local legal assessment and approvals. Git history identifies document changes but does not establish organisational approval. No private folder in this repository, public project board, or public build artifact may substitute for private evidence storage.

Licensing, the GitHub destination, named appointments, and private storage configuration are tracked as outstanding launch work. See the [implementation plan](../../planning/IMPLEMENTATION_PLAN.md).
