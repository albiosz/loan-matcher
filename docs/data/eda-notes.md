# EDA notes

Findings from exploratory data analysis. Link to the notebook that produced each finding.

## Synthetic leads (`data/synthetic_leads.csv`)

Source: [`notebooks/02_eda.ipynb`](../../notebooks/02_eda.ipynb). All of this describes the generator's assumptions, not real leads.

- 50,000 leads over 2025; 3.0% convert, so accuracy is not a useful metric (always predicting `false` is right 97% of the time).
- Applicants are 18 to 75 years old (mean 42); 11.3% are not currently employed, 2.8% in probation, 4.2% have a mini job. 9% have no disposable income and 56% have open credit.
- Occupation, education, living arrangements and relationship use the values of the real application form; their shares are assumptions. Most common: `Angestellte/r` (28%) and `Arbeiter/in` (25%), `abgeschlossene Lehre` (35%), `zur Miete` (43%), `Ehepartner` (62% of joint applications).
- Median loan: 7,300 EUR over 36 months. New car (median 14,800 EUR) and debt conversion (10,800 EUR) are the largest, electronics (2,600 EUR) the smallest.
- Conversion by purpose: highest `dispo` (4.5%) and `debt_conversion` (3.6%), lowest `other` (1.9%) and `journey` (2.1%).
- Conversion is near zero without disposable income (0.4%) and when the monthly payment exceeds the disposable income (0.9%); it is 1.0% for probation and 0.8% for mini jobs, and lower for ages 18-24 (1.4%) than for all other age groups (2.6 to 3.2%).
- Leads arrive mostly 08:00-20:00 (81%), evenly across weekdays and months.
