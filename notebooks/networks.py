"""Shared by the notebooks that train neural networks: the inputs, the networks and the training loop.

Notebook 06 explains every part, notebook 07 the encoding of the numbers in bins, notebook 08 the FT-Transformer,
notebook 09 both together.
"""
import time

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import rtdl_revisiting_models
import torch
from rtdl_num_embeddings import PiecewiseLinearEmbeddings, PiecewiseLinearEncoding
from sklearn.preprocessing import OrdinalEncoder
from torch import nn

from model_comparison import CATEGORIES, NUMBERS, improvement, log_loss_per_lead, make_preprocessor

PATIENCE = 10   # epochs without improvement before training stops


class NetworkData:
    """The training and validation leads in the form the networks need. Everything is learned from `train` only."""

    def __init__(self, train, validation):
        self.preprocessor = make_preprocessor().fit(train)
        one_hot = set(self.preprocessor.named_transformers_["category"].get_feature_names_out(CATEGORIES))
        # Everything except the categories: first the 13 NUMBERS, then the "was missing" and yes/no columns.
        self.number_columns = [c for c in self.preprocessor.get_feature_names_out() if c not in one_hot]

        # `train[CATEGORIES]` takes the five category columns, from the training leads only.
        # `.fillna("not_given")` replaces gaps with the text "not_given", so a missing value counts as its own category.
        # The encoder collects all values of each column, sorts them alphabetically and numbers them from 0.
        self.positions = OrdinalEncoder(handle_unknown="use_encoded_value", unknown_value=-1).fit(train[CATEGORIES].fillna("not_given"))
        # + 1: row 0 is a placeholder (always zeros) for values that did not occur in training, e.g. a new loan purpose.
        # The network always needs 4 numbers per category, and zeros mean "no information". Empty fields are not
        # unknown: they are "not_given", which has its own learned row.
        self.category_sizes = [len(values) + 1 for values in self.positions.categories_]

        self.inputs_train, self.inputs_validation = self.to_tensors(train), self.to_tensors(validation)
        self.y_train = train["deducted"].to_numpy().astype(int)
        self.y_validation = validation["deducted"].to_numpy().astype(int)
        self.average_rate = self.y_train.mean()

    def to_tensors(self, part):
        """Turn leads into the two inputs of the network, always in this order:

        1. numbers: 20 columns per lead (scaled numbers, "was missing" and yes/no fields)
        2. category rows: 5 columns per lead (which row of each embedding table to look up)
        """
        # Numbers: the shared preparation also makes one-hot columns. They are dropped, the embeddings replace them.
        prepared = self.preprocessor.transform(part)
        numbers = prepared[self.number_columns].to_numpy(dtype=np.float32)   # also turns yes/no into 1 and 0

        # Categories: text -> position (0, 1, 2, ..., unknown = -1) -> row in the embedding table (1, 2, 3, ..., unknown = 0).
        category_rows = self.positions.transform(part[CATEGORIES].fillna("not_given")) + 1

        # Tensors are PyTorch's tables. Row numbers must be whole numbers (long).
        return torch.tensor(numbers), torch.tensor(category_rows, dtype=torch.long)


