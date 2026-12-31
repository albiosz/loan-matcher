# Tasks

## 1. Shared code

- [x] 1.1 Add the time split to `notebooks/model_comparison.py`; verify in notebook 03 that the parts are in order, do not overlap and cover all leads
- [x] 1.2 Add the evaluation with ranges; verify in notebook 03 that the average rate gives 0% improvement, inflated probabilities worsen only the improvement, and shuffled rows change nothing

## 2. Notebook

- [x] 2.1 Write `notebooks/03_choosing_metrics.ipynb` in the order accuracy, 50% rule, top 10%, log loss, all measures; verify that it runs top to bottom from a clean kernel and shows no individual rows
- [x] 2.2 List it in `notebooks/README.md` with the package `scikit-learn`; verify that the link resolves and that the committed notebook has no outputs

## 3. Decision and report

- [x] 3.1 Record the main measure and the meaning of "hit rate" in decision 003; verify that no open point about the hit rate remains
- [x] 3.2 Update `docs/report.md` (decision, test and evaluation, result of step 1); verify that the figures match the notebook and are labeled as synthetic
