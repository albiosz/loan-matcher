# EDA notes

Findings from exploratory data analysis. Link to the notebook that produced each finding.

## Synthetic leads (`data/synthetic_leads.csv`)

Source: [`notebooks/02_eda.ipynb`](../../notebooks/02_eda.ipynb). All of this describes the generator's assumptions, not real leads.

- 50,000 leads over 2025; 3.0% convert, so accuracy is not a useful metric (always predicting `false` is right 97% of the time).
- Applicants are 18 to 75 years old (mean 42); 14.2% are not currently employed, 2.9% in probation, 5.2% have a mini job. 11% have no disposable income and 56% have open credit.
- Median loan: 7,300 EUR over 36 months. New car (median 15,100 EUR) and debt conversion (10,600 EUR) are the largest, electronics (2,600 EUR) the smallest.
- Conversion by purpose: highest `debt_conversion` (3.9%) and `dispo` (3.8%), lowest `other` (1.7%) and `journey` (1.9%).
- Conversion is near zero without disposable income (0.3%) and when the monthly payment exceeds the disposable income (1.0%); it is 2.0% for probation and 0.9% for mini jobs, and lower for ages 18-24 (1.7%) and 65+ (2.3%) than for ages 25-64 (2.8 to 3.6%).
- Leads arrive mostly 08:00-20:00 (81%), evenly across weekdays and months.
