# Proposal

## Why

The project will compare several models ([roadmap](https://github.com/albiosz/loan-matcher/issues/25)). Their scores can only be compared if every model uses the same split and measures. Accuracy cannot be the measure: about 97% of leads do not convert, so a model that always says "no" is 97% accurate and useless. This is step 1, [issue 16](https://github.com/albiosz/loan-matcher/issues/16).

Every model gives a probability per lead (decision of the author, 2026-12-31). The main measure must therefore check the probabilities themselves, not only which leads come first.

## What Changes

- Add notebook `03_choosing_metrics.ipynb`: shows step by step, on one example model, why accuracy misleads, why "yes from 50%" does not work, what precision and recall for the top 10% say, and why log loss is needed too.
- Add the split and the measures as shared code that the later notebooks import, so that no step repeats or changes them.
- Make **log loss** the main measure, shown as the improvement over giving every lead the average rate. Report next to it a comparison of predicted and real rates (calibration), average precision (PR AUC), ROC AUC, and precision and recall for the 10% best-scored leads.
- Settle in decision 003 what "hit rate" means: the precision among the 10% best-scored leads.

Out of scope: preprocessing for the models that need it (the rest of step 1), comparing models (steps 2 to 7) and scoring on the test part (step 8).

## Capabilities

### New Capabilities

- `model-comparison`: the split and measures that every model in the project shares.

### Modified Capabilities

None.

## Impact

- `notebooks/03_choosing_metrics.ipynb` and `notebooks/model_comparison.py` (new), `notebooks/README.md`
- `docs/decisions/003-baseline-models-and-evaluation.md` and `docs/report.md`
- New package in use: `scikit-learn` (so far only notebook 01 uses it)
