# ISMS internal audit report 2026

| | |
|---|---|
| Company | Halvorne Systems (fictional) |
| Period covered | 1 October 2025 to 30 September 2026 |
| Report date | 16 October 2026 |
| Auditor | Krishna Vaishnav, portfolio exercise |
| For | CEO and management team |

## Summary for management

**The ISMS is well designed, but one serious gap should be closed before certification.** Contractors can keep their access after they leave. One signed in to production 20 days after leaving. The log shows no customer data was opened.

| Finding | Area | ISO grade | Business risk |
|---|---|---|---|
| F-01 | Contractors keep access after leaving | **Major** | High |
| F-02 | Access reviews miss unused and conflicting access | Minor | Medium |
| F-03 | Some emergency changes are never approved | Minor | Medium |
| F-04 | A bank was told about an incident 15 hours late | Minor | **High** |
| F-05 | The document store has never been restored | Minor | High |
| F-06 | Supplier register does not show affected services | Improvement | Low |

**Decisions needed from you**

1. Give the Head of People responsibility for contractors as well as employees.
2. Do not book the certification audit until F-01 has passed a retest.

**What works well:** none of the 10 employees who left still had access. All 198 standard changes were approved by a second person before deployment. All six critical suppliers were reviewed.

## What the two ratings mean

The ISO grade shows how far the ISMS is from the standard. The business risk shows how much it could hurt the company. They can differ. F-04 is one missed deadline, so it is a minor nonconformity. It also broke a contract with a bank, so its business risk is high.

| Grade | Meaning used in this audit |
|---|---|
| Major | A control fails in a way that puts the aim of the ISMS in doubt |
| Minor | A requirement is not met, but the control works in general |
| Improvement | No requirement is broken |

## Findings

### F-01: contractors keep access after leaving

**Major. High business risk. Controls 5.18 and 6.5.**

- **Should be:** accounts are closed within one working day of leaving.
- **Found:** three of four contractors who left still had an enabled account, 47 to 138 days later. One was a production administrator and signed in on 2 July 2026 after leaving on 12 June. Another contractor had an account but no HR record.
- **Cause:** the leaver process starts from payroll. Contractors are not on payroll, and nobody owns their end dates.
- **Effect:** a former contractor could reach customer payment systems. In the case found, the log shows one settings page was opened.
- **Why major:** the process has no step for contractors, so it will keep failing. The second control, the July access review, also missed two of these accounts.
- **Agreed action:** the accounts were closed on 2 October 2026. All contractors will be added to the HR system and leaver process.
- **Owner and date:** Head of People, 1 November 2026.

### F-02: access reviews miss unused and conflicting access

**Minor. Medium business risk. Controls 5.3 and 8.2.**

- **Should be:** administrator accounts unused for 90 days are closed. Nobody can both create and pay a supplier.
- **Found:** two of 14 privileged accounts were unused, one for 175 days and one since it was created. One person in Finance could create a supplier and approve its payment. No such payment was made.
- **Cause:** reviewers receive only names and roles. They do not see the last sign-in or conflicting roles.
- **Effect:** unused administrator accounts give attackers more ways in. The Finance conflict makes fraud possible.
- **Agreed action:** add last sign-in and role conflicts to the quarterly review. Remove the three cases now.
- **Owner and date:** Head of Platform, 30 November 2026.

### F-03: some emergency changes are never approved

**Minor. Medium business risk. Control 8.32.**

- **Should be:** a second person approves an emergency change within two working days.
- **Found:** three of 14 emergency changes had no approval: CHG-087, CHG-156 and CHG-199. All 198 standard changes met the policy.
- **Cause:** the deployment pipeline does not remind anyone to approve an emergency change.
- **Effect:** a rushed change could stay in production without a second person ever checking it.
- **Agreed action:** the pipeline will open a task and stop the engineer's next deployment until approval is given.
- **Owner and date:** Head of Engineering, 31 October 2026.

### F-04: a bank was told about an incident 15 hours late

**Minor. High business risk. Controls 5.26 and 5.31.**

- **Should be:** the contract requires notice within four hours.
- **Found:** one of three notices was late. For INC-07 the bank was told after 19 hours and 15 minutes.
- **Cause:** the on-call guide does not mention telling customers, and engineers cannot see the contract limits.
- **Effect:** the contract was broken. The bank also had less time to judge whether it had its own reporting duty under DORA.
- **Agreed action:** add a customer notice step and the shortest limit to the on-call guide. Test it with a night exercise.
- **Owner and date:** Head of Customer Success, 30 November 2026.

### F-05: the document store has never been restored

**Minor. High business risk. Control 8.13.**

- **Should be:** each critical system has a restore test every quarter.
- **Found:** 11 of 16 tests were done. The document store had none of its four tests. The identity directory missed one.
- **Cause:** the checklist for new systems does not add them to the restore schedule, and the schedule has no backup owner.
- **Effect:** signed reports that banks must keep might not be recoverable. Nobody knows.
- **Agreed action:** restore the document store and record the time taken. Add restore tests to the checklist for new systems.
- **Owner and date:** Head of Platform, 15 December 2026.

### F-06: supplier register does not show affected services

**Improvement. Low business risk. Control 5.22.**

- **Found:** the register does not link suppliers to customer services. Banks ask for this, and staff work it out by hand.
- **Suggested action:** add the link for the six critical suppliers.
- **Owner and date:** CISO, 31 March 2027.

## Limits of this audit

- The account lists show which accounts were open on 30 September 2026, not the date each one was closed. I cannot say that every employee account was closed within one working day.
- The audit did not test fixing of known weaknesses, administrator sign-in, phishing, cloud provider loss, support exports, data retention or AI tools. The [audit plan](../2-audit/audit-plan.md) gives the reasons.
- Twenty standard changes were read in detail. They show how approval works in practice, but do not prove that every review was good.
- Work stopped on 9 October 2026. Later changes are covered in the [follow-up](../4-follow-up/follow-up.md).
