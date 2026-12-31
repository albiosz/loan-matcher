# Proposal

## Why

Logistic regression and neural networks cannot read text or empty cells, and they learn badly when one column is in thousands and another in single digits. If each notebook prepared the data in its own way, differences between scores could come from the preparation. This is the open part of step 1, [issue 16](https://github.com/albiosz/loan-matcher/issues/16).

## What Changes

- Add the shared preprocessing to `notebooks/model_comparison.py`: fill gaps, scale numbers, turn categories into columns, all learned from the training part only.
- Add notebook `04_preprocessing.ipynb`, which shows each step on small examples and checks the result.

Out of scope: derived features (such as payment relative to income), piecewise linear encoding (steps 4 and 6), and the form in which the FT-Transformer reads categories (step 5).

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `model-comparison`: adds rules for the shared preprocessing.

## Impact

- `notebooks/model_comparison.py`, `notebooks/04_preprocessing.ipynb` (new), `notebooks/README.md`, `docs/report.md`
