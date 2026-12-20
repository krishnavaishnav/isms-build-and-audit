# Company and ISMS scope

## The company

Halvorne Systems is fictional. It has 118 people in Utrecht, the Netherlands: 106 employees and 12 contractors. Its product, Halvorne Match, is cloud software that 31 banks and payment firms use to check that incoming and outgoing payments agree.

The ISMS started in January 2025. The company wants ISO 27001 certification in 2027.

## What matters most

| Interested party | What they need | Effect on the ISMS |
|---|---|---|
| Bank customers | Correct results, fast incident notice, audit rights, an exit plan | Contract terms shaped by DORA, see [dora-contract-map.md](dora-contract-map.md) |
| People named in payment files | Privacy | GDPR duties as a processor |
| Employees and contractors | Clear rules that fit their work | Training and simple procedures |
| Owners | No loss of a major customer | Risk limits approved by the CEO |

## Scope

The ISMS covers the design, development, operation and support of Halvorne Match, including the people, suppliers, office and cloud services it relies on.

| Boundary | Decision | Reason |
|---|---|---|
| Finance and HR systems | In scope | They feed access and supplier payments |
| Contractors | In scope | Some can reach source code and production |
| Cloud provider's data centres | Outside scope | The provider controls them. Halvorne manages this as supplier risk |
| Bank customers' own systems | Outside scope | Halvorne controls only the connection |

**Choice I rejected:** limiting the scope to the product team. It would make certification easier, but people leave through HR and suppliers are paid through Finance. Both affect the product's security.
