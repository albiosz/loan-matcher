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
| `relationship_between_applicants` | Applicants | categorical | How the second applicant is related to the first. Empty for a single applicant. One of the values listed under [Relationships between applicants](#relationships-between-applicants). |
| `age` | Applicants | |  |
| `main_income` | Income and expenses | |  |
| `other_income` | Income and expenses | |  |
| `total_expenses` | Income and expenses | |  |
| `disposable_income` | Income and expenses | |  |
| `open_credit_count` | Existing credit | |  |
| `open_credit_monthly_installments` | Existing credit | |  |
| `open_credit_residual_debt` | Existing credit | |  |
| `number_of_children` | Household and background | |  |
| `living_arrangements` | Household and background | categorical | How the applicant lives. One of the values listed under [Living arrangements](#living-arrangements). |
| `occupation_group` | Household and background | categorical | What the applicant does for a living. One of the values listed under [Occupations](#occupations). |
| `education` | Household and background | categorical | Highest education. One of the values listed under [Education levels](#education-levels). |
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

Values of `occupation_group`: the fixed list the real application form accepts, under the names used in the company's code (stored in the data as the snake_case code):

- `employee`: salaried employee
- `civil_service_employee`: salaried employee in the public sector
- `parent_employee`: salaried employee on (parental) leave
- `employee_short_work`: salaried employee on short-time work
- `employee_sick_pay`: salaried employee receiving sick pay
- `employee_temp_agency`: salaried employee through a temporary work agency
- `manager_employed`: employed managing director (including of their own company)
- `worker`: manual worker
- `parent_worker`: manual worker on (parental) leave
- `apprentice`: apprentice
- `seasonal_worker`: seasonal worker
- `upper_official`: civil servant with tenure
- `simple_official`: civil servant without tenure
- `professional_soldier`: career soldier
- `time_soldier`: fixed-term soldier
- `self_employed3`: self-employed with a trade business
- `self_employed1`: self-employed freelancer or professional
- `manager_selfemployed`: shareholder or partner in a company
- `pensioner`: pensioner
- `student`: university student
- `pupil`: school pupil
- `conscript`: military or civilian service, voluntary social or ecological year
- `unemployed`: unemployed, on social assistance or without employment
- `housewife`: homemaker

## Relationships between applicants

Values of `relationship_between_applicants`: the fixed list the real application form accepts, under the names used in the company's code (stored in the data as the snake_case code):

- `spouse`: spouse
- `partner`: unmarried partner
- `other`: other relationship

## Living arrangements

Values of `living_arrangements`: the fixed list the real application form accepts, under the names used in the company's code (stored in the data as the snake_case code):

- `rent`: renting
- `in_proprietary`: in their own property
- `with_parents`: with their parents
- `sublet`: subletting
- `genossenschaftswohnung`: in a housing cooperative apartment
- `gemeindewohnung`: in municipal housing

## Education levels

Values of `education`: the fixed list the real application form accepts, under the names used in the company's code (stored in the data as the snake_case code):

- `none`: no school-leaving qualification (a real value, not a missing one)
- `compulsory_school`: compulsory schooling completed, or in an apprenticeship
- `apprenticeship`: completed apprenticeship
- `master_craftsman`: master craftsperson
- `matura`: upper secondary school-leaving exam
- `university`: university degree
