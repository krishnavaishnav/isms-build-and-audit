# AI use assessment: reply drafting for the support team

| | |
|---|---|
| Request | Use an AI tool to draft replies to bank customers |
| Decision | **Approve a three-month pilot with five conditions** |
| Owner | Head of Customer Success |
| Standard used as a guide | ISO/IEC 42001:2023 |

## What the tool does

It reads a support case and suggests a reply. A support specialist edits and sends it. It does not change payment data, decide a match or contact customers by itself.

## Who could be affected

| Group | Possible harm | Rating before conditions |
|---|---|---|
| Bank customers | A confident but wrong answer leads to a wrong correction in their records | High |
| People named in payment files | Their data goes to the AI supplier without need | High |
| Support staff | They stop checking drafts, or are blamed for the tool's mistakes | Medium |

## Conditions

| Condition | ISO 42001 control area | Evidence needed before the pilot starts |
|---|---|---|
| A person approves every reply. Automatic sending is switched off | Responsible use, A.9 | Test showing that a draft cannot be sent without approval |
| Account numbers and names are removed first | Data, A.7 | Test with 50 generated cases |
| The supplier may not train on our data and must delete it in 30 days | Suppliers, A.10 | Signed contract terms |
| 100 past questions with known answers are tested. Fewer than 3 may contain a wrong instruction | Testing, A.6 | Results, including the failures |
| Staff can report a bad draft in one click, and reports are reviewed weekly | Operation and monitoring, A.6 | Screen and review record |

## Reasoning

- **Why not refuse?** Staff already want this help. Refusing would push them towards unapproved tools, which is risk R-13.
- **Why not send simple replies automatically?** Nobody has shown which questions are simple. The pilot will produce that evidence.
- **What ends the pilot?** One case of customer data sent without masking, or two wrong instructions that reach a customer.

## Is it high risk under the EU AI Act?

Probably not. Drafting support replies for a specialist to check is not one of the uses listed in Annex III. The answer would change if the tool began to assess people, for example their credit. Legal counsel should confirm this before the pilot.
