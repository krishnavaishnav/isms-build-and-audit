# Follow-up and retest

Tested on 11 December 2026. **The fix for the most serious finding did not fully work, so F-01 stays open.**

| Finding | Action done | Retest | Status |
|---|---|---|---|
| F-01 | Contractors added to HR and the leaver process on 1 November | 5 people left since then. 1 of 2 contractors still had access | **Open: not effective** |
| F-02 | Review now shows last sign-in and role conflicts | No unused administrator accounts and no conflicts | Closed |
| F-03 | Pipeline opens a task and stops the next deployment | All 5 emergency changes in November approved on time | Closed |
| F-04 | Customer notice added to the on-call guide | Night exercise on 26 November: notice in 1 h 10 min. No real incident yet | Open: not yet proven |
| F-05 | Document store restored on 3 December | It worked, but took 9 hours. The target is 4 hours | Open: target missed |
| F-06 | Planned | Due 31 March 2027 | Open: not due |

## F-01: why the first fix failed

**The test almost gave the wrong answer.** I compared all accounts with HR and found [no exceptions](../evidence/access-2026-12-11-hr-only.md). But the original problem was that HR did not know when contractors left. Testing against HR alone would repeat the same blind spot.

I asked the contractor agency for its timesheets and compared again. [The second test](../evidence/access-2026-12-11.md) found one contractor, P123, who stopped work on 20 November. HR still showed the planned date, 31 December. Two accounts were open 21 days after the last working day.

| | First fix | Second fix |
|---|---|---|
| What it does | Closes accounts on the end date in HR | Contractor accounts close every 30 days unless the team lead renews them |
| Weakness | Relies on someone correcting HR when plans change | Adds a small monthly task |
| When someone forgets | The account stays open | The account closes |

The second fix is better because it fails safely. It is due on 31 January 2027, with a retest in March 2027 using agency timesheets.

## F-05: a new problem found by the fix

The restore proved that the reports can be recovered. It also showed a recovery time of nine hours against a four-hour target promised to banks. Closing the finding because "a test was done" would hide this. The Head of Platform will propose a faster method or a new target by 31 January 2027.

## What the audit changed in the risk register

| Risk | Score before the audit | Score now | Reason |
|---|---|---|---|
| R-01, leavers | 5 | 15 | The control fails for contractors. 15 cannot be accepted, so the second fix is required |
| R-04, restoring data | 5 | 10 | Recovery works but is slower than promised. The CEO must accept this or fund a fix |
| R-05, late notice | 4 | 8 | The new step works in an exercise but has not faced a real incident |

[risk-register.csv](../1-build/risk-register.csv) shows the scores from before the audit.

## Advice to management

Do not book the certification audit yet. Decide after the March 2027 retest of F-01.
