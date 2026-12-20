# WP-02: change approval

**Conclusion: standard changes are well controlled. Emergency changes are not always approved afterwards.** Finding [F-03](../../3-report/audit-report.md).

| | |
|---|---|
| Risk | R-03 |
| Criteria | A second person approves a standard change before deployment. An emergency change may be approved up to two working days later |
| Control | 8.32 |
| Evidence | [All 212 changes](../../evidence/changes.csv), July to September 2026. [Results](../../evidence/change-results.md) |

## Work done

1. I tested the approver, date and time of all 212 changes with [test_changes.py](../../tools/test_changes.py).
2. I read all 14 emergency changes and 20 random standard changes.

## Results

| Type | Tested | Exceptions |
|---|---|---|
| Standard | 198 | 0 |
| Emergency | 14 | 3: CHG-087, CHG-156 and CHG-199 |

All 34 changes I read had a clear description and a passed test run. For the 20 standard changes, 18 had a written review comment. Two had approval without a comment. The policy does not require one, so this is not an exception.

## Considered and not reported

CHG-088 was deployed on Friday 7 August at 19:40 and approved on Tuesday 11 August. It looks late, but Tuesday was the second working day. It met the policy.

## Why it happened

The deployment pipeline blocks a standard change without approval. For an emergency change it opens the gate and relies on the engineer to ask for approval later. Nothing reminds them.
