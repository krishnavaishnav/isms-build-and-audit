# Risk acceptance: loss of the cloud provider

| | |
|---|---|
| Risk | R-07, score 10 after controls |
| Accepted by | CEO of Halvorne Systems |
| Date and end date | 8 June 2026 to 30 June 2027 |

## The decision in plain words

If our cloud provider stopped completely for more than a day, our customers could not use Halvorne Match, and we could do little except wait. We think this is unlikely, but the effect would be severe. We accept it for one year.

## Why not remove the risk

| Option | Result | Decision |
|---|---|---|
| Run the service at two providers | Removes most of the risk, but roughly doubles running cost and adds complexity that could cause new failures | Rejected for now |
| Use two zones at one provider | Covers the more common failures | In place |
| Prepare an exit plan | Shortens recovery after a long failure | Due March 2027 |

## What would end this acceptance early

- A failure of more than four hours at the provider.
- A bank customer that requires a second provider.
- The exit plan being more than one month late.
