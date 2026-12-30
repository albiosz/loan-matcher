## ADDED Requirements

### Requirement: Histogram bars match the column's step size
For a numeric column shown as a histogram, every bar SHALL cover the same number of possible values, based on the smallest step between values in the column, so that bar heights reflect the data and not the position of the bar edges.

#### Scenario: Age
- **WHEN** the reader looks at the age histogram
- **THEN** each bar covers exactly one year of age

#### Scenario: Column with evenly spaced values
- **WHEN** a column's values are evenly spaced and equally frequent
- **THEN** all bars have the same height, except the last one if it reaches past the largest value
