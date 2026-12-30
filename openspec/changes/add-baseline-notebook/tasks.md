# Tasks

## 1. Correct the target and add the time fields

- [ ] 1.1 Update `docs/data/data-dictionary.md`: rename the target to `deducted` with the meaning of 1, 0 and empty, add `request_created_at`, `deducted_at` and `observed_until`, and add the last column "Known at prediction time"; verify that the field parsing of notebook 01 returns 28 names and every field has a marking
- [ ] 1.2 Update `notebooks/01_synthetic_data.ipynb`: new target name, time fields, simulated durations with their settings and a separate random generator, assertions for the new scenarios, and the sanity model on decided, mature cases without time fields; verify that it runs from a clean kernel, that the final conversion rate is within 0.3 points of 3%, and that the unchanged columns have the same values as before for seed 42
- [ ] 1.3 Update `notebooks/02_eda.ipynb`: new target name and meaning, time fields not scored, rates and group sizes from decided cases, open cases overall and by request month, and the conclusion; verify that it runs from a clean kernel and that comparing the file with itself gives a score of 0 for every field
- [ ] 1.4 Refresh `docs/data/eda-notes.md` with the new figures and replace "within 30 days" in `README.md`, `AGENTS.md` and `docs/project/brief.md`; verify that searching for `within_30_days` and `within 30 days` finds only the archive, the journal, the decision records, this change and the main specs, which are updated when the change is archived

## 2. Baseline data preparation

- [ ] 2.1 Install scikit-learn and PyTorch (CPU) into `.venv` and add both to the package list in `notebooks/README.md`; verify that both import
- [ ] 2.2 Create `notebooks/03_baseline.ipynb` with goal, parameters (path, seed, `MIN_AGE_DAYS`), loading and column check, and add it to the index in `notebooks/README.md`; verify that a file with the old target name stops the notebook with a message
- [ ] 2.3 Add case selection (open cases, minimum age, open share by month, warning above 5%) and feature selection from the dictionary; verify with assertions that no open or too recent request remains and that no identifier, target or time field is a feature
- [ ] 2.4 Add the chronological 60/20/20 split and preprocessing fitted on the training set; verify the order in time with assertions and show size and conversion rate per set

## 3. Models and evaluation

- [ ] 3.1 Add the constant reference, logistic regression and gradient boosting; verify that each returns probabilities between 0 and 1 for the full test set
- [ ] 3.2 Add the PyTorch MLP with early stopping on validation loss and fixed seeds; verify that training stops before the epoch limit and that two runs give the same results
- [ ] 3.3 Add the results table (accuracy next to always 0, success share in the top 10%, Brier score, mean prediction next to the observed rate, ROC AUC, average precision) and the calibration plot; verify that the reference has ROC AUC 0.5 and a top 10% success share equal to the conversion rate, and that no model's ROC AUC exceeds the noise-free signal from notebook 01 by more than chance
- [ ] 3.4 Write introduction and conclusion: synthetic scores only test the pipeline, no winner is named, label rule and late labels are stated as limitations; verify against the requirement "Results are aggregates and labeled"

## 4. Integration check

- [ ] 4.1 Run 01, 02 and 03 in order from clean kernels, confirm that the staged notebooks have no outputs or execution counts, and record the session in `docs/journal/YYYY-MM-DD.md`; verify that all three finish without errors

## Workflow follow-up

- Archive the change after review, then verify that `openspec/specs/` no longer contains `deducted_within_30_days`.
- When real data arrives, check first whether it has a final failure status and the commission date, then choose `MIN_AGE_DAYS` from the open cases by month.
