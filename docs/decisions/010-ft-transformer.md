# 010 FT-Transformer

## Context

The [roadmap](https://github.com/albiosz/loan-matcher/issues/20) tests whether a network that compares the fields of a lead with each other (attention) beats the plain MLP. The model itself was chosen in [003](003-baseline-models-and-evaluation.md). The details below were proposed by Claude; the author can change them in review.

## Decision

- **The package `rtdl_revisiting_models`** provides the network. It comes from the authors of the [paper](https://arxiv.org/abs/2106.11959), like the package for the encoding ([009](009-piecewise-linear-encoding.md)).
- **Size:** 2 blocks, 64 numbers per token, 8 attention heads, 20% dropout on the attention and 10% in the small network of each block. Two blocks let the fields look at each other before the prediction reads them. The library suggests 128 numbers for two blocks; half of that is faster and leaves less room to memorize.
- **Same inputs and training as the MLP** ([008](008-training-the-networks.md)), without the encoding in bins. A difference then comes from the network.
- **Category values that training never saw** get zeros, as in the MLP. The library adds the same learned list to every value of a field, so such a token only says which field it is.
- **Better means:** the lowest of three seeds is above the highest seed of the plain MLP. This was fixed before the first run.

Alternatives:

- **Our own network from PyTorch's attention layers:** more code to test and explain, with the same result at best.
- **The paper's optimizer settings** (AdamW, learning rate 0.0001): would change the training together with the network. The learning rate is tuned in step 7.

## Consequence

- On synthetic data, the FT-Transformer is better than the plain MLP by this criterion (4.6% and 3.1% improvement in log loss on average). It is on the level of gradient boosting, not better.
- One training takes roughly 25 times as long as for the MLP, more than two minutes without a graphics card.
- One or three blocks and smaller tokens score about the same ([notebook 08](../../notebooks/08_ft_transformer.ipynb)). The size is therefore reasonable, not proven best, and is tuned in step 7.
- `rtdl_revisiting_models` is a new package to install, listed in the [notebooks README](../../notebooks/README.md).
