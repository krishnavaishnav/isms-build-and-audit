#!/usr/bin/env python3
"""Check that the documents, data and findings agree with each other."""
import csv
import re
import sys
from datetime import datetime
from pathlib import Path

import test_changes

ROOT = Path(__file__).resolve().parent.parent
errors = []


def expect(condition, message):
    if not condition:
        errors.append(message)


def rows(path):
    with (ROOT / path).open(encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def text(path):
    return (ROOT / path).read_text(encoding="utf-8")


# Statement of Applicability: all 93 controls, in order
soa = {r["control"]: r for r in rows("1-build/statement-of-applicability.csv")}
annex = [f"{theme}.{n}" for theme, count in ((5, 37), (6, 8), (7, 14), (8, 34)) for n in range(1, count + 1)]
expect(list(soa) == annex, "The SoA does not list the 93 controls in order")
excluded = {c for c, r in soa.items() if r["applicable"] == "No"}
expect(excluded == set(re.findall(r"^\| (\d\.\d+) ", text("1-build/exclusions.md"), re.M)), "Exclusions do not match")

# Risks: scores are right, and links to controls work in both directions
risks = {r["id"]: r for r in rows("1-build/risk-register.csv")}
for rid, r in risks.items():
    expect(int(r["likelihood"]) * int(r["impact"]) == int(r["score"]), f"{rid}: wrong score")
    expect(int(r["likelihood_after"]) * int(r["impact_after"]) == int(r["score_after"]), f"{rid}: wrong score after controls")
    expect(int(r["score_after"]) <= 9 or r["decision"] == "Accept", f"{rid}: above the limit without acceptance")
    from_risk = set(r["controls"].split("; "))
    from_soa = {c for c, s in soa.items() if rid in s["linked_risks"].split(", ")}
    expect(from_risk == from_soa, f"{rid}: controls differ from the SoA: {sorted(from_risk ^ from_soa)}")
    expect(not from_risk & excluded, f"{rid}: relies on an excluded control")

# Findings: each control applies, and the summary matches the detail
report = text("3-report/audit-report.md")
findings = re.findall(r"^### (F-\d+): .*?\n\n\*\*(\w+)\. (\w+) business risk\. Controls? (.*?)\.\*\*", report, re.M)
summary = {f: (g, r) for f, g, r in re.findall(r"^\| (F-\d+) \| .*? \| \**(\w+)\** \| \**(\w+)\** \|$", report, re.M)}
expect(len(findings) == 6, "Expected six findings")
for fid, grade, risk, controls in findings:
    expect(summary.get(fid) == (grade, risk), f"{fid}: summary and detail differ")
    for control in controls.split(" and "):
        expect(control in soa and control not in excluded, f"{fid}: control {control} does not apply")
    expect(f"| {fid} |" in text("4-follow-up/follow-up.md"), f"{fid}: no follow-up")

# Changes
changes, emergency, standard, failed, sample = test_changes.results()
expect((len(changes), len(emergency), len(standard), len(sample)) == (212, 14, 198, 20), "Change counts differ")
for change, _ in failed:
    for path in ("2-audit/workpapers/WP-02-changes.md", "3-report/audit-report.md"):
        expect(change["change_id"] in text(path), f"{change['change_id']} is missing from {path}")
expect(len(failed) == 3, "Expected three change exceptions")

# Incidents
late = []
for r in rows("evidence/incidents.csv"):
    if r["bank_customer_affected"] == "yes":
        start, told = (datetime.strptime(r[k], "%Y-%m-%d %H:%M") for k in ("detected_at", "customer_told_at"))
        minutes = int((told - start).total_seconds() // 60)
        shown = f"{minutes // 60} h {minutes % 60:02d} min"
        expect(shown in text("2-audit/workpapers/WP-03-incidents.md"), f"{r['incident']}: time is not {shown}")
        if minutes > 60 * int(r["notice_limit_hours"]):
            late.append(r["incident"])
expect(late == ["INC-07"], "Late notices differ")

# Restore tests and suppliers
restore = rows("evidence/restore-tests.csv")
expect((len(restore), sum(r["restore_tested"] == "yes" for r in restore)) == (16, 11), "Restore counts differ")
for r in rows("evidence/critical-suppliers.csv"):
    expect("2025-10-01" <= r["last_review"] <= "2026-09-30", f"{r['supplier']}: review is out of date")

# Access tool output
for name, count in (("access-2026-09-30", (3, 2, 1, 1)), ("access-2026-12-11-hr-only", (0, 0, 0, 0)), ("access-2026-12-11", (2, 0, 0, 0))):
    found = tuple(int(n) for n in re.findall(r"^\| T\d \| [^|]+ \| (\d+) \|$", text(f"evidence/{name}.md"), re.M))
    expect(found == count, f"{name}: results are {found}")

# Links
for path in ROOT.rglob("*.md"):
    for target in re.findall(r"\]\(([^)\s]+)\)", path.read_text(encoding="utf-8")):
        if target.startswith("http"):
            continue
        name, _, anchor = target.partition("#")
        file = (path.parent / name).resolve() if name else path
        expect(file.exists(), f"{path.relative_to(ROOT)}: broken link {target}")
        if anchor and file.exists():
            headings = re.findall(r"^#+ (.+)$", file.read_text(encoding="utf-8"), re.M)
            slugs = {re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-") for h in headings}
            expect(anchor in slugs, f"{path.relative_to(ROOT)}: no heading for {target}")

print("\n".join(errors) if errors else "All checks passed.")
sys.exit(bool(errors))
