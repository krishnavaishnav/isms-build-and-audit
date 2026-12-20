# WP-03: incident notice to banks

**Conclusion: the process handles incidents well, but does not show the contract limit for telling a bank.** Finding [F-04](../../3-report/audit-report.md).

| | |
|---|---|
| Risk | R-05 |
| Criteria | The contracts with the affected banks require notice within four hours of detection |
| Controls | 5.24, 5.26, 5.31 |
| Evidence | [All nine incidents](../../evidence/incidents.csv), October 2025 to September 2026 |

## Results

Three of the nine incidents affected a bank.

| Incident | Detected | Bank told | Time taken | Within 4 hours |
|---|---|---|---|---|
| INC-04 | 3 December 2025, 09:20 | 3 December, 12:05 | 2 h 45 min | Yes |
| INC-07 | 14 April 2026, 22:10 | 15 April, 17:25 | 19 h 15 min | **No** |
| INC-09 | 21 August 2026, 13:40 | 21 August, 15:10 | 1 h 30 min | Yes |

I also checked the six other incidents to see whether a bank should have been told. I agreed with the classification each time.

## Why it happened

INC-07 was the only one detected at night. The on-call engineer fixed the problem in 50 minutes and followed the on-call guide correctly. The guide does not mention telling customers. The limits are in contracts that engineers cannot see.

During the day, the customer team hears about incidents and handles the notice. At night, nobody does.
