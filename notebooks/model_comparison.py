"""Shared by all model notebooks: the same time split, preprocessing and metrics for every model.

Notebook 03 explains the metrics, notebook 04 the preprocessing, notebook 05 how two models are compared.
"""
import numpy as np
import pandas as pd
import torch
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.impute import MissingIndicator, SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from torch.nn.functional import binary_cross_entropy_with_logits

TOP_SHARE = 0.10   # share of leads counted as "yes": those with the highest probability (assumption)

# The features. Not used: application_id and prediction_at (identifiers) and deducted (the target).
NUMBERS = [
    "loan_amount", "loan_duration", "age", "main_income", "other_income", "total_expenses", "disposable_income",
    "open_credit_count", "open_credit_monthly_installments", "open_credit_residual_debt", "number_of_children",
    "employment_duration", "residence_duration",
]
CATEGORIES = ["loan_purpose", "relationship_between_applicants", "living_arrangements", "occupation_group", "education"]
FLAGS = ["two_applicants", "temporary_job", "mini_job", "in_probation"]   # already yes/no, used as they are


def split_by_time(leads, train=0.60, validation=0.20):
    """Return the oldest leads for training, later ones for validation and the newest for the test.

    The test part is only for the final test (step 8 of the roadmap).
    """
    leads = leads.sort_values(["prediction_at", "application_id"]).reset_index(drop=True)
    a, b = round(len(leads) * train), round(len(leads) * (train + validation))
    return leads.iloc[:a], leads.iloc[a:b], leads.iloc[b:]


def make_preprocessor():
    """Turn leads into a table of numbers that every model can read.

    Call `fit` with the training part only; `transform` then applies what was learned to any part.
    """
    fill_and_scale = make_pipeline(SimpleImputer(strategy="median"), StandardScaler())
    one_column_per_value = OneHotEncoder(handle_unknown="ignore", sparse_output=False, dtype=float)
    fill_and_encode = make_pipeline(SimpleImputer(strategy="constant", fill_value="not_given"), one_column_per_value)
    return ColumnTransformer([
        ("number", fill_and_scale, NUMBERS),
        ("missing", MissingIndicator(error_on_new=False), NUMBERS),   # one yes/no column per number with gaps in training
        ("category", fill_and_encode, CATEGORIES),
        ("flag", "passthrough", FLAGS),
    ], verbose_feature_names_out=False).set_output(transform="pandas")


def best_baselines():
    """The two baselines the networks are compared with, with their best settings from notebook 05."""
    return {
        "logistic regression": make_pipeline(make_preprocessor(), LogisticRegression(max_iter=1000, C=0.1)),
        "gradient boosting": make_pipeline(make_preprocessor(), HistGradientBoostingClassifier(random_state=42, max_leaf_nodes=4)),
    }


def top_precision_recall(y, p, share=TOP_SHARE):
    """Precision and recall when the `share` of leads with the highest probability counts as "yes".

    If leads at the edge have the same probability, they count with their average, so the order of the rows
    does not matter.
    """
    y, p = np.asarray(y, float), np.asarray(p, float)
    n = max(1, round(len(y) * share))
    cutoff = np.sort(p)[-n]
    above, edge = p > cutoff, p == cutoff
    found = y[above].sum() + (n - above.sum()) * y[edge].mean()
    return found / n, found / y.sum()


def log_loss_per_lead(target, logits):
    """The log loss of each single lead. The only place where the project calculates it; the formula is PyTorch's.

    `logits` are the raw values a network gives before they are turned into probabilities. Both inputs are tensors.
    The networks are trained with the mean of this loss.
    """
    return binary_cross_entropy_with_logits(logits, target, reduction="none")


def loss_per_lead(y, p):
    """The log loss of each single lead, for models that give probabilities: the penalty explained in notebook 03."""
    target = torch.tensor(np.asarray(y, float))
    probabilities = torch.tensor(np.asarray(p, float))
    # Turn the probabilities back into raw values. A probability of exactly 0 or 1 would make the loss infinite,
    # so `eps` keeps them between 0.000001 and 0.999999.
    logits = torch.logit(probabilities, eps=1e-6)
    return log_loss_per_lead(target, logits).numpy()


