# Proposal

## Why

The target is named `deducted_within_30_days`, but success means that the commission was received, no matter how long it took (`docs/decisions/001-target-definition.md`).

## What Changes

- **BREAKING** Rename `deducted_within_30_days` to `deducted` in the data dictionary, notebooks 01 and 02, and the specs. An existing `data/synthetic_leads.csv` must be regenerated.
- Describe the target as the commission being received, instead of a loan payout within 30 days.

Out of scope: time fields, open cases and the baseline notebook.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `project-layout`: the data dictionary marks `deducted` as the target.
- `synthetic-data-generator`: the generated target is `deducted`.

## Impact

- `docs/data/data-dictionary.md`, `docs/project/brief.md`, `README.md`, `AGENTS.md`
- `notebooks/01_synthetic_data.ipynb`, `notebooks/02_eda.ipynb`
- Generated values stay the same; only the column name changes.
