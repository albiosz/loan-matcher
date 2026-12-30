# 006 Synthetic data based on public statistics

## Context

The company's data is not used in this project. So far, all shares and amounts in the synthetic data were guesses, so nobody could tell how close they are to reality.

## Decision

- Single columns follow published figures for Austria where they exist, such as age, income, housing and loan amount.
- The figures are weighted towards people who borrow, because most of the population never appears in a loan portal.
- Everything else stays an assumption and is marked as one in the generator.

Alternatives: using anonymized company data or statistics computed from it (still company data, so not without permission), and public loan datasets such as Kaggle (other countries and fields, see [004](004-data-sources.md)).

## Consequence

- Sources, conversions and limits are listed in [public-statistics.md](../data/public-statistics.md).
- The generator stops if key figures drift away from the published ones.
- [Decision 004](004-data-sources.md) still holds: the relationships and the conversion are assumptions, so scores say nothing about real leads.
