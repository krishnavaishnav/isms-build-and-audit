# Internal audit plan

| | |
|---|---|
| Audit | ISMS internal audit 2026 |
| Period covered | 1 October 2025 to 30 September 2026 |
| Fieldwork | 1 to 9 October 2026 |
| Criteria | ISO/IEC 27001:2022, Halvorne's own policies, security terms in bank contracts |
| Question to answer | Do the controls for the most serious risks work in practice? |

## What I chose to test

| Area | Risk | Score before controls | Why now | Workpaper |
|---|---|---|---|---|
| Access for leavers and administrators | R-01, R-12 | 20, 9 | The score after controls depends on one process working every time | [WP-01](workpapers/WP-01-access.md) |
| Change approval | R-03 | 16 | 212 changes in one quarter, some made in emergencies | [WP-02](workpapers/WP-02-changes.md) |
| Incident notice to banks | R-05 | 12 | A contract duty with short limits | [WP-03](workpapers/WP-03-incidents.md) |
| Restoring data | R-04 | 15 | A new document store was added in September 2025 | [WP-04](workpapers/WP-04-restore.md) |
| Critical suppliers | R-06 | 12 | Banks ask about it in every review | [WP-05](workpapers/WP-05-suppliers.md) |

## What I chose not to test

| Area | Reason |
|---|---|
| R-09, known weaknesses, the highest score | An outside firm tested this in August 2026. I read its report and confirmed that the two serious issues were fixed. Testing it again would add little |
| R-02, stolen administrator sign-in | Sign-in with a second factor was part of the same outside test. Administrator accounts are covered in WP-01 |
| R-10, phishing | A practice exercise is planned for November 2026 |
| R-07, R-08, R-11 and R-13 | Planned for the 2027 audit. Two have open treatment actions, so an audit now would report what is already known |

This means the audit gives no assurance on those areas. The report says so.

## How much to test

**Test everything the data can answer. Sample only what a person must read.**

| Test | Population | Tested | Reason |
|---|---|---|---|
| Access | 188 enabled accounts | All | The tool compares every account with HR |
| Change approval, date and approver | 212 changes | All | The data is complete and easy to compare |
| Change content, by reading | 14 emergency, 198 standard | All 14 and 20 random | Emergency changes skip the normal order, so they carry more risk. The 20 show whether approval is more than a click |
| Incidents | 9 | All | Small population |
| Restore tests | 16 expected | All | Small population |
| Suppliers | 6 critical of 23 | All 6 | The other 17 cannot stop the service |

The 20 standard changes are a judgment sample. They do not support a statistical claim about all 198.
