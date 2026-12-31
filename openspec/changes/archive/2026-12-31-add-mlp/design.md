# Design

## Context

See proposal.md. The split, preprocessing, metrics and baselines exist. Only 867 of the 30,000 training leads converted, so overfitting is the main risk.

## Goals / Non-Goals

**Goals:** a plain network that a beginner can follow line by line, scored like the baselines.

**Non-Goals:** the best possible network.

## Decisions

The choices that hold for all networks are in [decision 008](../../../../docs/decisions/008-training-the-networks.md). In addition:

- **The code stays in the notebook,** because the training loop is what the reader should learn. If step 4 needs the same code, it moves to a shared module then.
- **Numbers come from `make_preprocessor`;** only its category columns are replaced by positions for the embeddings.
- **Learning curves show the log loss as a share of the average rate's,** so training and validation can be read on one scale.
- **Each seed is compared with the baselines on its own.** Averaging the three predictions would score an ensemble, not the network.

## Risks / Trade-offs

- [The best epoch is chosen on the scored leads] → the notebook says so. In a trial, stopping on the newest 15% of the training leads instead gave 1.2% to 2.1%, so part of the score may be this advantage; training on fewer leads also plays a part.
- [Results differ slightly between computers] → the built-in checks do not depend on exact scores.
