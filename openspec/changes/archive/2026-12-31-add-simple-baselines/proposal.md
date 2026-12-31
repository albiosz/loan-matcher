# Proposal

## Why

Deep learning only counts as an improvement if it beats simple models. Their scores are missing so far. This is step 2 of the roadmap, [issue 17](https://github.com/albiosz/loan-matcher/issues/17).

## What Changes

- Add notebook `05_simple_baselines.ipynb`: logistic regression, random forest and histogram-based gradient boosting, each with a few values of one setting, compared in one table.
- Add `compare` to `notebooks/model_comparison.py`, which gives the difference between two models with a 95% range.

Out of scope: thorough tuning, rebalancing the rare class, stacking, and the final test.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `model-comparison`: adds rules for the baselines and for comparing two models.

## Impact

- `notebooks/05_simple_baselines.ipynb` (new), `notebooks/model_comparison.py`, `notebooks/README.md`, `docs/report.md`, `docs/decisions/003-baseline-models-and-evaluation.md`
