# Excluded controls

Three of the 93 controls in Annex A do not apply. The full list is in [statement-of-applicability.csv](statement-of-applicability.csv). Its labels are short descriptions in my own words, so use the standard for the exact text.

| Control | Why it is excluded | What would change the decision |
|---|---|---|
| 7.11 Power and other utilities | No service runs from the office. If the office loses power, people work from home. | Running any customer service from the office |
| 7.12 Cabling | The landlord owns the building cabling, and no customer data depends on it. Traffic is encrypted. | Taking over a building or a server room |
| 8.30 Outsourced development | No supplier develops software for Halvorne. Contractors work in Halvorne's own code, process and reviews. | Giving a project to an outside company |

**The exclusion most open to challenge is 8.30.** An auditor could argue that contractor developers are outsourced development. The difference is who controls the work. If a contractor's employer managed the code or the reviews, the control would apply.

## Exclusion that was refused

Engineering asked to exclude 8.11, masking data, because test systems use generated data. The request was refused. Support staff export real cases to investigate problems, and those exports contain account numbers.
