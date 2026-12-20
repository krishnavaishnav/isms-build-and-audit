# WP-01: access for leavers and administrators

**Conclusion: the control does not work for contractors.** Findings [F-01 and F-02](../../3-report/audit-report.md).

| | |
|---|---|
| Risk | R-01 and R-12 |
| Criteria | Accounts are closed within one working day of leaving. Administrator accounts unused for 90 days are closed. Nobody may both create and pay a supplier |
| Controls | 5.3, 5.18, 6.5, 8.2 |
| Evidence | HR and account lists taken on 30 September 2026. [Full tool output](../../evidence/access-2026-09-30.md) |

## Work done

1. I watched the Head of People and the system administrators export the lists.
2. I compared the row counts with the totals on each system's screen. All agreed.
3. I ran [access-review-tester](https://github.com/krishnavaishnav/access-review-tester) on all 188 enabled accounts.
4. I confirmed each exception with the system owner.

## Results

| Test | Exceptions | Confirmed |
|---|---|---|
| Leavers with an enabled account | 3 of 14 leavers | 3 |
| Account with no matching person | 1 | 1, a contractor who was never added to HR |
| Unused administrator accounts | 2 of 14 privileged accounts | 2 |
| One person who can create and pay a supplier | 1 | 1. No payment had been made to a supplier this person created |

## What the pattern shows

| Leavers | Total | Accounts left open |
|---|---|---|
| Employees | 10 | 0 |
| Contractors | 4 | 3 |

No employee account was left open, but three of four contractor accounts were. That points to the process, not to carelessness. The leaver workflow starts from payroll, and contractors are not on payroll. The fourth contractor's account was closed only because a team lead sent an email.

**Limit:** the lists show which accounts were open on the test date, not when the others were closed. The one-day rule is therefore not proven for employees.

## The login after leaving

One contractor left on 12 June and signed in to production on 2 July. I read the session log with the Head of Platform. The session lasted six minutes and showed one settings page. No customer data was opened. The contractor said a colleague had asked a question about the handover.

This lowers the actual harm. It does not lower the grade, because nothing would have stopped a worse outcome.

## Second control that failed

The July 2026 access review confirmed two of these accounts as correct. Team leads saw names they knew, and the list did not show who had left.
