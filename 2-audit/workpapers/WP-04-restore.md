# WP-04: restoring data

**Conclusion: backups run, but there is no evidence that the document store can be restored.** Finding [F-05](../../3-report/audit-report.md).

| | |
|---|---|
| Risk | R-04 |
| Criteria | Each of the four critical systems has a restore test every quarter |
| Control | 8.13 |
| Evidence | [Restore test records](../../evidence/restore-tests.csv), four quarters |

## Results

| System | Tests expected | Tests done |
|---|---|---|
| Customer database | 4 | 4 |
| Source control | 4 | 4 |
| Identity directory | 4 | 3 |
| Document store | 4 | 0 |
| **Total** | **16** | **11** |

The backup log shows a successful daily backup for all four systems, so data is being copied. A copy is not proof that it can be restored.

The document store holds signed reconciliation reports that banks must keep. It went live in September 2025.

## Why it happened

The test schedule is a list written in early 2025. Nobody added the document store because the project checklist for new systems does not mention restore tests. The missed identity directory test had a different cause: the engineer was on leave and nobody took over.
