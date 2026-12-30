# Spec Delta

## Purpose

Defines the baseline notebook that compares simple models for predicting whether a lead's commission is received: which cases and features it may use, how it evaluates the models, and what may be concluded from the results.

## ADDED Requirements

### Requirement: Dataset input and validation
The notebook SHALL be `notebooks/03_baseline.ipynb`, read one CSV file whose path is a parameter (default `data/synthetic_leads.csv`), and MUST stop before training if the columns differ from the data dictionary.

#### Scenario: Real export arrives
- **WHEN** the path points to a real export in the dictionary's schema
- **THEN** the notebook runs without changes to its logic

#### Scenario: Outdated file
- **WHEN** the file still has `deducted_within_30_days` instead of `deducted`
- **THEN** the notebook stops and names the missing and extra columns

### Requirement: Open cases are never failures
The notebook MUST NOT treat a case with an empty `deducted` as a failure. Open cases SHALL be left out of training and evaluation, and their number SHALL be reported.

#### Scenario: Open case in the data
- **WHEN** a row has an empty `deducted`
- **THEN** it is in no training, validation or test set and is counted as open

### Requirement: Only mature requests are used
The notebook SHALL leave out every request created less than a configurable number of days before `observed_until`, whether or not it has a label, and SHALL show the share of open cases by request month so that the number can be judged.

#### Scenario: Recent case decided quickly
- **WHEN** a request is younger than the configured age and already has a label
- **THEN** it is left out like the open requests of the same age

#### Scenario: Too many open cases remain
- **WHEN** more than 5% of the requests that are old enough are still open
- **THEN** the notebook warns that the results may be biased towards quickly decided cases

### Requirement: Features known at prediction time
The notebook SHALL use as features only fields that the data dictionary marks as known at prediction time (`yes` or `assumed`), and SHALL list the features that are only assumed to be known.

#### Scenario: Field not known at prediction time
- **WHEN** a field is marked `no`
- **THEN** no model receives it

#### Scenario: Selected feature has no marking
- **WHEN** a field that the notebook wants to use has no marking in the dictionary
- **THEN** the notebook stops and names the field

#### Scenario: Identifiers and times
- **WHEN** the feature list is shown
- **THEN** it does not contain `application_id`, `deducted` or any time field

### Requirement: Chronological split
The notebook SHALL split the usable cases by `request_created_at` into training, validation and test sets, in that order in time, and all models SHALL use the same split. Everything learned from data, including preprocessing, MUST be learned from the training set, and the validation set MAY only be used to stop training.

#### Scenario: Order in time
- **WHEN** the split is made
- **THEN** no validation request is older than a training request and no test request is older than a validation request

#### Scenario: Test set untouched
- **WHEN** models are trained or their training is stopped early
- **THEN** the test set is not used

### Requirement: Models compared
The notebook SHALL compare logistic regression, gradient boosting and a tabular MLP, next to a reference that predicts the training conversion rate for every lead.

#### Scenario: Comparison table
- **WHEN** the notebook has run
- **THEN** one table shows the three models and the reference with the same measures on the same test set

### Requirement: Hit rate in context
The notebook SHALL report the accuracy of each model next to the accuracy of always predicting 0, and the share of successes among the 10% of leads with the highest scores next to the overall conversion rate. Leads tied at the 10% cut-off SHALL count proportionally, so the result does not depend on row order.

#### Scenario: All scores equal
- **WHEN** a model gives every lead the same score, as the reference does
- **THEN** its success share in the top 10% equals the overall conversion rate

#### Scenario: Model never predicts a success
- **WHEN** a model's accuracy equals that of always predicting 0
- **THEN** the table makes this visible because both values are shown

### Requirement: Calibration
The notebook SHALL report for each model the Brier score and the mean predicted probability next to the observed conversion rate, and SHALL show a calibration plot with groups that hold equal numbers of leads.

#### Scenario: Overconfident model
- **WHEN** a model predicts on average twice the observed conversion rate
- **THEN** the reader can see it in the table and in the calibration plot

### Requirement: Ranking quality
The notebook SHALL report the ROC AUC and the average precision of each model, the latter next to the overall conversion rate as its reference value.

#### Scenario: Ranking no better than chance
- **WHEN** a model ranks leads at random
- **THEN** its ROC AUC is about 0.5 and its average precision is about the conversion rate

### Requirement: Results are aggregates and labeled
The notebook MUST NOT display individual rows or identifiers. Its introduction and conclusion SHALL state that scores on synthetic data only show that the pipeline works, and MUST NOT name a best model for real leads on that basis.

#### Scenario: Run on synthetic data
- **WHEN** a reader opens the conclusion after a run on synthetic data
- **THEN** it says that the ranking of the models does not carry over to real leads

### Requirement: Reproducible and indexed
The notebook SHALL run top to bottom from a clean kernel, SHALL use a seed set in its parameters, and SHALL be listed in `notebooks/README.md` with its purpose and packages.

#### Scenario: Same settings twice
- **WHEN** the notebook runs twice on the same machine with the same settings
- **THEN** both runs show the same results table
