# 001 Target definition

## Context

The target was named `deducted_within_30_days` but never defined. The README equates "converts" with "is deducted", while `02_eda.ipynb` describes the target as the loan being paid out within 30 days. The data dictionary gives no meaning.

## Decision

- **Success means the commission was actually received.** "Deducted" is that event. An approved loan, a signed contract or a paid-out loan is not enough.
- **The target is called `deducted` and has no time limit.** A commission that arrives after more than 30 days counts the same as one that arrives earlier.
- **Three points in time are documented:** when the request was created, when the commission was received, and until when the data was observed.
- **Open cases are not failures.** A case that has not matured yet has no label.

## Consequence

- The field is renamed from `deducted_within_30_days` to `deducted` in the data dictionary, the notebooks and the specs.
- The points in time and open cases are not in the dataset yet. They are added in a later change.
- **Open:** without a time limit, a failure needs its own rule. Suggestion, not decided: a case counts as failed only when it ended for good without a commission. This needs a final status in the company system, which is not confirmed.
- **Open:** whether the business estimate of about 3% refers to received commissions. It stays the synthetic default until checked.
