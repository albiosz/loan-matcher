# Spec Delta

## Purpose

Defines the data split, preprocessing and measures that every model in the project shares, so that differences between scores come from the models and not from the setup.

## ADDED Requirements

### Requirement: Split by time
Leads SHALL be ordered by `prediction_at` and split into the oldest 60% for training, the next 20% for validation and the newest 20% for the test. Every model MUST use this split.

#### Scenario: Order of the parts
- **WHEN** the data is split
- **THEN** no training lead is newer than a validation lead, and no validation lead is newer than a test lead

#### Scenario: Every lead is used once
- **WHEN** the data is split
- **THEN** each lead is in exactly one part

### Requirement: Test part stays untouched
Models SHALL be compared and tuned on the validation part only. The test part MUST NOT be scored before the final test (step 8 of the roadmap).

#### Scenario: Comparing models before the final test
- **WHEN** a notebook for steps 1 to 7 reports a score
- **THEN** the score comes from the validation part

### Requirement: Preprocessing learned from training only
Missing values SHALL be filled, numbers scaled and categories encoded with values learned from the training part only. The target, `application_id` and `prediction_at` MUST NOT be features.

#### Scenario: Validation data changes
- **WHEN** the values in the validation part change
- **THEN** the learned preprocessing stays the same

#### Scenario: Category not seen in training
- **WHEN** a later lead has a category that the training part does not contain
- **THEN** preprocessing still works and marks none of the known categories

#### Scenario: Missing value
- **WHEN** a numeric value is missing
- **THEN** it is filled and an extra feature records that it was missing

### Requirement: Same measures for every model
Every model SHALL give a probability per lead and be scored by one shared evaluation. The main measure is log loss, shown as the improvement over a reference that gives every lead the training part's average rate. The evaluation also returns average precision, ROC AUC, precision and recall for the 10% best-scored leads and the base rate. Accuracy MUST NOT be used to choose a model.

#### Scenario: Model that gives everyone the average rate
- **WHEN** every lead gets the average rate of the training part
- **THEN** the improvement is 0%, average precision and precision among the top 10% equal the base rate, recall is 10%, and ROC AUC is 0.5

#### Scenario: Right order, wrong probabilities
- **WHEN** all probabilities of a model are made far too high without changing their order
- **THEN** the ranking measures stay the same and the improvement gets worse

#### Scenario: Model that is certain and wrong
- **WHEN** a converting lead gets a probability of 0
- **THEN** the log loss is large but finite

### Requirement: Predicted and real rates are compared
The evaluation SHALL group leads by predicted probability and show, for each group, the average prediction next to the share that really converted.

#### Scenario: Trustworthy probabilities
- **WHEN** a group of leads has an average prediction of 10% and about 10 in 100 of them convert
- **THEN** the group lies on the line that marks a perfect match

### Requirement: Ties do not favor a model
When leads at the edge of the top 10% share the same score, precision and recall SHALL count them by their average success, so that the order of the rows has no influence.

#### Scenario: Rows are shuffled
- **WHEN** the rows are shuffled together with their scores
- **THEN** every measure stays the same

### Requirement: Uncertainty is shown
The improvement in log loss, average precision, and precision and recall for the top 10% SHALL be reported with a 95% range, because the validation part has only about 300 converting leads.

#### Scenario: Reading a score
- **WHEN** a model's scores are shown
- **THEN** these measures appear with their range, and the same seed gives the same range

### Requirement: Synthetic results are labeled
A notebook that shows scores on synthetic data SHALL state that they check the pipeline and say nothing about real leads.

#### Scenario: Reader looks at a score
- **WHEN** a reader opens the notebook
- **THEN** its introduction and conclusion state this limitation
