# Proposal

## Why

`deducted` answers a yes/no question, but it is generated as the integers 0 and 1. A boolean says what it means.

## What Changes

- The generator writes `deducted` as `True` or `False`.
- The EDA reads `deducted` as a boolean. Files that still contain 0 and 1 keep working; other values stop the notebook.
- The data dictionary gives its type as boolean.

Out of scope: the other flags (`two_applicants`, `temporary_job`, `mini_job`, `in_probation`) stay 0/1.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `synthetic-data-generator`: the target is a boolean instead of a 0/1 flag.

## Impact

- `notebooks/01_synthetic_data.ipynb`, `notebooks/02_eda.ipynb`
- `docs/data/data-dictionary.md`, `docs/data/eda-notes.md`
- Generated outcomes do not change, only how they are written.
