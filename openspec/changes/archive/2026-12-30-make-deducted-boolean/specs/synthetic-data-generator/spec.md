# Spec Delta

## MODIFIED Requirements

### Requirement: Units and field semantics are stated
The generator documentation SHALL state its assumed units and field semantics: money in EUR per month, durations in months, age in years, flags as 0/1, the target `deducted` as true/false, `main_income` as the first applicant's net income, `other_income` as all remaining income, `disposable_income` as incomes minus total expenses minus open credit installments, and `employment_duration` of 0 as not currently employed.

#### Scenario: Disposable income identity
- **WHEN** any row is checked
- **THEN** `disposable_income` equals `main_income + other_income - total_expenses - open_credit_monthly_installments`

#### Scenario: Reader checks the units
- **WHEN** a reader opens the generator notebook
- **THEN** the assumed units are stated in its introduction

### Requirement: Calibrated conversion rate
The generator SHALL calibrate the outcome so the overall conversion rate matches the target rate setting, which SHALL default to 3% (business estimate), while keeping the outcome non-deterministic.

#### Scenario: Default rate
- **WHEN** the generator runs with default settings
- **THEN** the share of rows with `deducted` equal to true is within 0.3 percentage points of 3%

#### Scenario: Outcome stays uncertain
- **WHEN** a model is trained on the generated data
- **THEN** its ROC AUC stays clearly below 1, because leads with similar features have different outcomes
