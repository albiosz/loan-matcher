# Proposal

## Why

Most fields in the data dictionary have no data type, so a reader has to look them up in the notebooks.

## What Changes

- Give every field a type: integer, decimal, boolean, datetime or categorical.
- Require a type for each field, so new fields get one too.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `project-layout`: the data dictionary states a type for each field.

## Impact

- `docs/data/data-dictionary.md`, and one sentence in `notebooks/02_eda.ipynb` that said the dictionary has no types
- The types come from the synthetic data and still have to be checked against the real export.
