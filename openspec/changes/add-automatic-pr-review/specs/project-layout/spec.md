# Spec Delta

## MODIFIED Requirements

### Requirement: Top-level layout
The repository SHALL contain the top-level folders `notebooks/`, `data/`, `docs/`, `openspec/` and `.github/`, where `.github/` holds only GitHub configuration such as workflows. Adding another top-level folder MUST be accompanied by an update to this spec and to `README.md`.

#### Scenario: New top-level folder proposed
- **WHEN** a change adds a top-level folder
- **THEN** the change updates this spec and `README.md` to include it

#### Scenario: Looking for automation
- **WHEN** a reader looks for the GitHub Actions workflows
- **THEN** they are in `.github/workflows/`
