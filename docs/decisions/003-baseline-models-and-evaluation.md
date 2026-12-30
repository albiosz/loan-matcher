# 003 Baseline models and evaluation

Date: 2026-12-30

## Context

The baseline notebook needs a fixed set of models and measures. About 3% of leads are expected to convert, so always predicting "no" is already right about 97% of the time.

## Decision

- **Models:** logistic regression, gradient boosting and a tabular MLP, compared on the same data split.
- **Evaluation:** the hit rate, and in addition calibration and ranking quality.

## Assumptions (not confirmed)

"Hit rate" (German: Trefferquote) can be read in two ways, so both are reported:

- accuracy, always next to the accuracy of predicting "no" for everyone;
- the share of successes among the 10% of leads with the highest scores.

## Consequence

- No single number decides the comparison. Accuracy alone would hide whether a model is useful.
- Class weights and resampling are not used in the baseline, because they distort the predicted probabilities that calibration measures.
