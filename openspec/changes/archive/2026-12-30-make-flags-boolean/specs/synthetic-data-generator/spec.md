# Spec Delta

## MODIFIED Requirements

### Requirement: Units and field semantics are stated
The generator documentation SHALL state its assumed units and field semantics: money in EUR per month, durations in months, age in years, flags and the target `deducted` as true/false, `main_income` as the first applicant's net income, `other_income` as all remaining income, `disposable_income` as incomes minus total expenses minus open credit installments, and `employment_duration` of 0 as not currently employed.

#### Scenario: Disposable income identity
- **WHEN** any row is checked
- **THEN** `disposable_income` equals `main_income + other_income - total_expenses - open_credit_monthly_installments`

#### Scenario: Reader checks the units
- **WHEN** a reader opens the generator notebook
- **THEN** the assumed units are stated in its introduction

### Requirement: Applicant and household plausibility
Generated records SHALL be internally plausible: applicants are at least 18 years old, `relationship_between_applicants` is present only when `two_applicants` is true, and employment and residence durations do not exceed what the applicant's age allows.

#### Scenario: Single applicant
- **WHEN** `two_applicants` is false
- **THEN** `relationship_between_applicants` is empty

#### Scenario: Tenure bounded by age
- **WHEN** a row has a non-missing `employment_duration`
- **THEN** it does not exceed the months since the applicant turned 18, except that an employed applicant always has at least 1 month

#### Scenario: Retirement follows age
- **WHEN** a row has occupation `pensioner`
- **THEN** the applicant is 63 or older

### Requirement: Mini jobs and regular employment
`mini_job` SHALL be true only for applicants whose occupation is not a regular job (`pensioner`, `student`, `pupil`, `unemployed`, `housewife`, `conscript`), and `in_probation` SHALL be true only for employed applicants. Applicants on leave (`parent_employee`, `parent_worker`), on short-time work or on sick pay count as employed, because their employment continues.

#### Scenario: Mini job with regular occupation
- **WHEN** the occupation is any other documented value
- **THEN** `mini_job` is false and `employment_duration`, if not missing, is at least 1

#### Scenario: Probation without employment
- **WHEN** `employment_duration` is 0
- **THEN** `in_probation` is false

#### Scenario: Mini job counts as employment
- **WHEN** `mini_job` is true
- **THEN** `employment_duration` is at least 1

### Requirement: Occupation fits the other fields
Occupations and education levels tied to a stage of life SHALL only be given to applicants of a fitting age, and employment fields and education SHALL fit the occupation.

#### Scenario: Pupils and apprentices
- **WHEN** a row has occupation `pupil` or `apprentice`
- **THEN** the applicant is at most 20 or 24 years old respectively, and `education`, if not missing, is `compulsory_school`

#### Scenario: University students
- **WHEN** a row has occupation `student`
- **THEN** `education`, if not missing, is `matura` or `university`

#### Scenario: Advanced qualifications follow age
- **WHEN** a row has education `master_craftsman` or `university`
- **THEN** the applicant is 21 or older

#### Scenario: Inherently fixed-term work
- **WHEN** a row has occupation `apprentice`, `seasonal_worker` or `time_soldier`
- **THEN** `temporary_job` is true

#### Scenario: No fixed term or probation
- **WHEN** a row has a self-employed occupation, `manager_selfemployed` or `upper_official`
- **THEN** `temporary_job` and `in_probation` are false
