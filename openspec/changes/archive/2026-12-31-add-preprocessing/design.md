# Design

## Context

See proposal.md. Five columns have random gaps (1 to 4%). `relationship_between_applicants` is empty for every single applicant, so an empty cell there has a meaning.

## Goals / Non-Goals

**Goals:** one preparation that works for logistic regression, random forest and the MLP, and is easy to explain.

**Non-Goals:** the best preparation for each model.

## Decisions

- **Numbers: fill gaps with the training median and add a "was missing" column.** The median is not pulled by a few very high incomes. The extra column lets a model use the fact that a value was not given. Alternative: dropping leads with gaps, which loses converting leads and fails when a new lead has a gap.
- **Numbers: scale to mean 0 and standard deviation 1.** The usual choice for logistic regression and networks. Alternative: a logarithm for money amounts, which fails for negative disposable income; it can be tried during tuning.
- **Categories: one column per value, plus one for "not given".** No false order between values. A value that training never saw gets 0 in all columns. Alternative: numbering the values, which would suggest that one purpose is "larger" than another.
- **scikit-learn `ColumnTransformer`.** It learns with `fit` on training and only applies with `transform`, which prevents leakage when used inside a model pipeline.

## Risks / Trade-offs

- [Rare occupations give columns that are almost always 0] → accepted; they matter little and keep the table simple.
