# 004 Data sources

Date: 2026-12-30

## Context

The company's real data is not accessible yet. Synthetic leads exist, and public loan datasets are available on Kaggle.

## Decision

- Synthetic data is used only to test the pipeline.
- Kaggle data is not a substitute for the real data.

## Consequence

- Scores on synthetic data are never presented as expected performance, and no model is declared the winner on them.
- Conclusions about real leads wait for the company's data.
