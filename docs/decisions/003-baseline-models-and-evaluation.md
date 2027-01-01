# 003 Models and evaluation

## Context

The project needs models to compare and measures to compare them with. The course is about deep learning, so the central question is whether deep learning can improve the prediction. About 3% of leads are expected to convert, so always predicting "no" is already right about 97% of the time.

## Decision

- **Output:** every model gives a probability per lead, such as 10%, instead of only yes or no. It is the probability that the lead converts as defined in [001](001-target-definition.md): the commission is received.
- **Baselines, kept short:** logistic regression, random forest and histogram-based gradient boosting (`HistGradientBoostingClassifier`).
- **Deep learning, the main part:** an MLP (simple neural network) and an FT-Transformer (a transformer for table data), each with and without piecewise linear encoding of the numbers, then tuned.
- **Step by step:** each step changes one thing, states an expectation first and records the result, also when it did not help. The steps are in the [roadmap](https://github.com/albiosz/loan-matcher/issues/25).
- **Main metric: log loss,** shown as the improvement over giving every lead the average rate. It decides between models, because it checks the probabilities themselves.
- **One implementation of the log loss:** training, scores and comparisons all use `log_loss_per_lead` in `notebooks/model_comparison.py`, which only calls PyTorch. The author wants a single function instead of three that do the same, and no formula of our own to maintain ([issue 31](https://github.com/albiosz/loan-matcher/issues/31)).
- **Hit rate means precision and recall in the top 10%:** the 10% of leads with the highest probability count as "yes". This shows the practical use and is easy to present.
- **In addition:** calibration (predicted against real rates), average precision and ROC AUC.
- **Difference between two models:** both are scored on the same random redraws of the leads. If the 95% range of the difference includes 0, there is no clear winner. This is more precise than checking whether two separate ranges overlap (proposed by Claude, used from [notebook 05](../../notebooks/05_simple_baselines.ipynb) on).
- **Same split for every model:** the oldest 60% of the leads for training, the next 20% for validation, the newest 20% only for the final test.

Reasons: a simple model comes first as a reference. The two ensembles are known from the [course notebook](../../notebooks/examples/06_ensemble_learning_and_random_forests.ipynb). The transformer and the encoding come from an [article](../references/links.md) that inspired the project. With two networks and two encodings, it is visible whether a gain comes from the transformer or from the encoding.

Reasons for the metrics, shown in [notebook 03](../../notebooks/03_choosing_metrics.ipynb): counting "yes" from 50% does not work, because the probabilities are far lower and no lead gets there. Precision and recall only use the order of the leads, so they miss probabilities that are far too high. Log loss catches them.

Alternatives:

- **CatBoost:** would be another library to learn, for the same kind of model as histogram-based gradient boosting.
- **AdaBoost and `GradientBoostingClassifier`:** also in the course notebook, but one boosting model is enough for a short baseline. The histogram-based version is faster on many rows and handles missing values itself.
- **Accuracy as a metric:** always saying "no" already reaches 97%.
- **Average precision as the main metric:** the first idea, dropped because it also looks only at the order.
- **Log loss from scikit-learn and PyTorch side by side:** a smaller change, but it leaves two implementations.
- **Stacking:** not rejected, but postponed. It is optional at the end, to keep the baseline part short.

## Consequence

- The probabilities must be trustworthy: of the leads given 10%, about 10 in 100 should convert. The rare class is therefore not rebalanced, because that distorts them.
- Log loss alone does not show the practical use, so precision and recall are always reported with it.
- `model_comparison.py` needs PyTorch, so the baseline notebooks need it too.
- **Open:** 10% is an assumption about how many leads can be handled first. It is one setting in `notebooks/model_comparison.py`.
