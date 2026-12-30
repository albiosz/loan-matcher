# 005 Values of the real application form

## Context

The generator used invented values for `occupation_group` (such as `blue_collar`), `education`, `living_arrangements` and `relationship_between_applicants`. The real application form accepts fixed lists. It shows German labels, and the company's code has an English name for nearly every one.

## Decision

- The four fields take exactly these values, under the names from the code, in snake_case like `loan_purpose`. They are listed in the [data dictionary](../data/data-dictionary.md#occupations).
- The data does not contain the German labels, because the whole project is in English. They are kept as comments in notebook 01 and in the data dictionary, because some names, such as `self_employed1`, do not explain themselves. Three names stay Austrian terms because the code has no translation: `matura`, `genossenschaftswohnung` and `gemeindewohnung`.

## Consequence

- **To check with the real data:** whether the export contains these names, and in which case. If it contains the German labels or uppercase names, they must be mapped when it is loaded.
- The generator stops if one of its lists differs from the data dictionary.
- Only the lists come from the form. How common the values are and typical incomes are based on [public statistics](../data/public-statistics.md) where they exist; the rest, including the effect on conversion, are assumptions in [notebook 01](../../notebooks/01_synthetic_data.ipynb), to be corrected with real data.
- The form has one value for home ownership, so the data does not show whether a home is paid off.
- Some values are rare (70 of 50,000 synthetic leads are `pupil`). Grouping similar ones can be decided during preprocessing.
