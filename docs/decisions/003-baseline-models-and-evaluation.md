# 003 Models and evaluation

## Context

The project needs models to compare and measures to compare them with. The course is about deep learning, so the central question is whether deep learning can improve the prediction. About 3% of leads are expected to convert, so always predicting "no" is already right about 97% of the time.

## Decision

- **Baselines, kept short:** logistic regression, random forest and histogram-based gradient boosting (`HistGradientBoostingClassifier`).
- **Deep learning, the main part:** an MLP (simple neural network) and an FT-Transformer (a transformer for table data), each with and without piecewise linear encoding of the numbers, then tuned.
- **Step by step:** each step changes one thing, states an expectation first and records the result, also when it did not help. The steps are in the [roadmap](https://github.com/albiosz/loan-matcher/issues/25).
- **Evaluation:** the hit rate, and in addition calibration and ranking quality.

Reasons: a simple model comes first as a reference. The two ensembles are known from the [course notebook](../../notebooks/examples/06_ensemble_learning_and_random_forests.ipynb). The transformer and the encoding come from an [article](../references/links.md) that inspired the project. With two networks and two encodings, it is visible whether a gain comes from the transformer or from the encoding.

Alternatives:

- **CatBoost:** another boosting library to learn. In a quick trial on synthetic data (one split, barely tuned) it was not better than histogram-based gradient boosting (ROC AUC 0.67 for both).
- **AdaBoost:** clearly weaker in the same trial (0.64).
- **`GradientBoostingClassifier`:** about as good (0.68), but slower, and it does not handle missing values itself.
- **Stacking:** optional at the end, to keep the baseline part short.

## Consequence

- No single number decides the comparison. Accuracy alone would hide whether a model is useful.
- **Open:** what exactly "hit rate" (German: Trefferquote) means here. Suggestion, not decided: report both accuracy and the share of successes among the leads with the highest scores.
