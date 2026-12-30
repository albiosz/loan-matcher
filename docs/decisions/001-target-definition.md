# 001 Target definition

Date: 2026-12-30

## Context

The target was named `deducted_within_30_days` but never defined. The README equates "converts" with "is deducted", while `02_eda.ipynb` describes the target as the loan being paid out within 30 days. The data dictionary gives no meaning.

## Decision

- **Success means the commission was actually received.** "Deducted" is that event. An approved loan, a signed contract or a paid-out loan is not enough.
- **The target is called `deducted` and has no time limit.** A commission that arrives after more than 30 days counts the same as one that arrives earlier.
- **Three points in time are documented:** when the request was created, when the commission was received, and until when the data was observed.
- **Open cases are not failures.** A case that has not matured yet has no label.

## Assumptions (not confirmed)

- Without a time limit, a failure needs its own rule. Proposed: `deducted` is 1 when the commission was received, 0 only when the case ended for good without one (rejected or cancelled), and empty while the case is open.
- The company system provides such a final status, and the date on which a case became "deducted". If there is no final status, failures cannot be told apart from open cases and this rule must be revisited.
- It is not known whether the business estimate of about 3% refers to received commissions, or to a 30-day window. It stays the synthetic default until checked.

## Consequence

- The data dictionary, the generator (01) and the EDA (02) must be renamed and extended. This is planned in the OpenSpec change `add-baseline-notebook`; until it is implemented they still use the old name and meaning.
- **Bias to avoid:** among recent requests only the quickly decided cases have a label. If rejections are faster than commissions, recent requests look worse than they are. Dropping open cases alone does not fix this, so recent requests are left out of training and evaluation altogether, labelled or not.
