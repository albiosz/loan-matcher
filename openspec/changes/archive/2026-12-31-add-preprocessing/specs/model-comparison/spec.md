# Spec Delta

## ADDED Requirements

### Requirement: Preprocessing learned from training only
The shared preprocessing SHALL fill missing numbers, scale numbers and turn categories into numeric columns, with values learned from the training part only. The target, `application_id` and `prediction_at` MUST NOT be features.

#### Scenario: Validation data changes
- **WHEN** the values in the validation part change
- **THEN** the learned preprocessing stays the same

#### Scenario: Category not seen in training
- **WHEN** a lead has a category value that the training part does not contain
- **THEN** preprocessing works and marks none of the known values

#### Scenario: Missing number
- **WHEN** a number is missing in a column that has gaps in the training part
- **THEN** it is filled with the training median and an extra column records that it was missing

#### Scenario: Missing category
- **WHEN** a category is missing, such as the relationship of a single applicant
- **THEN** it counts as its own value
