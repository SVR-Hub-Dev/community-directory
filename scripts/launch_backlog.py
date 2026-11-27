#!/usr/bin/env python3
"""Validate the portable launch backlog and render local review material.

No GitHub calls or account changes are made. Python standard library only.
"""

import argparse
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BACKLOG = ROOT / "planning/launch-backlog.csv"
CHECKLIST = ROOT / "planning/go-live-checklist.md"
FIELDS = [
    "task_id", "title", "stage", "status", "owner_role", "assignee", "due_date",
    "depends_on", "acceptance_criteria", "acceptance_role", "evidence_required",
    "issue_url",
]
STATUSES = {"not_started", "in_progress", "blocked", "in_review", "done"}


def load_tasks():
    with BACKLOG.open(newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != FIELDS:
            raise ValueError("Backlog headers differ from the expected schema")
        tasks = list(reader)
    if not tasks:
        raise ValueError("Backlog is empty")
    ids = [task["task_id"] for task in tasks]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate task IDs")
    seen = set()
    for task in tasks:
        if None in task or any(value is None for value in task.values()):
            raise ValueError("Malformed CSV row")
        for key in ("task_id", "title", "stage", "status", "owner_role",
                    "acceptance_criteria", "acceptance_role", "evidence_required"):
            if not task[key].strip():
                raise ValueError(f"Missing {key} in {task['task_id']}")
        if task["status"] not in STATUSES:
            raise ValueError(f"Unknown status for {task['task_id']}")
        # Ordered prerequisites also rule out unknown references, self-links, and cycles.
        dependencies = set(filter(None, task["depends_on"].split(";")))
        if not dependencies <= seen:
            raise ValueError(f"Unordered or unknown dependency for {task['task_id']}")
        seen.add(task["task_id"])
    return tasks


def render_checklist(tasks):
    mapping = ROOT / "planning/github-task-map.json"
    project = json.loads(mapping.read_text()).get("project") if mapping.exists() else None
    if project and project.get("setup_complete"):
        source_note = (
            "Dated setup baseline: 27 November 2026. Current task status, assignees, and dates "
            f"are maintained in the [GitHub launch Project]({project['url']}). "
            "The checkboxes below preserve the initial backlog; they are not a live status mirror. "
            "Generate this baseline from [the CSV](launch-backlog.csv) with "
            "`python3 scripts/launch_backlog.py --write-checklist`."
        )
    else:
        source_note = (
            "Generated from [the launch backlog](launch-backlog.csv). Update that CSV, then run "
            "`python3 scripts/launch_backlog.py --write-checklist` from the repository root."
        )
    lines = [
        "# Community Directory Go Live Checklist", "",
        source_note, "",
        "Owner roles are not named appointments. Check a task only when its acceptance "
        "criteria and required evidence are met; an unchecked task is not an approval.", "",
    ]
    for task in tasks:
        checked = "x" if task["status"] == "done" else " "
        title = f"{task['task_id']} {task['title']}"
        if task["issue_url"]:
            title = f"[{title}]({task['issue_url']})"
        lines.extend([
            f"- [{checked}] **{title}**",
            f"  - Owner: {task['owner_role']}. Status: `{task['status']}`. "
            f"Prerequisites: {task['depends_on'] or 'none'}.",
            f"  - Complete when: {task['acceptance_criteria']}",
            f"  - Accepted by: {task['acceptance_role']}. Evidence: {task['evidence_required']}",
            "",
        ])
    lines.extend([
        "Only real, sufficiently verified information with a documented publication basis "
        "may go live. An approved subset can launch while unresolved records remain private.", "",
        "See the [roadmap](roadmap.md), [canonical governance draft](../docs/governance/data-governance.md), "
        "and [approval procedure](../docs/governance/approval-records.md).", "",
    ])
    return "\n".join(lines)


def render_issue(task):
    return (
        f"# [{task['task_id']}] {task['title']}\n\n"
        "Draft for visibility review before issue creation. No organisational approval is implied.\n\n"
        f"## Outcome\n\n{task['acceptance_criteria']}\n\n"
        f"## Responsibility\n\nOwner role: {task['owner_role']}\n\n"
        f"Acceptance role: {task['acceptance_role']}\n\n"
        f"Stage: {task['stage']}\n\nStatus: {task['status']}\n\n"
        f"Assignee: {task['assignee'] or 'not assigned'}\n\n"
        f"Due date: {task['due_date'] or 'not scheduled'}\n\n"
        f"Prerequisites: {task['depends_on'] or 'none'}\n\n"
        f"## Completion evidence\n\n{task['evidence_required']}\n\n"
        "Keep completed evidence in the private register. Add only a cleared non-sensitive ID "
        "to a public issue. Obtain actual approval before closing the task when required.\n"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-checklist", action="store_true")
    parser.add_argument("--issue-dir", type=Path)
    args = parser.parse_args()
    tasks = load_tasks()
    if args.write_checklist:
        CHECKLIST.write_text(render_checklist(tasks))
        print("Updated planning/go-live-checklist.md")
    if args.issue_dir:
        args.issue_dir.mkdir(parents=True, exist_ok=True)
        for task in tasks:
            (args.issue_dir / f"{task['task_id']}.md").write_text(render_issue(task))
        print(f"Wrote {len(tasks)} draft issue bodies to {args.issue_dir}")
    print(f"Validated {len(tasks)} ordered launch tasks")


if __name__ == "__main__":
    main()
