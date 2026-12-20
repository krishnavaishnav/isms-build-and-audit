# Access review workpaper, 2026-12-11

**Result: No exceptions found.** This is a factual result. The auditor decides what is a finding and how serious it is.

## Objective

Check that only current, authorised people hold enabled accounts, and that privileged access is used and separated.

## Population

| Item | Count |
|---|---|
| HR records | 123 |
| People | 123 |
| Leavers | 4 (1 contractor, 3 employee) |
| Accounts | 189 |
| Enabled accounts, all tested | 185 |
| Enabled privileged accounts | 13 |

No sampling was used.

## Completeness

| File | Rows received | Control total | Source of total | Agrees |
|---|---|---|---|---|
| hr_people.csv | 123 | 123 | Record count on the HR system screen | Yes |
| accounts.csv | 189 | 189 | User counts on the admin screens | Yes |

## Results

| Test | What it looks for | Exceptions |
|---|---|---|
| T1 | Leavers with an enabled account | 0 |
| T2 | Unused privileged accounts | 0 |
| T3 | One person holding conflicting roles | 0 |
| T4 | Accounts with no matching person | 0 |

Limits used: an account may stay enabled for 1 day(s) after leaving. A privileged account is unused after 90 days.

## For the auditor

- Confirm each exception with the system owner before reporting it.
- Check that the HR file is complete for contractors. The tool cannot see a person HR never recorded as leaving.
- Decide the root cause, the effect and the grade.

## Input files

| File | SHA-256 |
|---|---|
| hr_people.csv | `8b54f8750c08358e7965af420eea92140b82f26725cf1ba0cabf34a0a0638dc5` |
| accounts.csv | `af40578590d6f8adbde2503efb259d5c3c71b553e00f07a08a071a97e3049476` |
| control_totals.csv | `c3581b83d23e1206d444bdf2cefab38ac7aba0438e5b87bd447dd9420b075cb0` |
| sod_rules.csv | `769411c2a8be81fb92298ab5018ed2e60c4f050838faf95a4ff02be4c23d6260` |
| service_accounts.csv | `3518dd34ee5c4266777a0cc08a69abbfd8ef162c130a55f219dab73e513c9347` |

Produced by access-review-tester 1.0.0.
