# Design

## Context

See proposal.md. Notebook 06 holds the network and the training loop. The design of step 3 said that this code moves to a shared module if step 4 needs it.

## Goals / Non-Goals

**Goals:** isolate the effect of the encoding; everything else stays as in step 3.

**Non-Goals:** the best possible network or the best possible bins.

## Decisions

- **`rtdl_num_embeddings`** calculates the bins and the encoding. It is written by the authors of the paper, so no formula of our own is needed. Alternative: about ten lines of our own, which would have to be tested and maintained.
- **Bins from quantiles of the training part,** so that each holds about the same number of leads. Alternative: bins from a decision tree that sees the target. They may fit thresholds better, but they add another way to overfit with only 867 converting leads.
- **Only the 13 numbers are encoded.** "Was missing" and yes/no columns have only two values, and the embeddings of the categories stay.
- **The encoding replaces the scaled number** and goes straight into the first layer, without extra learned layers. Anything more would change the network too.
- **4, 8, 16 and 32 bins.** Columns with many equal values get fewer, because equal bin edges are merged.
- **The criterion is set before the run:** the encoding helped if, for the best bin count, the lowest of its three seeds is above the highest seed of the plain MLP.
- **Notebook 06 shows the code of `networks.py` when it runs,** so that the training loop can still be read next to its explanation.

## Risks / Trade-offs

- [The best of four bin counts is picked on the scored leads] → all four are shown, and the notebook says that the best one is slightly too good.
- [More bins mean more weights in the first layer] → the number of weights is shown next to each score.
- [Moving code could change the results of notebook 06] → its scores are compared before and after.
