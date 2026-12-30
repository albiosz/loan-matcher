# Spec Delta

## ADDED Requirements

### Requirement: Report material
`docs/report.md` SHALL collect the material that is relevant for the project report, ordered by the grading criteria in `docs/project/requirements.md`. It SHALL give the reasons behind choices and link to the source of each topic instead of repeating all details. Parts of the project that have not happened yet MUST be marked as open, and results on synthetic data MUST be labeled as such.

#### Scenario: Work that matters for the report
- **WHEN** a change adds or alters a decision, a dataset, a model, a result or a lesson that a grading criterion asks about
- **THEN** the same change updates `docs/report.md`

#### Scenario: Model chosen
- **WHEN** the author chooses a model
- **THEN** the choice, its reason and the alternatives are recorded in `docs/decisions/` and added to `docs/report.md` without a separate request

#### Scenario: Update forgotten
- **WHEN** a pull request changes something a grading criterion asks about but not `docs/report.md`
- **THEN** the pull request review reports it

#### Scenario: Work that does not matter for the report
- **WHEN** a change only affects tooling or wording
- **THEN** `docs/report.md` stays unchanged

#### Scenario: Criterion without any work yet
- **WHEN** nothing has been done for a grading criterion
- **THEN** its section says so and contains no assumed results

#### Scenario: Personal reflection
- **WHEN** a lesson is recorded for the self-reflection
- **THEN** it states what happened, and the author's own opinions are left for the author to write
