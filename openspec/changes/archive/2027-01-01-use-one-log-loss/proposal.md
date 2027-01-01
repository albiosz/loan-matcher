# Proposal

## Why

The log loss was calculated through three functions: PyTorch's for training, scikit-learn's for scores and our own for comparing models. The author wants one function everywhere and no formula of our own to maintain, see [issue 31](https://github.com/albiosz/loan-matcher/issues/31).

## What Changes

- Add `log_loss_per_lead` to `notebooks/model_comparison.py`, which only calls PyTorch. Training, `loss_per_lead`, `improvement` and notebook 03 use it.
- Update the figures of the MLP in the report: a different rounding in the last digit grows during training and changes a few of them slightly.

Out of scope: the drawing of the formula in notebook 03, which explains the metric.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `model-comparison`: adds the rule that the log loss has one implementation.

## Impact

- `notebooks/model_comparison.py`, `notebooks/03_choosing_metrics.ipynb`, `notebooks/06_mlp.ipynb`, `notebooks/README.md`, decisions 003 and 008, `docs/report.md`
- The baseline notebooks now need `torch`
