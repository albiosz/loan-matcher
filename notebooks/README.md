# Notebooks

The notebooks are the main result of this project.

## Conventions

- Files are numbered in run/reading order: `01_eda.ipynb`, `02_baseline.ipynb`, ...
- Each notebook starts with a short goal and ends with a short conclusion.
- Course examples live in [`examples/`](examples/). Copy one to a numbered notebook before modifying it.
- Python packages used so far: `pandas`, `numpy`, `matplotlib`, `scipy`, `scikit-learn`, `torch` (PyTorch, for the neural networks and the log loss, so every notebook from 03 on needs it). There is no environment file yet; install them into `.venv` with `pip`.

## Stripping outputs (nbstripout)

Committed notebooks contain no cell outputs or execution counts. This keeps diffs readable and avoids merge conflicts. [`nbstripout`](https://github.com/kynan/nbstripout) does it as a git filter when you commit; your local files keep their outputs.

The filter is installed per clone (it lives in `.git/`, not in the repository), so set it up once after cloning:

```bash
source .venv/bin/activate
pip install nbstripout
nbstripout --install
git config merge.autoStash true    # lets you pull after running notebooks
git config rebase.autoStash true   # the same for git pull --rebase
```

### Verify it is active

```bash
git config --get filter.nbstripout.clean   # prints the nbstripout command
cat .git/info/attributes                   # contains: *.ipynb filter=nbstripout
git config --get merge.autoStash           # true
git config --get rebase.autoStash          # true
git add notebooks/<name>.ipynb
git diff --cached notebooks/<name>.ipynb   # shows "outputs": [] and "execution_count": null
```

The filter command points at the Python interpreter that was active during `--install`. If you move or recreate `.venv`, run `nbstripout --install` again.

### Pulling after running a notebook

Running a notebook changes its file size, so git lists it as modified although only outputs changed and `git diff` is empty. Without the two `autoStash` settings, `git pull` then refuses to update that notebook. With them, git sets local changes aside, pulls and puts them back:

- Real edits are kept. If a pulled commit changed the same lines, git reports a conflict in the notebook and also keeps your version in `git stash`. A notebook with conflict markers does not open, so choose one version: `git checkout HEAD -- <notebook>` for the pulled one or `git checkout stash@{0} -- <notebook>` for yours. Run `git stash drop` only when you no longer need your version.
- Outputs of all notebooks you ran are gone when the pull brings something new, because the filter strips them. To keep them, run `git add -u notebooks/` before `git pull`. Git then sees that nothing but outputs changed, and only notebooks that the pull updates lose theirs. Real edits are staged by this.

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

[`model_comparison.py`](model_comparison.py) holds the time split, the preprocessing, the metrics and the comparison of two models that all model notebooks import.
