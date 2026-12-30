# Spec Delta

## MODIFIED Requirements

### Requirement: Data dictionary
`docs/data/data-dictionary.md` SHALL list every field of the dataset with its data type and identify the target variable.

#### Scenario: Looking up the target
- **WHEN** a reader opens the data dictionary
- **THEN** `deducted` is marked as the target variable

#### Scenario: Looking up a type
- **WHEN** a reader looks up any field
- **THEN** its type is one of the types explained in the data dictionary
