# 007 Preprocessing

## Context

Logistic regression and neural networks need a table of numbers without gaps and with columns of similar size. If each notebook prepared the data differently, differences between scores could come from the preparation. The approach was proposed by Claude; the author can change it in review.

## Decision

- **One shared preparation, learned from the training part only.** Later leads are not known when a model is trained.
- **Missing numbers:** the training median, plus a column "was missing". The median is not pulled up by a few very high values, and a missing value can be a hint. The extra column exists only for numbers that have gaps in the training part; for the others it would always be 0 there, so a model could learn nothing from it.
- **Missing categories:** an own value `not_given`. An empty relationship simply means a single applicant.
- **Numbers:** scaled to average 0 and standard deviation 1.
- **Categories:** one column per value. A value that training never saw gets 0 in all of them.

Alternatives:

- **Dropping leads with gaps:** loses converting leads, and a new lead with a gap could not be scored.
- **Logarithm for money amounts:** fails for a negative disposable income. It can be tried during tuning.
- **Numbering the categories:** suggests an order that does not exist.

## Consequence

- Models use `make_preprocessor` in `notebooks/model_comparison.py`, explained in [notebook 04](../../notebooks/04_preprocessing.ipynb).
- Rare occupations give columns that are almost always 0. This is accepted to keep the preparation simple.
- The networks read categories as embeddings ([008](008-training-the-networks.md)) and can read numbers in bins ([009](009-piecewise-linear-encoding.md)). These are separate steps, so their effect stays visible.
