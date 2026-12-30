## ADDED Requirements

### Requirement: Household values follow the data dictionary
`relationship_between_applicants`, `living_arrangements` and `education` SHALL only take values from their lists in the data dictionary, spelled exactly as listed there, and the generator MUST fail if one of its own lists differs. The generator documentation SHALL state that shares, housing costs and income effects are assumptions.

#### Scenario: Valid values only
- **WHEN** the generator writes its output
- **THEN** every non-missing value of the three fields is documented, and every documented value occurs with default settings

#### Scenario: List changed in the dictionary
- **WHEN** a value is added to, removed from or respelled in the dictionary but not in the generator
- **THEN** the run fails with a message naming the field and writes no output

## MODIFIED Requirements

### Requirement: Occupation fits the other fields
Occupations and education levels tied to a stage of life SHALL only be given to applicants of a fitting age, and employment fields and education SHALL fit the occupation.

#### Scenario: Pupils and apprentices
- **WHEN** a row has occupation `Schüler/in` or `Lehrling`
- **THEN** the applicant is at most 20 or 24 years old respectively, and `education`, if not missing, is `Pflichtschulabschluss/in Lehre`

#### Scenario: University students
- **WHEN** a row has occupation `Student/in`
- **THEN** `education`, if not missing, is `Matura` or `Universitäts-/ Hochschulabschluss`

#### Scenario: Advanced qualifications follow age
- **WHEN** a row has education `Meister` or `Universitäts-/ Hochschulabschluss`
- **THEN** the applicant is 21 or older

#### Scenario: Inherently fixed-term work
- **WHEN** a row has occupation `Lehrling`, `Saisonbeschäftigte/r` or `Soldat/in auf Zeit`
- **THEN** `temporary_job` is 1

#### Scenario: No fixed term or probation
- **WHEN** a row has a self-employed occupation, `Gesellschafter/in` or `Beamter/in (pragmatisiert)`
- **THEN** `temporary_job` and `in_probation` are 0
