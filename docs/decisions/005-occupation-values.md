# 005 Occupation values

## Context

The generator used seven invented groups for `occupation_group`, such as `blue_collar`. The real application form accepts a fixed list of 24 German values, which is publicly visible.

## Decision

- `occupation_group` takes exactly these 24 values, spelled as in the form. They are listed in the [data dictionary](../data/data-dictionary.md#occupations).
- The values stay in German. Translating or grouping them would mean mapping every real export first.

## Consequence

- The generator stops if its list differs from the data dictionary.
- Only the list is known. How common each value is, its income and its effect on conversion are assumptions in [notebook 01](../../notebooks/01_synthetic_data.ipynb), to be corrected with real data.
- Some values are rare (53 of 50,000 synthetic leads are `Schüler/in`). Grouping similar ones can be decided during preprocessing.
