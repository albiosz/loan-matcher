# Spec Delta

## ADDED Requirements

### Requirement: Conversion uses decided cases only
The notebook SHALL compute every conversion rate and its number of leads from cases whose `deducted` is 0 or 1, SHALL report the number and share of open cases overall and by request month, and SHALL describe the target as the commission being received.

#### Scenario: Dataset with open cases
- **WHEN** a dataset has rows with an empty `deducted`
- **THEN** they count in no conversion rate, neither as success nor as failure, and are reported as open

#### Scenario: Recent requests
- **WHEN** the reader looks at the target section
- **THEN** it says that recent requests only have a label if they were decided quickly, so their conversion rate can mislead

## MODIFIED Requirements

### Requirement: Column distance scores
When `COMPARE_PATH` is set, the notebook SHALL score each field except `application_id` and the time fields (`prediction_at`, `request_created_at`, `deducted_at`, `observed_until`) by distance between the datasets: the Kolmogorov–Smirnov statistic for numeric fields and the total variation distance for categorical fields, each between 0 and 1, computed on non-missing values.

#### Scenario: Identical datasets
- **WHEN** the same file is given as `DATA_PATH` and `COMPARE_PATH`
- **THEN** every score is 0

#### Scenario: Unit mismatch
- **WHEN** one dataset's income is 12 times the other's
- **THEN** the income score is close to 1

#### Scenario: Excluded fields
- **WHEN** scores are produced
- **THEN** `application_id` and the time fields are not scored

#### Scenario: Field empty in one dataset
- **WHEN** a field has no non-missing values in one of the datasets
- **THEN** it gets no score and the verdict "not comparable"
