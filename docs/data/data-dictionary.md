# Data dictionary

Record: `LeadConversionRecord` (one row per loan application).
Fields: 25. Type and meaning columns are to be filled in once the dataset is available.

| Field | Group | Type | Meaning |
|---|---|---|---|
| `application_id` | Identifiers | |  |
| `prediction_at` | Identifiers | |  |
| `deducted` | Target | boolean | **Target variable** (to predict). `true` = the commission was received, no matter how long it took. See [decision 001](../decisions/001-target-definition.md). |
| `loan_amount` | Loan | |  |
| `loan_duration` | Loan | |  |
| `loan_purpose` | Loan | categorical | What the loan is for. One of the values listed under [Loan purposes](#loan-purposes). |
| `two_applicants` | Applicants | |  |
| `relationship_between_applicants` | Applicants | |  |
| `age` | Applicants | |  |
| `main_income` | Income and expenses | |  |
| `other_income` | Income and expenses | |  |
| `total_expenses` | Income and expenses | |  |
| `disposable_income` | Income and expenses | |  |
| `open_credit_count` | Existing credit | |  |
| `open_credit_monthly_installments` | Existing credit | |  |
| `open_credit_residual_debt` | Existing credit | |  |
| `number_of_children` | Household and background | |  |
| `living_arrangements` | Household and background | |  |
| `occupation_group` | Household and background | categorical | What the applicant does for a living. One of the values listed under [Occupations](#occupations). |
| `education` | Household and background | |  |
| `employment_duration` | Employment and residence | |  |
| `temporary_job` | Employment and residence | |  |
| `mini_job` | Employment and residence | |  |
| `in_probation` | Employment and residence | |  |
| `residence_duration` | Employment and residence | |  |

## Loan purposes

Values of `loan_purpose` (stored in the data as the snake_case code):

- `new_car`: new car
- `used_car`: used car
- `motorbike`: motorbike
- `furniture`: furniture
- `electronics`: electronics
- `modernization`: modernization (home renovation)
- `journey`: journey
- `debt_conversion`: debt conversion (replacing existing debt with a new loan)
- `dispo`: overdraft facility (replacing the account overdraft)
- `other`: other purpose

## Occupations

Values of `occupation_group`: the fixed list the real application form accepts (publicly visible). They are stored in the data exactly as written here, in German; the translations only explain them.

- `Angestellte/r`: salaried employee
- `Angestellte/r (im öffent. Dienst)`: salaried employee in the public sector
- `Angestellte/r (in Karenz)`: salaried employee on (parental) leave
- `Angestellte/r (in Kurzarbeit)`: salaried employee on short-time work
- `Angestellte/r (Krankengeldempfänger)`: salaried employee receiving sick pay
- `Angestellte/r (über Zeitarbeitsfirma)`: salaried employee through a temporary work agency
- `Angestellte/r Geschäftsführer/in (auch eig. GmbH)`: employed managing director (including of their own company)
- `Arbeiter/in`: manual worker
- `Arbeiter/in (in Karenz)`: manual worker on (parental) leave
- `Lehrling`: apprentice
- `Saisonbeschäftigte/r`: seasonal worker
- `Beamter/in (pragmatisiert)`: civil servant with tenure
- `Beamter/in (nicht pragmatisiert)`: civil servant without tenure
- `Berufssoldat/in`: career soldier
- `Soldat/in auf Zeit`: fixed-term soldier
- `Selbst. Gewerbetreibende/r`: self-employed with a trade business
- `Selbst. Freiberufler/in`: self-employed freelancer or professional
- `Gesellschafter/in`: shareholder or partner in a company
- `Pensionist/in`: pensioner
- `Student/in`: university student
- `Schüler/in`: school pupil
- `Präsenzdienst/ Zivildienst/ FSJ / FÖJ`: military or civilian service, voluntary social or ecological year
- `Arbeitslose/ Sozialhilfe/ ohne Beschäftigung`: unemployed, on social assistance or without employment
- `Hausfrau/-mann`: homemaker
