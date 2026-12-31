# Design

## Context

See proposal.md for the motivation. A trial outside the repository, on the synthetic data (seed 42), trained on the oldest 60% and scored on the validation part (10,000 leads, 302 converting). The test part was not scored.

| Scored on validation | Improvement in log loss | Average precision | Top 10%: predicted | Top 10%: converted |
|---|---|---|---|---|
| Average rate for everyone | 0% | 0.030 | 2.9% | 3.0% |
| Logistic regression | 3.2% (1.7 to 4.4) | 0.054 | 6.3% | 6.7% |
| Logistic regression, classes rebalanced | -375% | 0.055 | 69.9% | 6.1% |
| Gradient boosting, default settings | 4.5% (3.2 to 5.8) | 0.058 | 7.6% | 6.4% |
| Noise-free signal of the generator, roughly the best possible | 5.0% (3.7 to 6.3) | 0.068 | 7.1% | 7.8% |

Ranges are 95% bootstrap ranges. The signal was turned into probabilities with a logistic regression on the training part. Two lessons:

- Always saying "no" is 97.0% accurate. Gradient boosting, read as "yes" from 50%, is also 97.0% accurate, because it never reaches 50% for any lead.
- Rebalancing leaves average precision almost unchanged, but the model then promises about 70% where 6% convert. Only a measure of the probabilities notices.

## Goals / Non-Goals

**Goals:** one setup that later steps import unchanged; numbers the author can explain in the presentation.

**Non-Goals:** choosing a cutoff for "yes", costs per lead, cross-validation, the encoding for the neural networks beyond scaling (piecewise linear encoding is steps 4 and 6).

## Decisions

- **Log loss as the main measure.** It is best only when the stated probabilities are right, rewards telling leads apart, and punishes being certain and wrong. It is also what logistic regression and the neural networks minimize in training. Alternatives: the Brier score, which is similar but reacts less to rare successes (0.9% improvement for both logistic regression and gradient boosting above, so it does not separate them); average precision, which checks only the order; accuracy, see above.
- **Shown as improvement over the average rate.** A log loss of 0.129 means little to a reader; "4.5% better than giving everyone the average" does. The numbers stay small, because about 5% is the most possible on this data.
- **Ranking measures beside it.** Average precision and ROC AUC show whether the order is good, also when the probabilities are off.
- **Precision and recall for the 10% best-scored leads as the measures to explain.** Precision: of the leads we would call first, how many convert. Recall: how many of all converting leads are among them. Both need a cutoff between "yes" and "no". The usual 50% does not work here: no lead reaches it with gradient boosting, so recall is 0% and precision is undefined. The top 10% always gives a cutoff; the share is an assumption about how many leads can be handled first and is one setting. On validation, gradient boosting reaches a precision of 6.4% and a recall of 21%, against 3% and 10% for picking at random. They are not the main measure, because they ignore whether the stated probabilities are right.
- **Calibration as a table and plot of ten groups of equal size.** It answers "when the model says 10%, do 10 in 100 convert?" directly. Equal-sized groups, because few leads get a high probability.
- **No rebalancing of the classes.** See the table above. This follows decision 003.
- **Shared code in `notebooks/model_comparison.py`.** Notebook 03 explains it, later notebooks import it. Alternatives: copying cells, which drift apart; one large notebook for all steps, which gets slow and hard to read.
- **Fill gaps with the training median plus a "was missing" feature; one-hot categories.** Simple and works for every planned model. The relationship between applicants is empty for a single applicant, so an empty category becomes its own value.
- **60/20/20 by time.** A model in use predicts later leads from earlier ones. About 300 converting leads in validation and test each.

## Risks / Trade-offs

- [About 300 converting leads make ranges wide, so close models cannot be told apart] → always show the range; do not call a small difference a win.
- [Tuning on validation makes its scores slightly too good] → the test part is scored once, at the end.
- [Notebook 01 already scored one model on the newest 20%] → it is a check of the generator and no model is chosen from it.
