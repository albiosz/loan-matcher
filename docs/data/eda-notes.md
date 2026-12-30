# EDA notes

Findings from exploratory data analysis. Link to the notebook that produced each finding.

## Synthetic leads (`data/synthetic_leads.csv`)

Source: [`notebooks/02_eda.ipynb`](../../notebooks/02_eda.ipynb). Single columns follow [public statistics](public-statistics.md) where they exist. The relationships and the conversion are the generator's assumptions, not findings about real leads.

- 50,000 leads over 2025; 3.0% convert, so accuracy is not a useful metric (always predicting `false` is right 97% of the time).
- Applicants are 18 to 75 years old (mean 42); 16.2% are not currently employed, 2.8% in probation, 5.1% have a mini job. Median main income is 2,350 EUR per month. 13% have no disposable income and 40% have open credit.
- Occupation, education, living arrangements and relationship use the values of the real application form; the larger shares are based on public statistics. Most common: `worker` (32%) and `employee` (28%), `apprenticeship` (42%), `rent` (28%) and `in_proprietary` (27%), `spouse` (62% of joint applications).
- Median loan: 14,900 EUR over 48 months (mean 19,000 EUR). New car (median 31,900 EUR), debt conversion (23,300 EUR) and modernization (23,100 EUR) are the largest, electronics (4,600 EUR) the smallest.
- Conversion by purpose: highest `dispo` (4.4%) and `debt_conversion` (3.8%), lowest `journey` and `other` (2.2% each).
- Conversion is near zero without disposable income (0.2%) and when the monthly payment exceeds the disposable income (0.9%); it is 1.4% for probation and 1.1% for mini jobs, and lower for ages 18-24 (1.8%) than for all other age groups (2.4 to 3.5%).
- Leads arrive mostly 08:00-20:00 (81%), evenly across weekdays and months.
