# Design

## Context

See proposal.md. The split, preprocessing and metrics exist. The validation part has 302 converting leads, so the ranges of single scores are wide.

## Goals / Non-Goals

**Goals:** a fair reference for the networks that is quick to read.

**Non-Goals:** the best possible baselines.

## Decisions

- **One setting per model**, the one that controls how closely the model can follow the training leads: `C`, `min_samples_leaf`, `max_leaf_nodes`. This keeps the notebook short and shows overfitting. Alternative: a grid over several settings, which adds little here and moves the focus away from deep learning.
- **The setting is chosen on the validation part**, as for all later models. The scores are therefore slightly too good; the notebook says so.
- **Paired redraws for differences.** Both models are scored on the same redrawn leads. Alternative: checking whether two ranges overlap, which misses real differences.

## Risks / Trade-offs

- [Random forest and gradient boosting depend on the random seed] → fixed seed; in a trial with five seeds, both stayed above logistic regression, and gradient boosting ranged from 4.6% to 5.0%.
