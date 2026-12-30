# Proposal

## Why

`two_applicants`, `temporary_job`, `mini_job` and `in_probation` answer yes/no questions, but they are generated as the integers 0 and 1. The target `deducted` is already a boolean, so the dataset mixes two ways of writing the same kind of value.

## What Changes

- The generator writes the four fields as `True` or `False`.
- The EDA reads them as booleans. Files that still contain 0 and 1 keep working; other values stop the notebook.
- The data dictionary gives their type as boolean.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `synthetic-data-generator`: the four flags are booleans instead of 0/1.

## Impact

- `notebooks/01_synthetic_data.ipynb`, `notebooks/02_eda.ipynb`
- `docs/data/data-dictionary.md`
- Generated values do not change, only how they are written.
