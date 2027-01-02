# 011 FT-Transformer with piecewise linear encoding

## Context

The [roadmap](https://github.com/albiosz/loan-matcher/issues/21) tests the FT-Transformer ([010](010-ft-transformer.md)) together with the encoding of the numbers in bins ([009](009-piecewise-linear-encoding.md)). A transformer needs one token per field, so the bins of a number must first be turned into one token. The details below were proposed by Claude; the author can change them in review.

## Decision

- **The module `PiecewiseLinearEmbeddings`** from the package `rtdl_num_embeddings` does both steps. The package is already used for the MLP.
- **Version A, as in the paper:** the token is a learned start list plus one learned list per bin, each multiplied by the value of its bin.
- **Up to 16 bins,** taken over from the MLP and not chosen again. Another choice on the scored leads would favor the transformer.
- **Everything else as in 010.** A difference then comes from the encoding.
- **"It helps" means:** the lowest of three seeds with the encoding is above the highest seed without it. This was fixed before the first run.

Alternatives:

- **Version B,** which the library recommends: keeps the straight line of the plain token and learns the bends as a correction. It was checked afterwards and is not better here.
- **8 or 32 bins:** score about the same.
- **Bins from a decision tree that sees the target:** not tested, for the reason given in 009.

## Consequence

- On synthetic data, the encoding adds 0.1 percentage points on average (4.8% and 4.6% improvement in log loss), which is not more than the variation between seeds. It does find the threshold at 0 EUR.
- The gain over the MLP comes from the transformer: 1.5 points without and 1.2 points with the encoding.
- Both versions of the FT-Transformer stay in the comparison. Which one is tuned is decided in step 7.
