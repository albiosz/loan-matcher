# Design

## Context

Notebooks 01 and 02 read the field list from the data dictionary and stop on any missing or extra column, so new fields must land in all three places together. Notebook 02 also divides by all rows when it prints the conversion rate and counts all rows per group, which would be wrong once `deducted` can be empty. Logic lives in notebooks; there is no shared module and no environment file. The decisions behind this change are in `docs/decisions/001` to `004`.

## Goals / Non-Goals

**Goals:**
- Correct the target first, then build the baseline on it.
- Make the effect of open cases visible on synthetic data, so the handling is tested before real data arrives.

**Non-Goals:**
- Finding the best model or tuning extensively.
- Survival models for time to commission. They are the natural next step if many real cases stay open.

## Decisions

- **One change for the target and the baseline.** The baseline cannot be written against the old target, and the rename alone has no other user. The rename is the first task group, so it can be reviewed separately.
- **Label rule (assumption):** 1 = commission received, 0 = ended for good without one, empty = open. Alternative: count a case as failed after some number of days; rejected because it brings back the time limit that was removed.
- **Minimum request age instead of only dropping open cases.** Dropping open cases alone keeps the quickly decided ones among recent requests and biases the sample. `MIN_AGE_DAYS` defaults to 90 and only selects which requests are used; it never turns an open case into a failure. For real data it is chosen from the plot of open cases by request month.
- **New time fields.** `request_created_at` and `prediction_at` stay separate because a real lead may be scored later than it was created; in synthetic data they are equal. `observed_until` is a column, not a parameter, so a file always carries its own observation date.
- **Simulated durations.** Log-normal, median 30 days for commissions and 14 days for failures, spread 0.6, `observed_until` at the end of the simulated year. These are placeholders without a source. They are drawn from a separate random generator, so existing columns keep their values for the same seed.
- **Availability column in the dictionary.** Added as the last table column, so the existing field parsing keeps working. Application fields start as `assumed`; time fields, identifiers and the target are never features, whatever their marking.
- **Split 60/20/20 by request time.** Validation is used only for early stopping. Training labels may have become known after the first test request; this cannot be excluded without a date for failures (see Risks).
- **Models.** Logistic regression and `HistGradientBoostingClassifier` from scikit-learn. The MLP uses PyTorch: two hidden layers, dropout, early stopping on validation loss. Alternative: scikit-learn's `MLPClassifier`, which needs no new package; rejected because this is a deep learning project and later models will build on the same training loop.
- **Preprocessing.** Logistic regression and MLP: median imputation with missing indicators, standardization, one-hot encoding. Gradient boosting: native missing values and categories.
- **No class weights or resampling.** They would shift the predicted probabilities and spoil calibration.
- **Measures.** Accuracy at threshold 0.5 will usually equal "always 0" at a 3% rate; that is expected and shown on purpose. The success share in the top 10% is the more useful hit rate. Calibration groups are deciles, because equal-width bins would be almost empty above 10%.

## Risks / Trade-offs

- [The company system has no final failure status] → The label rule does not work on real data. Must be checked first when access is granted; notebooks and synthetic data are unaffected.
- [The export has no commission date] → The column is delivered empty. Notebook 03 does not need its values, only the request and observation dates.
- [About 3% may refer to something other than received commissions] → It is a setting; the open point is recorded in `docs/decisions/001-target-definition.md`.
- [Few successes: about 1,100 in mature synthetic data, about 220 in the test set] → Small differences between models are noise; the notebook says so and names no winner.
- [Labels learned after the split date leak into training] → Accepted for the baseline and stated in the notebook.
- [PyTorch is a large dependency] → CPU build only; it installs on the Python 3.15 kernel the notebooks use.

## Migration Plan

Regenerate `data/synthetic_leads.csv` by running notebook 01. Older files fail the column check with a message naming the difference. To roll back, revert the commits and regenerate.

## Open Questions

- Does "about 3%" refer to received commissions, and to which period?
- Which typical durations does the business see from request to commission?
