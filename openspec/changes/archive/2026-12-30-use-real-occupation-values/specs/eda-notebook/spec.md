## ADDED Requirements

### Requirement: Category labels are readable
Every categorical plot SHALL show the full label of each category without overlap, also for fields with many or long values such as `occupation_group`.

#### Scenario: Occupation
- **WHEN** the reader looks at the occupation plot, for one or two datasets
- **THEN** all occupations in the data are listed with their full names, ordered by frequency
