# Tasks

## 1. Shared setup

- [ ] 1.1 Add the time split to `notebooks/model_comparison.py`; verify in notebook 03 that the parts are in order, do not overlap and cover all leads
- [ ] 1.2 Add the preprocessing, fitted on training only; verify that changed validation data does not alter it, and that a missing value and an unknown category work
- [ ] 1.3 Add the evaluation with ranges; verify that the average rate gives 0% improvement, inflated probabilities worsen only the improvement, and shuffled rows change nothing

## 2. Notebook

- [ ] 2.1 Write `notebooks/03_fair_comparison.ipynb` with goal, split, preprocessing, measures and conclusion, using "always no", the average rate and random probabilities; verify that it runs top to bottom from a clean kernel and shows no individual rows
- [ ] 2.2 List it in `notebooks/README.md` with the package `scikit-learn`; verify that the link resolves and that the committed notebook has no outputs

## 3. Decision and report

- [ ] 3.1 Record the main measure and the meaning of "hit rate" in decision 003, after pull request 26 is merged; verify that no open point about the hit rate remains
- [ ] 3.2 Update `docs/report.md` (preprocessing, test and evaluation, result of step 1); verify that the figures match the notebook and are labeled as synthetic
