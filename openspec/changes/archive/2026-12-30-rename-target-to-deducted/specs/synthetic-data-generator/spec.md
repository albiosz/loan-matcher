# Spec Delta

## MODIFIED Requirements

### Requirement: Conversion model
`deducted` SHALL be generated from observed fields plus unobserved noise: a lead converts more often when it can afford and qualify for the loan (eligibility) and when it wants the loan (intent). Need, such as a tight budget or existing credit, SHALL raise intent while lowering eligibility.

#### Scenario: Unaffordable loan
- **WHEN** the new loan's monthly payment clearly exceeds the lead's disposable income
- **THEN** the lead converts far less often than the average lead

#### Scenario: Need versus eligibility
- **WHEN** conversion rate is compared across disposable income groups
- **THEN** low-to-middle income groups convert at least as often as high-income groups, and high-income groups still convert

#### Scenario: Purpose effect
- **WHEN** conversion rate is compared across loan purposes
- **THEN** acute-need purposes (`dispo`, `debt_conversion`) convert more often than `journey` and `other`

#### Scenario: Employment instability
- **WHEN** a lead is in probation or has a mini job
- **THEN** its conversion rate is lower than that of other leads

### Requirement: Calibrated conversion rate
The generator SHALL calibrate the outcome so the overall conversion rate matches the target rate setting, which SHALL default to 3% (business estimate), while keeping the outcome non-deterministic.

#### Scenario: Default rate
- **WHEN** the generator runs with default settings
- **THEN** the share of rows with `deducted` equal to 1 is within 0.3 percentage points of 3%

#### Scenario: Outcome stays uncertain
- **WHEN** a model is trained on the generated data
- **THEN** its ROC AUC stays clearly below 1, because leads with similar features have different outcomes

### Requirement: Missing values
The generator SHALL introduce missing values at fixed per-column rates in education, residence duration, employment duration, number of children and occupation group, and MUST NOT leave identifiers, `prediction_at` or the target missing.

#### Scenario: Configured columns have gaps
- **WHEN** the output is inspected
- **THEN** each configured column has missing values near its configured rate

#### Scenario: Protected columns complete
- **WHEN** the output is inspected
- **THEN** `application_id`, `prediction_at` and `deducted` have no missing values