class MLP(nn.Module):
    """The plain network from notebook 06.

    `n_numbers`: how many number columns each lead has. Here 20: 13 scaled numbers, 3 "was missing" and 4 yes/no columns.
    `category_sizes`: one entry per category column, the number of rows in its embedding table. That is the number of
    different values in training ("not_given" counts as one), plus 1 for values training never saw.
    Here [11, 5, 7, 26, 8], in the order of `CATEGORIES`: `loan_purpose` has 10 values + 1 = 11.
    `bins`: a list with the bin edges of each of the 13 numbers. Without it, the scaled numbers are used as they are.
    """

    def __init__(self, n_numbers, category_sizes, embedding_size=4, n_layers=2, width=64, dropout=0.2, bins=None):
        super().__init__()
        self.embeddings = nn.ModuleList(nn.Embedding(n, embedding_size, padding_idx=0) for n in category_sizes)
        self.encoding = None
        if bins is not None:
            self.encoding = PiecewiseLinearEncoding(bins)   # fixed calculation, nothing to learn
            n_numbers += sum(len(edges) - 1 for edges in bins) - len(bins)   # one input per bin instead of one per number
        layers, size = [], n_numbers + embedding_size * len(category_sizes)
        for _ in range(n_layers):
            layers += [nn.Linear(size, width), nn.ReLU(), nn.Dropout(dropout)]
            size = width
        self.layers = nn.Sequential(*layers, nn.Linear(size, 1))

    def forward(self, numbers, categories):
        if self.encoding is not None:
            n = len(NUMBERS)   # only these columns are encoded; "was missing" and yes/no have just two values
            numbers = torch.cat([self.encoding(numbers[:, :n]), numbers[:, n:]], dim=1)
        embedded = [embedding(categories[:, i]) for i, embedding in enumerate(self.embeddings)]
        return self.layers(torch.cat([numbers, *embedded], dim=1)).squeeze(1)


class NumberTokensWithBins(nn.Module):
    """Turns the 20 number columns of a lead into 20 tokens. The 13 scaled numbers are split into bins first.

    - `bins`: a list with the bin edges of each of the 13 numbers, as in `MLP`.
    - `n_numbers`: all number columns, here 20. The other 7 ("was missing" and yes/no) keep the plain token of the library.
    - `token_size`: how many numbers describe one field, here 64.
    - `version`: how the library turns bins into a token. "A": a learned start list plus one learned list per bin.
      "B": the plain token (one straight line) plus a correction per bin, which starts at zero.
    """

    def __init__(self, bins, n_numbers, token_size, version="A"):
        super().__init__()
        self.n_encoded = len(bins)   # 13
        # activation=False: no extra ReLU on the token, so the encoding is the only difference to the plain token.
        self.with_bins = PiecewiseLinearEmbeddings(bins, token_size, activation=False, version=version)
        self.plain = rtdl_revisiting_models.LinearEmbeddings(n_numbers - self.n_encoded, token_size)

    def forward(self, numbers):
        encoded, other = numbers[:, :self.n_encoded], numbers[:, self.n_encoded:]
        return torch.cat([self.with_bins(encoded), self.plain(other)], dim=1)   # (leads, 20, token_size)


class FTTransformer(nn.Module):
    """The FT-Transformer, built by the library of the method's authors. This class only sets its size and its inputs.

    Every column becomes a token: a list of `token_size` learned numbers.
    - `n_blocks` is the number of attention rounds.
    - `n_numbers` and `category_sizes` mean the same as in `MLP`: 20 number columns and 5 categories give 25 tokens per lead.
    - `bins`: the bin edges of the 13 numbers, as in `MLP`. Without it, a number moves its token along a straight line.
    - `bin_version`: "A" or "B", see `NumberTokensWithBins`. Only used together with `bins`.
    - The library adds one extra token that belongs to no field. It ends up as a summary of the whole lead, and the
      prediction is made from this token alone.
    """

    def __init__(self, n_numbers, category_sizes, n_blocks=2, token_size=64, n_heads=8, attention_dropout=0.2, dropout=0.1,
                 bins=None, bin_version="A"):
        super().__init__()
        self.transformer = rtdl_revisiting_models.FTTransformer(
            n_cont_features=n_numbers, cat_cardinalities=category_sizes, d_out=1, n_blocks=n_blocks, d_block=token_size,
            attention_n_heads=n_heads, attention_dropout=attention_dropout,
            ffn_d_hidden_multiplier=4 / 3, ffn_dropout=dropout, residual_dropout=0.0)   # 4 / 3 and 0.0: the library's defaults
        # Row 0 stands for a category value that training never saw. As in the MLP, it is all zeros: "no information".
        # The library then adds a learned list per field, the same for every value, so the token only says which field it is.
        # No training lead uses this row, so it is never changed.
        with torch.no_grad():
            for embedding in self.transformer.cat_embeddings.embeddings:
                embedding.weight[0] = 0
        if bins is not None:   # only the step from numbers to tokens is exchanged, everything after it stays the same
            self.transformer.cont_embeddings = NumberTokensWithBins(bins, n_numbers, token_size, bin_version)

    def forward(self, numbers, categories):
        return self.transformer(numbers, categories).squeeze(1)


