## ADDED Requirements

### Requirement: Occupations follow the data dictionary
`occupation_group` SHALL only take values from the "Occupations" list in the data dictionary, spelled exactly as listed there, and the generator MUST fail if its own list of occupations differs from that list. The generator documentation SHALL state that the share, income and conversion effect of each occupation are assumptions.

#### Scenario: Valid occupations only
- **WHEN** the generator writes its output
- **THEN** every non-missing `occupation_group` value is one of the documented occupations, and every documented occupation occurs with default settings

#### Scenario: Occupation list changed in the dictionary
- **WHEN** an occupation is added to, removed from or respelled in the dictionary but not in the generator
- **THEN** the run fails with an occupation mismatch and writes no output

### Requirement: Occupation fits the other fields
Occupations tied to a stage of life SHALL only be given to applicants of a fitting age, and employment fields SHALL fit the occupation.

#### Scenario: Pupils and apprentices
- **WHEN** a row has occupation `Schüler/in` or `Lehrling`
- **THEN** the applicant is at most 20 or 24 years old respectively, and `education` is not `university`

#### Scenario: Inherently fixed-term work
- **WHEN** a row has occupation `Lehrling`, `Saisonbeschäftigte/r` or `Soldat/in auf Zeit`
- **THEN** `temporary_job` is 1

#### Scenario: No fixed term or probation
- **WHEN** a row has a self-employed occupation, `Gesellschafter/in` or `Beamter/in (pragmatisiert)`
- **THEN** `temporary_job` and `in_probation` are 0

## MODIFIED Requirements

### Requirement: Applicant and household plausibility
Generated records SHALL be internally plausible: applicants are at least 18 years old, `relationship_between_applicants` is present only when `two_applicants` is 1, and employment and residence durations do not exceed what the applicant's age allows.

#### Scenario: Single applicant
- **WHEN** `two_applicants` is 0
- **THEN** `relationship_between_applicants` is empty

#### Scenario: Tenure bounded by age
- **WHEN** a row has a non-missing `employment_duration`
- **THEN** it does not exceed the months since the applicant turned 18, except that an employed applicant always has at least 1 month

#### Scenario: Retirement follows age
- **WHEN** a row has occupation `Pensionist/in`
- **THEN** the applicant is 63 or older

### Requirement: Mini jobs and regular employment
`mini_job` SHALL be 1 only for applicants whose occupation is not a regular job (`Pensionist/in`, `Student/in`, `Schüler/in`, `Arbeitslose/ Sozialhilfe/ ohne Beschäftigung`, `Hausfrau/-mann`, `Präsenzdienst/ Zivildienst/ FSJ / FÖJ`), and `in_probation` SHALL be 1 only for employed applicants. Applicants on leave (`in Karenz`), on short-time work or on sick pay count as employed, because their employment continues.

#### Scenario: Mini job with regular occupation
- **WHEN** the occupation is any other documented value
- **THEN** `mini_job` is 0 and `employment_duration`, if not missing, is at least 1

#### Scenario: Probation without employment
- **WHEN** `employment_duration` is 0
- **THEN** `in_probation` is 0

#### Scenario: Mini job counts as employment
- **WHEN** `mini_job` is 1
- **THEN** `employment_duration` is at least 1
