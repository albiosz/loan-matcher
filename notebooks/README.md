# Notebooks

The notebooks are the main result of this project.

## Conventions

- Files are numbered in run/reading order: `01_eda.ipynb`, `02_baseline.ipynb`, ...
- Each notebook starts with a short goal and ends with a short conclusion.
- Course examples live in [`examples/`](examples/). Copy one to a numbered notebook before modifying it.
- Python packages used so far: `pandas`, `numpy`, `matplotlib`, `scipy`, `scikit-learn`, `torch` (PyTorch, for the neural networks and the log loss, so every notebook from 03 on needs it), `rtdl_num_embeddings` (piecewise linear encoding, needed from notebook 06 on), `rtdl_revisiting_models` (the FT-Transformer, also needed from notebook 06 on). There is no environment file yet; install them into `.venv` with `pip`.

## Stripping outputs (nbstripout)

Committed notebooks contain no cell outputs or execution counts. This keeps diffs readable and avoids merge conflicts. [`nbstripout`](https://github.com/kynan/nbstripout) does it as a git filter when you commit; your local files keep their outputs.

The filter is installed per clone (it lives in `.git/`, not in the repository), so set it up once after cloning:

```bash
source .venv/bin/activate
pip install nbstripout
nbstripout --install
```

### Verify it is active

```bash
git config --get filter.nbstripout.clean   # prints the nbstripout command
cat .git/info/attributes                   # contains: *.ipynb filter=nbstripout
git add notebooks/<name>.ipynb
git diff --cached notebooks/<name>.ipynb   # shows "outputs": [] and "execution_count": null
```

The filter command points at the Python interpreter that was active during `--install`. If you move or recreate `.venv`, run `nbstripout --install` again.

### Consequences

- Results are not stored in git, so notebooks must be reproducible by re-running them top to bottom. GitHub shows them without outputs. If a rendered result is needed, export it (HTML/PDF) to `docs/presentations/`.
- The filter applies to every `*.ipynb`, including those in [`examples/`](examples/); the examples' code and text are unchanged, only their outputs are dropped from commits.

## Index

| Notebook | Purpose |
|---|---|
| [`01_synthetic_data.ipynb`](01_synthetic_data.ipynb) | Simulates leads with the data dictionary's schema and writes `data/synthetic_leads.csv`; stand-in until real data is available |
| [`02_eda.ipynb`](02_eda.ipynb) | Explores a lead dataset (applicants, employment, income, loan, timing, conversion); set `COMPARE_PATH` to compare a second dataset, such as the real export, with verdicts per column |
| [`03_choosing_metrics.ipynb`](03_choosing_metrics.ipynb) | Shows on an example model why accuracy misleads and why the project uses log loss plus precision and recall for the top 10% of leads |
| [`04_preprocessing.ipynb`](04_preprocessing.ipynb) | Shows how gaps are filled, numbers scaled and categories turned into columns, the same way for all models |
| [`05_simple_baselines.ipynb`](05_simple_baselines.ipynb) | Trains logistic regression, random forest and gradient boosting with a few settings each and compares them: the scores the networks have to beat |
| [`06_mlp.ipynb`](06_mlp.ipynb) | Trains a first neural network (MLP) with early stopping and three random seeds, explains its learning curves, compares it with the baselines and checks other sizes of layers and embeddings; runs a few minutes |
| [`07_mlp_piecewise_linear.ipynb`](07_mlp_piecewise_linear.ipynb) | Trains the same network with its numbers split into bins (piecewise linear encoding), tries four bin counts and checks whether this helps; runs a few minutes |
| [`08_ft_transformer.ipynb`](08_ft_transformer.ipynb) | Trains an FT-Transformer, a network that compares the fields of a lead with each other, and compares its scores and training time with the plain network; runs about 25 minutes |
| [`09_ft_transformer_piecewise_linear.ipynb`](09_ft_transformer_piecewise_linear.ipynb) | Trains the FT-Transformer with its numbers split into bins and compares all four networks: MLP and FT-Transformer, each with and without bins; runs about RUNTIME minutes |

[`model_comparison.py`](model_comparison.py) holds the time split, the preprocessing, the metrics and the comparison of two models that all model notebooks import. [`networks.py`](networks.py) holds the neural networks, the preparation of their inputs and the training loop.
