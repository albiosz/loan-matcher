# Spec Delta

## MODIFIED Requirements

### Requirement: Data dictionary
`docs/data/data-dictionary.md` SHALL list every field of the dataset, identify the target variable and its meaning, and state for each field whether it is known at prediction time (`yes`, `no` or `assumed`).

#### Scenario: Looking up the target
- **WHEN** a reader opens the data dictionary
- **THEN** `deducted` is marked as the target variable, with the meaning of 1, 0 and empty

#### Scenario: Looking up a feature
- **WHEN** a reader wants to use a field as a model input
- **THEN** the dictionary says whether it is known at prediction time, and `assumed` means that nobody has confirmed it
