# Proposal

## Why

The plain MLP takes all fields of a lead as one long row of numbers. The FT-Transformer, a network made for tables, can compare the fields of a lead with each other. This step tests whether that helps. It is step 5 of the roadmap, [issue 20](https://github.com/albiosz/loan-matcher/issues/20).

## What Changes

- Add notebook `08_ft_transformer.ipynb`: explains the idea, trains a small FT-Transformer from scratch with the same split, seeds and training as the plain MLP, compares both with the baselines, reports the training time and checks a few other sizes.
- Add the FT-Transformer to `notebooks/networks.py`. The training loop takes the network as a setting and measures its time. The results of notebooks 06 and 07 do not change.
- Remove two unused colors from notebook 07.
- Add decision 010 on the design of the FT-Transformer.

Out of scope: piecewise linear encoding in the FT-Transformer (step 6), tuning (step 7) and the final test (step 8).

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `model-comparison`: adds a rule for comparing network designs, including their training time.

## Impact

- `notebooks/08_ft_transformer.ipynb` (new), `notebooks/networks.py`, `notebooks/07_mlp_piecewise_linear.ipynb`, `notebooks/README.md`, `docs/decisions/010-ft-transformer.md` (new), `docs/report.md`
- New package: `rtdl_revisiting_models`
