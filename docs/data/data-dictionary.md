# Data dictionary

Record: `LeadConversionRecord` (one row per loan application).
Fields: 25. Empty meanings are to be filled in once the dataset is available.

Types: integer (whole number), decimal (number that can have decimal places), boolean (true or false), datetime (date and time), categorical (one value from a fixed list). They describe the synthetic data and are to be checked against the real export.

| Field | Group | Type | Meaning |
|---|---|---|---|
| `application_id` | Identifiers | integer |  |
| `prediction_at` | Identifiers | datetime |  |
| `deducted` | Target | boolean | **Target variable** (to predict). `true` = the commission was received, no matter how long it took. See [decision 001](../decisions/001-target-definition.md). |
| `loan_amount` | Loan | decimal |  |
| `loan_duration` | Loan | integer |  |
| `loan_purpose` | Loan | categorical | What the loan is for. One of the values listed under [Loan purposes](#loan-purposes). |
| `two_applicants` | Applicants | boolean |  |
| `relationship_between_applicants` | Applicants | categorical | How the second applicant is related to the first. Empty for a single applicant. One of the values listed under [Relationships between applicants](#relationships-between-applicants). |
| `age` | Applicants | integer |  |
| `main_income` | Income and expenses | decimal |  |
| `other_income` | Income and expenses | decimal |  |
| `total_expenses` | Income and expenses | decimal |  |
| `disposable_income` | Income and expenses | decimal |  |
| `open_credit_count` | Existing credit | integer |  |
| `open_credit_monthly_installments` | Existing credit | decimal |  |
| `open_credit_residual_debt` | Existing credit | decimal |  |
| `number_of_children` | Household and background | integer |  |
| `living_arrangements` | Household and background | categorical | How the applicant lives. One of the values listed under [Living arrangements](#living-arrangements). |
| `occupation_group` | Household and background | categorical | What the applicant does for a living. One of the values listed under [Occupations](#occupations). |
| `education` | Household and background | categorical | Highest education. One of the values listed under [Education levels](#education-levels). |
| `employment_duration` | Employment and residence | integer |  |
| `temporary_job` | Employment and residence | boolean |  |
| `mini_job` | Employment and residence | boolean |  |
| `in_probation` | Employment and residence | boolean |  |
| `residence_duration` | Employment and residence | integer |  |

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

Values of `occupation_group`: the fixed list the real application form accepts, under the names used in the company's code (stored in the data as the snake_case code):

- `employee`: salaried employee (German label: Angestellte/r)
- `civil_service_employee`: salaried employee in the public sector (German label: Angestellte/r (im öffent. Dienst))
- `parent_employee`: salaried employee on (parental) leave (German label: Angestellte/r (in Karenz))
- `employee_short_work`: salaried employee on short-time work (German label: Angestellte/r (in Kurzarbeit))
- `employee_sick_pay`: salaried employee receiving sick pay (German label: Angestellte/r (Krankengeldempfänger))
- `employee_temp_agency`: salaried employee through a temporary work agency (German label: Angestellte/r (über Zeitarbeitsfirma))
- `manager_employed`: employed managing director (including of their own company) (German label: Angestellte/r Geschäftsführer/in (auch eig. GmbH))
- `worker`: manual worker (German label: Arbeiter/in)
- `parent_worker`: manual worker on (parental) leave (German label: Arbeiter/in (in Karenz))
- `apprentice`: apprentice (German label: Lehrling)
- `seasonal_worker`: seasonal worker (German label: Saisonbeschäftigte/r)
- `upper_official`: civil servant with tenure (German label: Beamter/in (pragmatisiert))
- `simple_official`: civil servant without tenure (German label: Beamter/in (nicht pragmatisiert))
- `professional_soldier`: career soldier (German label: Berufssoldat/in)
- `time_soldier`: fixed-term soldier (German label: Soldat/in auf Zeit)
- `self_employed3`: self-employed with a trade business (German label: Selbst. Gewerbetreibende/r)
- `self_employed1`: self-employed freelancer or professional (German label: Selbst. Freiberufler/in)
- `manager_selfemployed`: shareholder or partner in a company (German label: Gesellschafter/in)
- `pensioner`: pensioner (German label: Pensionist/in)
- `student`: university student (German label: Student/in)
- `pupil`: school pupil (German label: Schüler/in)
- `conscript`: military or civilian service, voluntary social or ecological year (German label: Präsenzdienst/ Zivildienst/ FSJ / FÖJ)
- `unemployed`: unemployed, on social assistance or without employment (German label: Arbeitslose/ Sozialhilfe/ ohne Beschäftigung)
- `housewife`: homemaker (German label: Hausfrau/-mann)

## Relationships between applicants

Values of `relationship_between_applicants`: the fixed list the real application form accepts, under the names used in the company's code (stored in the data as the snake_case code):

- `spouse`: spouse (German label: Ehepartner)
- `partner`: unmarried partner (German label: Lebenspartner)
- `other`: other relationship (German label: andere Beziehung)

## Living arrangements

Values of `living_arrangements`: the fixed list the real application form accepts, under the names used in the company's code (stored in the data as the snake_case code):

- `rent`: renting (German label: zur Miete)
- `in_proprietary`: in their own property (German label: im Wohneigentum)
- `with_parents`: with their parents (German label: bei den Eltern)
- `sublet`: subletting (German label: zur Untermiete)
- `genossenschaftswohnung`: in a housing cooperative apartment (German label: in einer Genossenschaftswhg.)
- `gemeindewohnung`: in municipal housing (German label: in einer Gemeindewohnung)

## Education levels

Values of `education`: the fixed list the real application form accepts, under the names used in the company's code (stored in the data as the snake_case code):

- `none`: no school-leaving qualification (a real value, not a missing one) (German label: ohne Schulabschluss)
- `compulsory_school`: compulsory schooling completed, or in an apprenticeship (German label: Pflichtschulabschluss/in Lehre)
- `apprenticeship`: completed apprenticeship (German label: abgeschlossene Lehre)
- `master_craftsman`: master craftsperson (German label: Meister)
- `matura`: upper secondary school-leaving exam (German label: Matura)
- `university`: university degree (German label: Universitäts-/ Hochschulabschluss)
