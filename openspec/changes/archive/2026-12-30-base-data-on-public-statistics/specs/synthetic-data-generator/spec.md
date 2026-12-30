## MODIFIED Requirements

### Requirement: Output location and privacy
The generator SHALL be a numbered notebook in `notebooks/` that writes one CSV file to the git-ignored `data/` folder, with one row per application, and MUST NOT use or contain real customer data or statistics computed from company data. Published statistics MAY be used.

#### Scenario: Output is not committed
- **WHEN** the generator writes its CSV to `data/`
- **THEN** git ignores the file

#### Scenario: No real data involved
- **WHEN** the generator runs
- **THEN** every value is drawn from the simulation, and neither records nor statistics come from company data

### Requirement: Occupations follow the data dictionary
`occupation_group` SHALL only take values from the "Occupations" list in the data dictionary, spelled exactly as listed there, and the generator MUST fail if its own list of occupations differs from that list. The generator documentation SHALL state which shares and incomes are based on public statistics and that all others, and every conversion effect, are assumptions.

#### Scenario: Valid occupations only
- **WHEN** the generator writes its output
- **THEN** every non-missing `occupation_group` value is one of the documented occupations, and every documented occupation occurs with default settings

#### Scenario: Occupation list changed in the dictionary
- **WHEN** an occupation is added to, removed from or respelled in the dictionary but not in the generator
- **THEN** the run fails with an occupation mismatch and writes no output

### Requirement: Household values follow the data dictionary
`relationship_between_applicants`, `living_arrangements` and `education` SHALL only take values from their lists in the data dictionary, spelled exactly as listed there, and the generator MUST fail if one of its own lists differs. The generator documentation SHALL state which shares, housing costs and income effects are based on public statistics and which are assumptions.

#### Scenario: Valid values only
- **WHEN** the generator writes its output
- **THEN** every non-missing value of the three fields is documented, and every documented value occurs with default settings

#### Scenario: List changed in the dictionary
- **WHEN** a value is added to, removed from or respelled in the dictionary but not in the generator
- **THEN** the run fails with a message naming the field and writes no output

### Requirement: Synthetic results are labeled as a pipeline check
The generator notebook SHALL state that the relationships between columns and the conversion are assumptions, even where single columns follow public statistics, and that model scores on synthetic data confirm the pipeline works but MUST NOT be presented as expected performance on real leads.

#### Scenario: Reader looks for limitations
- **WHEN** a reader opens the notebook
- **THEN** its introduction and conclusion state that synthetic scores say nothing about real-data performance

## ADDED Requirements

### Requirement: Single columns follow public statistics
Where usable published figures for Austria exist, the generator SHALL base the distribution of single columns on them and weight them towards people who borrow. `docs/data/public-statistics.md` SHALL list each figure with its source, year and use, and SHALL name what stays an assumption. In the generator, values based on public statistics and assumed values SHALL be distinguishable.

#### Scenario: Reader checks a figure
- **WHEN** a reader wants to know where a share or amount marked as public comes from
- **THEN** `docs/data/public-statistics.md` gives the published figure, a link to its source and how it was converted

#### Scenario: Key figures drift
- **WHEN** the generator runs with at least 50,000 rows and a compared figure is further from the published one than its tolerance
- **THEN** the notebook stops with an error naming the figure

#### Scenario: Applicants differ from the population
- **WHEN** a group borrows more often than others according to the statistics, such as tenants
- **THEN** its share among the generated leads is higher than its share in the population
