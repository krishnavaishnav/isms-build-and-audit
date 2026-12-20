#!/usr/bin/env python3
"""Test every change against the change policy, then pick the sample to read."""
import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).parent.parent
SEED = 20261001  # first day of fieldwork, fixed before the sample was drawn


def working_days_between(first, second):
    day, count = first.date(), 0
    while day < second.date():
        day += timedelta(days=1)
        count += day.weekday() < 5
    return count


def exception(change):
    """Return the reason a change breaks the policy, or None."""
    if not change["approved_at"]:
        return "No approval recorded"
    if change["approver"] == change["author"]:
        return "Approved by its own author"
    approved = datetime.strptime(change["approved_at"], "%Y-%m-%d %H:%M")
    deployed = datetime.strptime(change["deployed_at"], "%Y-%m-%d %H:%M")
    if change["type"] == "standard" and approved > deployed:
        return "Deployed before approval"
    if change["type"] == "emergency" and approved > deployed and working_days_between(deployed, approved) > 2:
        return "Approved more than two working days after deployment"
    return None


def results():
    with (ROOT / "evidence" / "changes.csv").open(encoding="utf-8") as handle:
        changes = list(csv.DictReader(handle))
    failed = [(c, exception(c)) for c in changes if exception(c)]
    emergency = [c for c in changes if c["type"] == "emergency"]
    standard = [c for c in changes if c["type"] == "standard"]
    sample = sorted(random.Random(SEED).sample([c["change_id"] for c in standard], 20))
    return changes, emergency, standard, failed, sample


if __name__ == "__main__":
    changes, emergency, standard, failed, sample = results()
    lines = ["# Change test results", "",
             "| Type | Changes tested | Exceptions |", "|---|---|---|",
             f"| Standard | {len(standard)} | {sum(c['type'] == 'standard' for c, _ in failed)} |",
             f"| Emergency | {len(emergency)} | {sum(c['type'] == 'emergency' for c, _ in failed)} |",
             f"| Total | {len(changes)} | {len(failed)} |", "",
             "## Exceptions", "", "| Change | Type | Deployed | Reason |", "|---|---|---|---|"]
    lines += [f"| {c['change_id']} | {c['type']} | {c['deployed_at']} | {why} |" for c, why in failed]
    lines += ["", "## Changes selected for reading", "",
              f"All {len(emergency)} emergency changes: {', '.join(c['change_id'] for c in emergency)}.", "",
              f"20 standard changes, random with seed {SEED}: {', '.join(sample)}.", ""]
    (ROOT / "evidence" / "change-results.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"{len(changes)} changes, {len(failed)} exceptions")
