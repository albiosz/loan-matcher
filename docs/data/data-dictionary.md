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
| `occupation_group` | Household and background | |  |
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