def count_weights(data, network=MLP, **shape):
    return sum(w.numel() for w in network(len(data.number_columns), data.category_sizes, **shape).parameters())


def predict(model, inputs, batch_size=1000):
    model.eval()   # switches dropout off
    with torch.no_grad():   # disables the gradient calculation, which is not needed for scoring and saves memory
        # In groups of 1,000 leads, because attention needs a lot of memory for many leads at once.
        logits = [model(*batch) for batch in zip(*(x.split(batch_size) for x in inputs))]
        return torch.sigmoid(torch.cat(logits)).numpy()


def train_network(data, seed, network=MLP, batch_size=256, learning_rate=0.001, patience=PATIENCE, max_epochs=200, **shape):
    """Return the validation probabilities of the best epoch, and the scores after every epoch.

    `network` is the class to train, `MLP` or `FTTransformer`; `shape` holds its settings, such as the number of layers.
    """
    torch.manual_seed(seed)   # decides the starting weights, the order of the leads and the dropout
    model = network(len(data.number_columns), data.category_sizes, **shape)
    optimizer = torch.optim.Adam(model.parameters(), lr=learning_rate)
    target = torch.tensor(data.y_train, dtype=torch.float32)
    history, best, start = [], None, time.perf_counter()
    for epoch in range(1, max_epochs + 1):
        model.train()   # switches dropout on
        for batch in torch.randperm(len(target)).split(batch_size):
            optimizer.zero_grad()
            logits = model(*(x[batch] for x in data.inputs_train))   # one raw value per lead, not yet a probability
            losses = log_loss_per_lead(target[batch], logits)        # one loss per lead
            loss = losses.mean()   # the average log loss of the batch
            loss.backward()    # in which direction should each weight change?
            optimizer.step()   # change it a little
        p = predict(model, data.inputs_validation)
        history.append({"epoch": epoch,
                        "training": improvement(data.y_train, predict(model, data.inputs_train), data.average_rate),
                        "validation": improvement(data.y_validation, p, data.average_rate),
                        "seconds": time.perf_counter() - start})   # since the start of the training, including the scoring
        if best is None or history[-1]["validation"] > best["validation"]:
            best = {**history[-1], "p": p}
        elif epoch - best["epoch"] >= patience:
            break
    return best, pd.DataFrame(history)


def plot_learning_curves(runs):
    """Training and validation loss after each epoch; `runs` holds the result of `train_network` for each seed."""
    blue, gray = "#257de0", "#b5b5b5"
    fig, axes = plt.subplots(1, len(runs), figsize=(11, 3.4), sharey=True)
    for ax, (seed, (best, history)) in zip(axes, runs.items()):
        ax.axhline(1, color=gray, lw=1.5, ls="--")
        ax.plot(history["epoch"], 1 - history["training"], color=gray, lw=2, label="training (seen)")
        ax.plot(history["epoch"], 1 - history["validation"], color=blue, lw=2, label="validation (new)")
        ax.plot(best["epoch"], 1 - best["validation"], "o", color=blue, ms=8, mec="white", label="best epoch, kept")
        ax.set(title=f"Seed {seed}", xlabel="epoch")
        ax.yaxis.set_major_formatter("{x:.0%}")
    axes[0].set_ylabel("log loss (average rate = 100%)")
    axes[1].legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=3)
    fig.tight_layout()
    plt.show()
