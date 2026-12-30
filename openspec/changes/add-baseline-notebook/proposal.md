# Proposal

## Why

The generator (01) and the EDA (02) are finished, but no notebook trains a model yet. Before one can, the target must be corrected: it is named and described as a 30-day loan payout, while success means that the commission was received, with no time limit (`docs/decisions/001-target-definition.md`).

## What Changes

- **BREAKING** Rename the target `deducted_within_30_days` to `deducted` in the data dictionary, generator and EDA. Existing `data/synthetic_leads.csv` files must be regenerated.
- **BREAKING** `deducted` may be empty: 1 = commission received, 0 = ended for good without commission, empty = still open.
- Add three time fields to the data dictionary: `request_created_at`, `deducted_at` and `observed_until` (25 to 28 fields).
- Record in the data dictionary whether each field is known at prediction time.
- The generator simulates how long outcomes take, so recent requests can still be open.
- The EDA computes conversion on decided cases only, reports open cases, and no longer describes the target as a loan payout.
- Add `notebooks/03_baseline.ipynb`, comparing logistic regression, gradient boosting and a tabular MLP on hit rate, calibration and ranking quality.

## Capabilities

### New Capabilities
- `baseline-notebook`: the baseline model comparison: which cases and features it may use, how data is split, which models and measures it reports, and how results on synthetic data are labeled.

### Modified Capabilities
- `synthetic-data-generator`: target renamed and possibly empty, new time fields, simulated time to outcome, and what the 3% rate refers to.
- `eda-notebook`: conversion on decided cases only, and new time fields not scored.
- `project-layout`: the data dictionary names `deducted` as target and records availability at prediction time.

## Impact

- New: `notebooks/03_baseline.ipynb`.
- Edited: `notebooks/01_synthetic_data.ipynb`, `notebooks/02_eda.ipynb`, `notebooks/README.md`, `docs/data/data-dictionary.md`, `docs/data/eda-notes.md`, `docs/project/brief.md`, `README.md`, `AGENTS.md`. The journal entry of 2026-11-01 stays as written.
- Dependencies: scikit-learn (already needed by 01 but not documented) and PyTorch (new).
- Out of scope: real data, Kaggle data, extensive tuning, feature engineering, and choosing a final model.
