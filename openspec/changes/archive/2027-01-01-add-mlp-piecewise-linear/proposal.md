# Proposal

## Why

The plain MLP is behind gradient boosting, partly because it recognizes thresholds such as "no money left each month" only roughly. Piecewise linear encoding (PLE) splits each number into bins before it enters the network, which should make such thresholds easier to learn. This is step 4 of the roadmap, [issue 19](https://github.com/albiosz/loan-matcher/issues/19).

## What Changes

- Add notebook `07_mlp_piecewise_linear.ipynb`: the network and training of notebook 06 with encoded numbers, four bin counts, the same three seeds, and a comparison with the plain MLP and the baselines.
- Move the network, its input preparation and the training loop from notebook 06 to `notebooks/networks.py`, so that both notebooks run the same code. Move the best baseline settings and the score table to `model_comparison.py`. The results of notebook 06 do not change.
- Add decision 009 on the encoding.

Out of scope: bins chosen with the target, other encodings, tuning (step 7) and the final test (step 8).

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `model-comparison`: adds rules for encoding numbers in bins and for sharing the network code.

## Impact

- `notebooks/07_mlp_piecewise_linear.ipynb` (new), `notebooks/networks.py` (new), `notebooks/06_mlp.ipynb`, `notebooks/model_comparison.py`, `notebooks/README.md`, `docs/decisions/009-piecewise-linear-encoding.md` (new), `docs/report.md`
- New package: `rtdl_num_embeddings`
