# Spec Delta

## ADDED Requirements

### Requirement: One implementation of the log loss
The log loss SHALL be calculated by one shared function that leaves the formula to a library. Training, scores and comparisons of models MUST use it. A notebook may draw the formula to explain the metric.

#### Scenario: Network is trained and scored
- **WHEN** a network is trained, scored and compared with another model
- **THEN** the loss in all three places comes from the shared function

#### Scenario: Model that gives probabilities
- **WHEN** a model gives probabilities instead of raw values
- **THEN** they are turned into raw values first, and the same function calculates the loss
