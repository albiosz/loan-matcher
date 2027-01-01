# 008 Training the networks

## Context

The first neural network needs a library, a form for the categories, and rules for when to stop and how to score it. The later networks should follow the same rules, so that differences come from the design. The approach was proposed by Claude in the [plan for step 3](https://github.com/albiosz/loan-matcher/issues/18); the author can change it in review.

## Decision

- **PyTorch** as the library. The training loop is written out, so every step can be explained.
- **Embeddings for the categories:** each value gets 4 numbers that are learned during training. The main reason is that similar values can get similar numbers, while one-hot encoding treats all values as equally different. A value that training never saw gets 0. Numbers and yes/no fields come from the shared preparation ([007](007-preprocessing.md)).
- **Early stopping:** training ends when the log loss on the validation part has not improved for 10 epochs. The best epoch is kept.
- **Three random seeds per network,** reported as mean and spread. Starting weights, order of the leads and dropout are random, and this alone changes the score.
- **Common starting values, no tuning yet:** two layers of 64 units, 20% dropout, learning rate 0.001, batches of 256 leads. Tuning is step 7 of the [roadmap](https://github.com/albiosz/loan-matcher/issues/25).
- **Why two layers:** one layer can learn thresholds, a second can combine them, and each further layer adds room to memorize. A comparison of 0 to 4 layers and of 32 to 128 units in [notebook 06](../../notebooks/06_mlp.ipynb) found no clear difference between the numbers of layers; 128 units scored lowest. Two layers are a reasonable choice, not a proven best one.
- **Why 4 numbers per category value:** the categories have only 4 to 25 values, and more numbers add weights. Sizes from 1 to 16 showed no clear difference.

Alternatives:

- **`MLPClassifier` from scikit-learn:** shorter, but without embeddings or dropout, and it cannot be extended to the FT-Transformer.
- **One column per category value, as for the baselines:** works too, but cannot express that two values are similar. The FT-Transformer needs embeddings anyway.
- **Stopping on a held-back part of the training leads:** keeps the validation part out of training completely, but costs converting leads, of which there are only 867.

## Consequence

- The best epoch is chosen on the leads that are also scored, so the scores are slightly too good. The final test on untouched leads corrects this.
- PyTorch is a new package to install, listed in the [notebooks README](../../notebooks/README.md).
- Scores can differ slightly on another computer, even with the same seed. The same happens when a calculation is only rounded differently: tiny differences grow during training.
