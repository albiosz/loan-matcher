# Public statistics behind the synthetic data

The [generator](../../notebooks/01_synthetic_data.ipynb) is based on these published figures for Austria. None of them comes from the company. Why: [decision 006](../decisions/006-public-statistics.md). Figures were looked up on 2026-12-30.

## People who borrow, not everyone

A loan portal does not see the average Austrian. For each group, the generator therefore multiplies how many people it has by how often it borrows:

`weight = size of the group x share of its households with an unsecured loan`

| Group | Households with an unsecured loan |
|---|---|
| Age 0-24 / 25-39 / 40-59 / 60+ | 28.8% / 36.7% / 22.1% / 10.2% |
| Manual workers / employees / civil servants | 34.3% / 23.2% / 17.5% |
| Self-employed / pensioners / other | 26.8% / 11.2% / 31.7% |
| Tenants / owners / rent-free | 30.4% / 12.4% / 13.6% |
| Up to apprenticeship / matura / university | 21.9% / 19.6% / 17.9% |

Source: [OeNB, special issue on household debt, table 5.3][oenb-debt] (household survey HFCS 2014). "Unsecured" includes overdrafts and card debt. It is the only source found that splits Austrian borrowers by group. For the whole euro area, the [ECB][ecb] shows the same pattern in 2023: borrowing is most common under 45 (35%) and falls to 8% from 75.

## Figures used

| Field | Published figure | Use in the generator |
|---|---|---|
| `age` | [Population by age group, 2025][pop] | Times the borrowing share above. Applicants aged 25 to 39 become the largest group |
| `occupation_group` | [1.72 million workers, 2.44 million employees, 440,000 contract staff and 126,000 civil servants in the public sector (2024)][wage-tax]; [503,500 self-employed (2025)][labor]; [318,500 unemployed (2024)][register] | Times the borrowing share above |
| `main_income` | [Median net income per month, 2024][labor]: employees 2,796, workers 2,488, civil servants and contract staff 3,466 EUR | Median of these occupations |
| `main_income` by `education` | [Same source][labor]: compulsory school 1,919, apprenticeship 2,718, higher school 2,676, university 3,428 EUR; all employees 2,711 EUR | Factor relative to all employees |
| `main_income` of pensioners | [Median gross pension 30,343 EUR per year, 2025][income] | About 2,000 EUR net per month, own estimate |
| `main_income` of the unemployed | [Social assistance for a single person 1,209 EUR, 2025][rates] | About 1,200 EUR |
| `main_income` with `mini_job` | [Limit for marginal employment 551.10 EUR, 2025][rates] | Highest income from a mini job |
| `other_income` | [Median net income of employed women 2,282 EUR, 2024][labor]; [family allowance 138 to 200 EUR plus 70.90 EUR tax credit per child, 2025][family] | 2,300 EUR for a second applicant with income, 225 EUR per child |
| `education` | [People aged 25 to 64][education]: compulsory school 17.1%, apprenticeship 32.0%, middle or higher school 30.4%, university 20.4% | Times the borrowing share above. The slides show the values without labels, so they were matched to the levels by their order |
| `living_arrangements` | [Households, 2024][housing]: own house or flat 47.9%, private rent 19.4%, housing cooperative 16.7%, municipal 6.8% | Times the borrowing share above |
| `total_expenses` | [Median housing costs per month, 2024][housing]: private rent 887, own house 523, own flat 568 EUR | Rent 887 EUR; owners 750 EUR with and 350 EUR without a mortgage |
| `residence_duration` | [Mean length of tenancy, 2024][housing]: municipal 17.7, cooperative 13.4, private 7.5 years | Typical duration, limited by age |
| `temporary_job` | [222,700 fixed-term contracts without apprentices among 3,954,900 employees, 2025][labor] | About 6% |
| `open_credit_count` | [A quarter of adults are paying off an instalment loan, 2025][installments] | 40% of applicants have open credit, own estimate, see below |
| `open_credit_monthly_installments` | [Half of all borrowers pay more than 370 EUR per month, 18% more than 900 EUR, 2025][installments] | Median and spread |
| `open_credit_residual_debt` | [Median 7,200 EUR for unsecured loans, 2021][hfcs] | Median of about 6,600 EUR |
| `loan_amount` | [Mean of 19,000 EUR at a loan comparison portal, 2022][portal] | Mean of all leads |
| `loan_purpose` | [Same portal, 2023][portal]: debt conversion one in six, used car 12%, furniture 9%, housing 9%. [Household survey 2014, table 9][oenb-debt]: living costs and other purchases 25.7%, renovation 21.7% | 17%, 12% and 9%; `modernization` 12% (between the sources); `other` 26% |

## What stays an assumption

- **How columns relate to each other and what makes a lead convert.** Apart from the splits above, the sources describe single columns. The conversion rate of 3% is a business estimate.
- **Applicants with open credit (40%).** Higher than the 25% in the population, because people who borrow tend to borrow again and one in six wants to replace a loan.
- **Shares at 18.** Surveys count households, and few people of that age run their own.
- **Details of the form that no source has:** how employees split into leave, sick pay and so on, `sublet`, `with_parents`, `none` and `master_craftsman`, the other loan purposes, loan terms, time in the job, second applicants, children, missing values.
- **Vocational school without a matura** has no value in the form. It is counted as an apprenticeship.

## Limits

- The sources are from different years (2014 to 2025). Amounts are not adjusted for inflation.
- The loan figures come from press releases of one comparison portal, which is not this company. The survey on installments was also commissioned by that portal.
- Borrowing shares are per household but are applied to people. Age and occupation are weighted separately, which can count the same effect twice.

[oenb-debt]: https://www.oenb.at/dam/jcr:db788ba9-52a4-45f3-bdfc-940ded88af69/statistiken_sonderheft_verschuldung_6_18.pdf
[ecb]: https://www.ecb.europa.eu/pub/pdf/scpsps/ecb.sps53.en.pdf
[hfcs]: https://www.oenb.at/dam/jcr:8713bfbf-6e4e-4d96-83d6-aad15e52fb7c/HFCS_2021_First-Results.pdf
[pop]: https://www.wko.at/statistik/jahrbuch/bevoelkerung-alter.pdf
[wage-tax]: https://www.statistik.at/fileadmin/announcement/2025/12/20251217LST2024.pdf
[labor]: https://www.statistik.at/fileadmin/publications/Arbeitsmarkt-2025_bf.pdf
[register]: https://www.statistik.at/fileadmin/publications/Abgestimmte-Erwerbsstatistik_2024_bf.pdf
[income]: https://www.statistik.at/statistiken/bevoelkerung-und-soziales/einkommen-und-soziale-lage/jaehrliche-personeneinkommen
[rates]: https://schuldenberatung.at/wp-content/uploads/2025/01/2025-01-22_FinanzCoaching-Richtsaetze2025_EndV.pdf
[family]: https://www.bundeskanzleramt.gv.at/agenda/familie/familienbeihilfe/basisinformation-zur-familienbeihilfe/familienbeihilfenbetraege.html
[education]: https://www.statistik.at/fileadmin/pages/1865/2025-04-29_PK_Bildung_in_Zahlen.pdf
[housing]: https://www.statistik.at/fileadmin/publications/Wohnen_2024_Web-barrierefrei.pdf
[installments]: https://durchblicker.at/pressemitteilungen/konsumkredite-belasten-budget
[portal]: https://durchblicker.at/pressemitteilungen/nachfrage-nach-konsumkrediten-gestiegen
