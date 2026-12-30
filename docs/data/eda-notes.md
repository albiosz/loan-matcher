# EDA notes

Findings from exploratory data analysis. Link to the notebook that produced each finding.

## Synthetic leads (`data/synthetic_leads.csv`)

Source: [`notebooks/02_eda.ipynb`](../../notebooks/02_eda.ipynb). All of this describes the generator's assumptions, not real leads.

- 50,000 leads over 2025; 2.9% convert, so accuracy is not a useful metric (always predicting `false` is right 97% of the time).
- Applicants are 18 to 75 years old (mean 42); 11.7% are not currently employed, 2.9% in probation, 4.1% have a mini job. 9% have no disposable income and 57% have open credit.
- Occupation uses the 24 values of the real application form. Most common: `Angestellte/r` (28%) and `Arbeiter/in` (25%). The shares are assumptions.
- Median loan: 7,300 EUR over 36 months. New car (median 14,800 EUR) and debt conversion (10,600 EUR) are the largest, electronics (2,600 EUR) the smallest.
- Conversion by purpose: highest `dispo` (4.0%) and `debt_conversion` (3.7%), lowest `motorbike` (1.8%) and `journey` (2.0%).
- Conversion is near zero without disposable income (0.3%) and when the monthly payment exceeds the disposable income (0.7%); it is 1.3% for probation and 1.6% for mini jobs, and lower for ages 18-24 (1.7%) than for all other age groups (2.8 to 3.2%).
- Leads arrive mostly 08:00-20:00 (81%), evenly across weekdays and months.
