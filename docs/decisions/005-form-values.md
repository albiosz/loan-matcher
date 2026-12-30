# 005 Values of the real application form

## Context

The generator used invented English values for `occupation_group` (such as `blue_collar`), `education`, `living_arrangements` and `relationship_between_applicants`. The real application form accepts fixed German lists, which are publicly visible.

## Decision

- The four fields take exactly these values, spelled as in the form. They are listed in the [data dictionary](../data/data-dictionary.md#occupations).
- The values stay in German. Translating or grouping them would mean mapping every real export first.

## Consequence

- The generator stops if one of its lists differs from the data dictionary.
- Only the lists are known. How common each value is and its effect on income, expenses and conversion are assumptions in [notebook 01](../../notebooks/01_synthetic_data.ipynb), to be corrected with real data.
- The form has one value for home ownership, so the data does not show whether a home is paid off.
- Some values are rare (58 of 50,000 synthetic leads are `Schüler/in`). Grouping similar ones can be decided during preprocessing.
