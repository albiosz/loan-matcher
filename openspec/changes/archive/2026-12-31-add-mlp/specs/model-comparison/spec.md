# Spec Delta

## ADDED Requirements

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
