# ISMS build and audit

One fictional company, seen from both sides. I set up its information security management system (ISMS), then audited it, reported the findings and tested the fixes.

**Start here: [the internal audit report](3-report/audit-report.md)** ([PDF](3-report/audit-report.pdf)). The first page is for management.

## Follow one risk from start to finish

| Step | What happened | File |
|---|---|---|
| 1. Risk | Former staff might keep access. Score 20, reduced to 5 by the leaver process | [Risk register](1-build/risk-register.csv), R-01 |
| 2. Test | All 188 enabled accounts compared with HR records | [WP-01](2-audit/workpapers/WP-01-access.md) |
| 3. Finding | Three of four contractors who left still had access | [F-01](3-report/audit-report.md#f-01-contractors-keep-access-after-leaving) |
| 4. Fix | Contractors added to the leaver process | [Follow-up](4-follow-up/follow-up.md) |
| 5. Retest | **The fix failed for one contractor, so the finding stays open** | [Follow-up](4-follow-up/follow-up.md#f-01-why-the-first-fix-failed) |

## Decisions worth reading

- [Three controls I excluded, and one exclusion I refused](1-build/exclusions.md)
- [A risk the CEO accepted, written in plain words](1-build/risk-acceptance.md)
- [What I chose not to audit, and why](2-audit/audit-plan.md#what-i-chose-not-to-test)
- [Why a minor finding can be a high business risk](3-report/audit-report.md#what-the-two-ratings-mean)
- [What DORA means for a supplier to banks](1-build/dora-contract-map.md)
- [Whether to let an AI tool draft customer replies](1-build/ai-use-assessment.md)

## Contents

| Folder | Contents |
|---|---|
| [1-build](1-build) | Scope, risk method, 13 risks, Statement of Applicability for 93 controls, treatment plan |
| [2-audit](2-audit) | Audit plan, independence note, five workpapers |
| [3-report](3-report) | Audit report with six findings |
| [4-follow-up](4-follow-up) | Retest results and changes to the risk register |
| [evidence](evidence) | The data behind each workpaper |
| [tools](tools) | Scripts that create and test the data, and check that the documents agree |

## Limits

- Everything is invented: the company, people, data and events. Nothing comes from an employer or client.
- I played both implementer and auditor. That would not be allowed in real work. See [independence](2-audit/independence.md).
- This is a small example. It covers the main ISMS documents, not every document a certification audit would ask for.
- Control labels are in my own words. You need your own copy of the ISO standards for the exact text.

## Check the numbers

```bash
python3 tools/check.py
```

This confirms that the risks, controls, test results and findings agree, and that every link between these files works. It needs only Python 3.9 or later.

By [Krishna Vaishnav](https://github.com/krishnavaishnav), IT auditor and GRC implementer. Documents: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code: MIT.
