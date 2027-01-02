# Design

## Context

See proposal.md. `notebooks/networks.py` holds the MLP with optional bins, the FT-Transformer and the training loop.

## Goals / Non-Goals

**Goals:** isolate the effect of the encoding on the FT-Transformer, and show in one table what comes from the encoding and what from the transformer.

**Non-Goals:** the best possible settings.

## Decisions

All of these were fixed before the first run.

- **Library module:** `PiecewiseLinearEmbeddings` from `rtdl_num_embeddings` calculates the bins and turns them into a token. Same package as for the MLP.
- **Version A, without the extra ReLU:** the version from the paper, a token is the bias plus one learned list per bin. Version B, which the library recommends, adds the bends on top of the plain tokenizer. A is the direct counterpart of what the MLP got and the version explained in the project, so it is the one that is compared. B is checked as another setting.
- **Up to 16 bins:** the number notebook 07 chose for the MLP. It is taken over and not chosen again, so the transformer gets no extra pick on the validation leads.
- **Only the 13 numbers get bins.** Yes/no and "was missing" columns keep their plain token, as in the MLP.
- **Everything else as in step 5:** 2 blocks, 64 numbers per token, dropout, Adam, learning rate 0.001, batches of 256, early stopping after 10 epochs, seeds 0 to 2.
- **Criterion:** the encoding helps if the lowest of the three seeds with it is above the highest seed of the FT-Transformer without it.
- **Other settings are shown, not chosen from:** up to 8 and up to 32 bins, and version B.
- **Time is measured one network at a time** for the two FT-Transformers; the other settings are trained side by side.

## Risks / Trade-offs

- [More weights leave more room to memorize] → training and validation scores are shown next to each other.
- [The best epoch and the 16 bins were chosen on the scored leads] → stated as a limitation.
- [Changing the shared code could change notebook 08] → probabilities of the plain FT-Transformer are compared before and after.
- [The library fills fields with fewer than 16 bins up with unused lists] → the notebook says that the weight count includes them.
