# 003 Baseline models and evaluation

## Context

The baseline needs models to compare and measures to compare them with. About 3% of leads are expected to convert, so always predicting "no" is already right about 97% of the time.

## Decision

- **Models:** not decided yet. Candidates so far are logistic regression, gradient boosting and a tabular MLP.
- **Evaluation:** the hit rate, and in addition calibration and ranking quality.

## Consequence

- No single number decides the comparison. Accuracy alone would hide whether a model is useful.
- **Open:** which models to use. This record is updated once that is decided.
- **Open:** what exactly "hit rate" (German: Trefferquote) means here. Suggestion, not decided: report both accuracy and the share of successes among the leads with the highest scores.
