# model-comparison Specification

## Purpose

Defines the data split and measures that every model in the project shares, so that differences between scores come from the models and not from the setup.

## Requirements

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

### Requirement: Same measures for every model
Every model SHALL give a probability per lead and be scored by one shared evaluation. The main measure is log loss, shown as the improvement over a reference that gives every lead the training part's average rate. The evaluation also returns average precision, ROC AUC, and precision and recall for the 10% best-scored leads. Accuracy MUST NOT be used to choose a model.

#### Scenario: Model that gives everyone the average rate
- **WHEN** every lead gets the average rate of the training part
- **THEN** the improvement is 0%, average precision and precision among the top 10% equal the base rate, recall is 10%, and ROC AUC is 0.5

#### Scenario: Right order, wrong probabilities
- **WHEN** all probabilities of a model are made far too high without changing their order
- **THEN** the ranking measures stay the same and the improvement gets worse

#### Scenario: Model that is certain and wrong
- **WHEN** a converting lead gets a probability of 0
- **THEN** the log loss is large but finite

### Requirement: One implementation of the log loss
The log loss SHALL be calculated by one shared function that leaves the formula to a library. Training, scores and comparisons of models MUST use it. A notebook may draw the formula to explain the metric.

#### Scenario: Network is trained and scored
- **WHEN** a network is trained, scored and compared with another model
- **THEN** the loss in all three places comes from the shared function

#### Scenario: Model that gives probabilities
- **WHEN** a model gives probabilities instead of raw values
- **THEN** they are turned into raw values first, and the same function calculates the loss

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

### Requirement: Metrics are explained by example
The repository SHALL contain a notebook that explains the choice of the measures on an example model, in this order: accuracy, the 50% rule, precision and recall for the 10% best-scored leads, log loss.

#### Scenario: Reader asks why accuracy is not used
- **WHEN** a reader runs the notebook
- **THEN** it shows a model that always says "no" next to a trained one with about the same accuracy, neither finding a converting lead

### Requirement: Preprocessing learned from training only
The shared preprocessing SHALL fill missing numbers, scale numbers and turn categories into numeric columns, with values learned from the training part only. The target, `application_id` and `prediction_at` MUST NOT be features.

#### Scenario: Validation data changes
- **WHEN** the values in the validation part change
- **THEN** the learned preprocessing stays the same

#### Scenario: Category not seen in training
- **WHEN** a lead has a category value that the training part does not contain
- **THEN** preprocessing works and marks none of the known values

#### Scenario: Missing number
- **WHEN** a number is missing in a column that has gaps in the training part
- **THEN** it is filled with the training median and an extra column records that it was missing

#### Scenario: Missing category
- **WHEN** a category is missing, such as the relationship of a single applicant
- **THEN** it counts as its own value

### Requirement: Simple baselines as reference
The repository SHALL contain a notebook that trains logistic regression, random forest and histogram-based gradient boosting with the shared split and preprocessing, tries only a few settings per model, and shows all three in one table with the shared measures. The rare class MUST NOT be rebalanced.

#### Scenario: Looking up the score to beat
- **WHEN** a reader runs the notebook
- **THEN** one table shows the measures with their ranges for the three models and for the average rate

#### Scenario: Model that memorizes its training leads
- **WHEN** a setting is tried
- **THEN** its training and validation scores are shown next to each other

### Requirement: Differences between models are tested on the same leads
A claim that one model is better than another SHALL be based on the difference in log loss improvement, scored for both models on the same random redraws of the validation leads and shown with a 95% range.

#### Scenario: Range includes 0
- **WHEN** the range of the difference includes 0
- **THEN** the notebook reports no clear winner

#### Scenario: Model compared with itself
- **WHEN** a model is compared with itself
- **THEN** the difference and its range are 0

### Requirement: Networks are trained with early stopping
A neural network SHALL be trained on the training part only, stop when its log loss on the validation part no longer improves, and keep the best epoch. The notebook SHALL show the training and validation loss per epoch, explain the curves, and state that choosing the epoch on the validation part makes the score slightly too good. The rare class MUST NOT be rebalanced.

#### Scenario: Network starts to memorize
- **WHEN** the validation loss has not improved for the set number of epochs
- **THEN** training stops and the predictions of the best epoch are scored

#### Scenario: Category not seen in training
- **WHEN** a lead has a category value that the training part does not contain
- **THEN** the network still gives a probability

### Requirement: Networks are scored over several seeds
Every neural network SHALL be trained with at least 3 random seeds and reported with the mean and the spread of its scores, next to the baselines.

#### Scenario: Reading a network's score
- **WHEN** a reader looks at the comparison table
- **THEN** it shows each seed, the mean, and the lowest and highest score

#### Scenario: Same seed again
- **WHEN** a network is trained twice with the same seed on the same computer
- **THEN** both runs give the same probabilities

### Requirement: Bins of encoded numbers come from training only
When numbers are split into bins for a network, the bin edges SHALL be learned from the training part only and without the target.

#### Scenario: Validation data changes
- **WHEN** the values in the validation part change
- **THEN** the bin edges stay the same

#### Scenario: Value outside the training range
- **WHEN** a lead has a number below or above every training value
- **THEN** the network still gives a probability

### Requirement: Effect of an encoding is isolated
A notebook that claims an effect of an encoding SHALL compare networks that differ only in the encoding, with the same seeds, and SHALL report the scores of every setting that was tried.

#### Scenario: Encoding compared with the plain network
- **WHEN** a reader looks at the comparison
- **THEN** it shows the scores of both networks over the same seeds and whether the gain is larger than the variation between seeds

### Requirement: Networks share one implementation
Network classes, their input preparation and the training loop that several notebooks use SHALL be implemented once, in a shared module next to the notebooks.

#### Scenario: Two notebooks train the same network
- **WHEN** both use the same seed and settings on the same computer
- **THEN** both get the same probabilities

### Requirement: Effect of a network design is isolated
A notebook that compares two network designs SHALL train both with the same inputs, split, seeds, optimizer settings and early stopping, and SHALL report the number of weights and the training time of each. The size of a new network and the criterion for calling it better SHALL be stated before its first run.

#### Scenario: New design compared with an earlier network
- **WHEN** a reader looks at the comparison
- **THEN** it shows the scores of both networks over the same seeds, their weights and training times, and whether the gain is larger than the variation between seeds

#### Scenario: Other sizes are tried
- **WHEN** other sizes of the new network are trained as well
- **THEN** all their scores are reported, and the comparison still uses the size stated before the first run

### Requirement: Combined changes are separated
A notebook that combines two changes which were tested alone before, such as an encoding and a network design, SHALL show all four combinations in one table, trained with the same split, seeds and training settings.

#### Scenario: Where does a gain come from
- **WHEN** a reader looks at the table
- **THEN** it shows the score without either change, with each change alone and with both, each over the same seeds
