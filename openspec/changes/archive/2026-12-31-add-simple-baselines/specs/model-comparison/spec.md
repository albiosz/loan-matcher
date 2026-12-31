# Spec Delta

## ADDED Requirements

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