def improvement(y, p, average_rate):
    """How much lower the log loss is than when every lead gets the average rate (1 = perfect, 0 = no better)."""
    reference = np.full(len(y), average_rate)
    return 1 - loss_per_lead(y, p).mean() / loss_per_lead(y, reference).mean()


def evaluate(y, p, average_rate, n_boot=200, seed=0):
    """All metrics for one model; `average_rate` is the success rate in the training part.

    The columns `low` and `high` give a 95% range: the metrics are repeated on random redraws of the leads.
    """
    y, p = np.asarray(y, int), np.asarray(p, float)

    def metrics(y, p):
        precision, recall = top_precision_recall(y, p)
        return {
            "log loss improvement": improvement(y, p, average_rate),
            f"precision, top {TOP_SHARE:.0%}": precision,
            f"recall, top {TOP_SHARE:.0%}": recall,
            "average precision": average_precision_score(y, p),
            "ROC AUC": roc_auc_score(y, p),
        }

    # Sorted first, so that the ranges do not depend on the order of the rows either.
    order = np.lexsort((y, p))
    ys, ps = y[order], p[order]
    rng = np.random.default_rng(seed)
    draws = [rng.integers(0, len(y), len(y)) for _ in range(n_boot)]
    ranges = pd.DataFrame([metrics(ys[i], ps[i]) for i in draws]).quantile([0.025, 0.975])
    return pd.DataFrame({"value": metrics(y, p), "low": ranges.iloc[0], "high": ranges.iloc[1]})


def score_table(results, networks):
    """The results of `evaluate` as one table: each model with its 95% ranges, then each network over its seeds.

    `networks` maps the name of a network to the names of its runs in `results`, one per seed.
    """
    def text(metric, value):
        return f"{value:.3f}" if metric in ("average precision", "ROC AUC") else f"{value:.1%}"

    rows = {name: {m: f"{text(m, r['value'])} ({text(m, r['low'])} to {text(m, r['high'])})" for m, r in result.iterrows()}
            for name, result in results.items()}
    for network, names in networks.items():
        over_seeds = pd.DataFrame({name: results[name]["value"] for name in names})
        rows[f"{network}, mean of the seeds"] = {m: text(m, v) for m, v in over_seeds.mean(axis=1).items()}
        rows[f"{network}, lowest to highest seed"] = {m: f"{text(m, v.min())} to {text(m, v.max())}" for m, v in over_seeds.iterrows()}
    return pd.DataFrame(rows).T


def compare(y, p, p_other, average_rate, n_boot=1000, seed=0):
    """How much higher the log loss improvement of `p` is than that of `p_other`, with a 95% range.

    Both models are scored on the same random redraws of the leads. Luck that hits both cancels out, so this is more
    precise than checking whether the two ranges from `evaluate` overlap. A range that includes 0 means: no clear difference.
    """
    y = np.asarray(y, int)
    gain = loss_per_lead(y, p_other) - loss_per_lead(y, p)   # above 0 where `p` was better
    reference = loss_per_lead(y, np.full(len(y), average_rate))
    rng = np.random.default_rng(seed)
    draws = [rng.integers(0, len(y), len(y)) for _ in range(n_boot)]
    low, high = np.quantile([gain[i].mean() / reference[i].mean() for i in draws], [0.025, 0.975])
    return pd.Series({"difference": gain.mean() / reference.mean(), "low": low, "high": high})


def calibration_table(y, p, groups=10):
    """Leads in equal-sized groups by probability: average prediction and share that really converted."""
    d = pd.DataFrame({"predicted": np.asarray(p, float), "converted": np.asarray(y, float)})
    # Position from 0 to 1 in the order of the predictions; leads with the same prediction stay together.
    position = (d["predicted"].rank(method="average") - 0.5) / len(d)
    d["group"] = (position * groups).astype(int)
    return d.groupby("group")[["predicted", "converted"]].mean().reset_index(drop=True)
