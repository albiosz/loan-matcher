## ADDED Requirements

### Requirement: Ages do not pile up at the limits
The generator SHALL draw applicant ages between 18 and 75 and MUST NOT move ages outside that range to the nearest limit.

#### Scenario: Youngest and oldest applicants
- **WHEN** applicants are counted by age
- **THEN** the counts at 18 and at 75 are in line with those of the neighboring ages
