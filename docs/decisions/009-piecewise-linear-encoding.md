# 009 Piecewise linear encoding of the numbers

## Context

The plain MLP recognizes thresholds such as "no money left each month" only partly. The [roadmap](https://github.com/albiosz/loan-matcher/issues/19) tests piecewise linear encoding (PLE), which splits each number into bins before it enters the network. The details below were proposed by Claude; the author can change them in review.

## Decision

- **Bins from quantiles of the training part:** each bin holds about the same number of leads. The target is not used.
- **Only the 13 numbers are encoded,** and the encoding replaces the scaled number. Yes/no fields have only two values. Network, training and seeds stay as in [008](008-training-the-networks.md), so a difference comes from the encoding.
- **The package `rtdl_num_embeddings`** calculates it. It comes from the authors of the [paper](https://arxiv.org/abs/2203.05556), so no formula of our own is needed.
- **Up to 16 bins** where a later step needs one value. It scored best of 4, 8, 16 and 32 in [notebook 07](../../notebooks/07_mlp_piecewise_linear.ipynb), but 8 to 32 are about equal.

Alternatives:

- **Bins from a decision tree that sees the target:** may place the edges better, but can overfit with only 867 converting training leads. Worth a try if the encoding is tuned in step 7.
- **Extra learned layers for each number,** also described in the paper: changes the network, so the effect of the encoding alone would not be visible.

## Consequence

- On synthetic data, the encoding improves the log loss by half a percentage point on average, which is not more than the variation between seeds. It does find the threshold at 0 EUR.
- The plain MLP and the one with encoding both stay in the comparison.
- `rtdl_num_embeddings` is a new package to install, listed in the [notebooks README](../../notebooks/README.md).
