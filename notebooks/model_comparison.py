"""Shared by all model notebooks: the same time split and the same metrics for every model.

Notebook 03 explains the metrics step by step.
"""
import numpy as np
import pandas as pd
from sklearn.metrics import average_precision_score, log_loss, roc_auc_score

TOP_SHARE = 0.10   # share of leads counted as "yes": those with the highest probability (assumption)


def split_by_time(leads, train=0.60, validation=0.20):
    """Return the oldest leads for training, later ones for validation and the newest for the test.

    The test part is only for the final test (step 8 of the roadmap).
    """
    leads = leads.sort_values(["prediction_at", "application_id"]).reset_index(drop=True)
    a, b = round(len(leads) * train), round(len(leads) * (train + validation))
    return leads.iloc[:a], leads.iloc[a:b], leads.iloc[b:]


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


def improvement(y, p, average_rate):
    """How much lower the log loss is than when every lead gets the average rate (1 = perfect, 0 = no better)."""
    y, p = np.asarray(y, int), np.asarray(p, float)
    p = np.clip(p, 1e-6, 1 - 1e-6)   # a probability of exactly 0 or 1 could make the loss infinite
    return 1 - log_loss(y, p) / log_loss(y, np.full(len(y), average_rate))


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


def calibration_table(y, p, groups=10):
    """Leads in equal-sized groups by probability: average prediction and share that really converted."""
    d = pd.DataFrame({"predicted": np.asarray(p, float), "converted": np.asarray(y, float)})
    # Position from 0 to 1 in the order of the predictions; leads with the same prediction stay together.
    position = (d["predicted"].rank(method="average") - 0.5) / len(d)
    d["group"] = (position * groups).astype(int)
    return d.groupby("group")[["predicted", "converted"]].mean().reset_index(drop=True)
