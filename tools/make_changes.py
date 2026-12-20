#!/usr/bin/env python3
"""Create the fictional list of production changes, July to September 2026."""
import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

rng = random.Random(832)
start = datetime(2026, 7, 1, 8, 0)
emergency_slots = set(rng.sample(range(212), 14))
rows, emergencies = [], 0
for i in range(212):
    deployed = start + timedelta(minutes=int(i * 92 * 24 * 60 / 212) + rng.randint(0, 240))
    author = f"P{rng.randint(1, 46):03d}"
    approver = author
    while approver == author:
        approver = f"P{rng.randint(1, 46):03d}"
    if i in emergency_slots:
        emergencies += 1
        approved = deployed + timedelta(minutes=rng.randint(30, 900))
        if emergencies == 6:  # Friday evening, approved on Tuesday: the second working day
            deployed, approved = datetime(2026, 8, 7, 19, 40), datetime(2026, 8, 11, 10, 5)
        if emergencies in (3, 9, 13):
            approved, approver = None, ""
        kind = "emergency"
    else:
        approved, kind = deployed - timedelta(minutes=rng.randint(12, 2880)), "standard"
    rows.append([deployed, kind, author, approver, approved])
rows.sort(key=lambda r: r[0])
out = Path(__file__).parent.parent / "evidence" / "changes.csv"
with out.open("w", newline="", encoding="utf-8") as handle:
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(["change_id", "type", "author", "approver", "approved_at", "deployed_at"])
    for n, (deployed, kind, author, approver, approved) in enumerate(rows, 1):
        writer.writerow([f"CHG-{n:03d}", kind, author, approver,
                         approved.strftime("%Y-%m-%d %H:%M") if approved else "", deployed.strftime("%Y-%m-%d %H:%M")])
