# Links

One line each: link, then why it matters.

- [FT Transformer and Piecewise Linear Encodings](https://medium.com/tabular-deep-learning/mambular-tabular-deep-learning-series-2-ft-transformer-and-piecewise-linear-encodings-371cb54dd399): the article that inspired the deep learning part; on its housing data, XGBoost stays slightly ahead.
- [Revisiting Deep Learning Models for Tabular Data](https://arxiv.org/abs/2106.11959): introduces the FT-Transformer; finds no model that is always best.
- [On Embeddings for Numerical Features in Tabular Deep Learning](https://arxiv.org/abs/2203.05556): introduces piecewise linear encoding; with it, simple MLPs can keep up with transformers.
- [Mambular: A Sequential Model for Tabular Deep Learning](https://arxiv.org/abs/2408.06291): another network for tables; uses piecewise linear encoding for all its networks, including the FT-Transformer it compares itself with.
- [Deep learning for credit scoring: Do or don't?](https://ideas.repec.org/a/eee/ejores/v295y2021i1p292-305.html): on credit scoring data, XGBoost performs best and deep networks do not pay off.
- [The harm of class imbalance corrections](https://pmc.ncbi.nlm.nih.gov/articles/PMC9382395/): why we do not rebalance the 3%; it distorts the predicted chances without ranking better.
