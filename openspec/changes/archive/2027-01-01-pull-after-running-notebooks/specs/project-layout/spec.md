# Spec Delta

## ADDED Requirements

### Requirement: Pulling after running notebooks
The one-time setup in `notebooks/README.md` SHALL configure each clone so that a notebook with only changed outputs does not block `git pull`, and SHALL explain what happens to local edits and outputs.

#### Scenario: Pull after running a notebook
- **WHEN** a notebook was only run locally and the pull updates the same notebook
- **THEN** the pull succeeds without a manual stash or commit

#### Scenario: Pull with real edits
- **WHEN** a notebook has local edits to its code or text
- **THEN** the pull keeps them, in the notebook or, after a conflict, also in the stash

#### Scenario: Keeping outputs
- **WHEN** a contributor wants to keep local outputs during a pull
- **THEN** `notebooks/README.md` gives the command for it
