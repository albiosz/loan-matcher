# Proposal

## Why

The FT-Transformer moves the token of a number evenly with its value, so it found the threshold at 0 EUR of disposable income only partly. Piecewise linear encoding (PLE) solved this for the MLP. This step tests the combination, which the article behind this project describes. It is step 6 of the roadmap, [issue 21](https://github.com/albiosz/loan-matcher/issues/21).

## What Changes

- Add PLE to the FT-Transformer in `notebooks/networks.py`, as an option. Without it, the network and its results do not change.
- Add notebook `09_ft_transformer_piecewise_linear.ipynb`: explains how bins become a token, trains the FT-Transformer with and without PLE, shows all four networks (MLP and FT-Transformer, each with and without PLE) in one table, and checks other settings of the encoding.
- Add decision 011 on the version of the encoding and the number of bins.
- Bring `docs/ft-transformer-explained.md` and `docs/report.md` up to date.
- Describe the extra token more clearly: it holds a summary of the whole lead, and the prediction is made from it. The old wording, "collects what matters for the prediction", was misleading (notebook 08, `networks.py`, report).

Out of scope: tuning (step 7), bins chosen with the target, and the final test (step 8).

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `model-comparison`: adds a rule for showing where a gain comes from when two changes are combined.

## Impact

- `notebooks/09_ft_transformer_piecewise_linear.ipynb` (new), `notebooks/networks.py`, `notebooks/08_ft_transformer.ipynb` (wording), `notebooks/README.md`, `docs/decisions/011-ft-transformer-with-encoding.md` (new), `docs/ft-transformer-explained.md`, `docs/report.md`
- No new package
