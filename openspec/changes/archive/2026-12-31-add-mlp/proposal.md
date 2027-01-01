# Proposal

## Why

Deep learning is the main part of the project, and no network has been trained yet. A plain MLP shows where deep learning starts and is the reference for the encoding and the FT-Transformer. This is step 3 of the roadmap, [issue 18](https://github.com/albiosz/loan-matcher/issues/18).

## What Changes

- Add notebook `06_mlp.ipynb`: an MLP with embeddings for the categories, a training loop with early stopping, learning curves, three random seeds, a comparison with the baselines, and a comparison of different numbers and sizes of layers that explains the architecture.
- Add decision 008 on how the networks are trained.

Out of scope: piecewise linear encoding (step 4), tuning (step 7) and the final test (step 8).

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `model-comparison`: adds rules for training and scoring neural networks.

## Impact

- `notebooks/06_mlp.ipynb` (new), `notebooks/README.md`, `docs/decisions/008-training-the-networks.md` (new), `docs/report.md`
- New package: `torch`
