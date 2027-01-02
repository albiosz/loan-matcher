# Report material

What matters for the project report, ordered by the [grading criteria](project/requirements.md#grading-criteria). These are notes to write the report from, not the report itself. The report has [at most 10 pages](project/requirements.md#deliverables). Details stay in the linked sources.

**When writing from this file:** everything measured so far comes from synthetic data. It shows that the pipeline works and says nothing about real leads. Sections marked _Open_ have no results yet, so do not fill them with assumed ones.

## Status

| Criterion | Points | Material so far |
|---|---|---|
| [Documentation](#1-documentation) | 7 | Pipeline overview, decisions and lessons; personal reflection open |
| [ML pipeline](#2-ml-pipeline) | 14 | Data, analysis, training of the baselines, the MLP and the FT-Transformer, each with and without encoding; optimization, error analysis and final test open |
| [Several models](#3-several-models) | 7 | Models chosen, baselines, MLP and FT-Transformer with and without encoding compared; tuned networks and final test open |
| [Explainable AI](#4-explainable-ai) | 7 | Open |
| [Presentation](#5-presentation) | 5 | Open |

## 1. Documentation

### The project in short

A loan lead is a request for a loan. The project predicts whether a lead converts, meaning that the commission for it is received, from application data such as the loan, income, existing credit and employment. It is a binary classification on tabular data with a rare positive class (about 3%).

### Pipeline steps

| Step | State | Where |
|---|---|---|
| 1. Define the target | Done, one rule open | [Decision 001](decisions/001-target-definition.md) |
| 2. Get data | Synthetic data done, real data not accessible yet | [Notebook 01](../notebooks/01_synthetic_data.ipynb) |
| 3. Explore the data | Done for synthetic data | [Notebook 02](../notebooks/02_eda.ipynb) |
| 4. Preprocess, choose and train models | Preprocessing, baselines, MLP and FT-Transformer with and without encoding done | [Notebook 04](../notebooks/04_preprocessing.ipynb), [notebook 05](../notebooks/05_simple_baselines.ipynb), [notebook 06](../notebooks/06_mlp.ipynb), [notebook 07](../notebooks/07_mlp_piecewise_linear.ipynb), [notebook 08](../notebooks/08_ft_transformer.ipynb), [notebook 09](../notebooks/09_ft_transformer_piecewise_linear.ipynb), [decision 003](decisions/003-baseline-models-and-evaluation.md), [roadmap](https://github.com/albiosz/loan-matcher/issues/25) |
| 5. Optimize | Open | |
| 6. Test, evaluate, analyze errors | Metrics chosen, final test open | [Notebook 03](../notebooks/03_choosing_metrics.ipynb), [decision 003](decisions/003-baseline-models-and-evaluation.md) |
| 7. Explain the results | Open | |

### Design decisions

| Decision | Why | Consequence |
|---|---|---|
| Success means the commission was received | An approved, signed or paid-out loan does not yet bring in the commission | The target is `deducted`, true or false |
| No time limit (the target was `deducted_within_30_days` before) | A late commission counts the same as an early one | Without a deadline, it is less clear when a lead has failed |
| Open cases are not failures | Their outcome is not known yet; counting them as "no" would teach the model something wrong | They get no label. The dataset does not contain such cases yet |
| Only features known at prediction time | Fields filled in later would leak the outcome and make scores look too good | When each field is recorded must be checked on the real data |
| Occupation, education, living arrangements and relationship use the values of the real application form | Invented values would never occur in the real data | How they affect conversion is still an assumption |
| Base single columns on public statistics for Austria, weighted towards people who borrow | Company data is not used, and guesses could not be checked. The average Austrian is not a typical loan applicant | Shares and amounts have sources; relationships and conversion are still assumptions |
| Synthetic data only tests the pipeline | Its patterns are assumptions, so a model can only find what was put in | No model is declared the winner on it |
| Kaggle loan data is not a substitute | The question is about this company's leads | Conclusions wait for the company's data |
| Three simple baselines, then an MLP and an FT-Transformer as the main part | The course is about deep learning, and the question is whether it improves the prediction | The baselines stay short; most work goes into improving the networks step by step |
| Models give a probability per lead, not only yes or no | It says how likely a lead is to convert, which a yes or no hides | Probabilities must match real frequencies, so the rare class is not rebalanced |
| Networks in PyTorch, with embeddings for the categories, early stopping and three random seeds | The training loop stays visible, similar categories can share what is learned, and one run alone is partly luck | Scores of networks are shown as mean and spread |
| Piecewise linear encoding with bins from quantiles, calculated by the library of the method's authors | It makes thresholds easier to learn, and the target is not needed for the bins | Tested as a separate step for each network; the gain is not larger than chance |
| For the FT-Transformer, the same bins as for the MLP and the encoding as in the paper, fixed before the first run | The transformer gets no extra pick on the scored leads, and both networks get the same encoding | The library's recommended version was only checked as an alternative; it is not better here |
| FT-Transformer from the library of the method's authors, with 2 blocks, 64 numbers per token and the training of the MLP | No attention code of our own to test, and a difference in the score comes from the network, not from other settings | Clearly slower to train; its size and learning rate are not tuned yet |
| Log loss as the main metric, precision and recall in the top 10% beside it; no accuracy | Always predicting "no" is right 97% of the time. Log loss checks the probabilities, precision and recall show the practical use | Models are compared by their improvement over giving every lead the average rate |
| One log loss function for training, scores and comparisons, with the formula left to PyTorch | The author does not want several functions that do the same, nor a formula of our own to maintain | All model notebooks need PyTorch |

Sources: decisions [001](decisions/001-target-definition.md), [002](decisions/002-features-known-at-prediction.md), [003](decisions/003-baseline-models-and-evaluation.md), [004](decisions/004-data-sources.md), [005](decisions/005-form-values.md), [006](decisions/006-public-statistics.md), [007](decisions/007-preprocessing.md), [008](decisions/008-training-the-networks.md), [009](decisions/009-piecewise-linear-encoding.md), [010](decisions/010-ft-transformer.md), [011](decisions/011-ft-transformer-with-encoding.md).

### Experience and self-reflection

What happened, as a starting point:

- **The target was unclear at first.** The name `deducted_within_30_days` was used before it was defined, and the documents disagreed: one said "deducted", another said the loan is paid out within 30 days. Defining it changed the name, the meaning and the time limit after the generator and the analysis already existed.
- **The first guess for the conversion rate was wrong.** It was 12% and was corrected to about 3%. This turns the task into one with a rare class and rules out accuracy as the main measure.
- **A plot exposed a bug in the data.** The age histogram showed spikes. One cause was the plot: bars of about 1.3 years, so some held two ages. The other was the generator: ages outside 18 to 75 were moved to the limit, which gave 1,504 applicants aged 18 but only 318 aged 19. After the fix it was 294 and 323. At that time, the error had also raised the share of applicants in probation from 2.9% to 3.9%. See [pull request 11](https://github.com/albiosz/loan-matcher/pull/11).
- **Real data was not available,** so the pipeline is built on a stand-in and results about real leads have to wait.

_Open, only the author can write this:_

- What was harder or easier than expected?
- What would you do differently, for example define the target before generating data?
- How did working with AI tools help, and where did their output need correcting?
- What did you learn about deep learning on tabular data?

### Outlook

- Get the real data, compare it with the synthetic data in notebook 02, and correct the assumptions.
- Clarify with the company:
  - Is there a final status for cases that ended without a commission?
  - Is the date of the commission stored?
  - Does the estimate of 3% refer to received commissions?
- Add the points in time (request created, commission received, observed until), so that open cases can be recognized.

## 2. ML pipeline

### Data selection

**Why synthetic data:** the company has not granted access to the real data yet. Generating leads with the same 25 fields allows the whole pipeline to be built now. A real export with the same columns can later replace the file without changing the notebooks' logic.

**How it is generated** ([notebook 01](../notebooks/01_synthetic_data.ipynb), [specification](../openspec/specs/synthetic-data-generator/spec.md)): 50,000 leads over the year 2025, in four steps that build on each other.

1. **Applicants and employment:** age (18 to 75) drives occupation, children, housing and time in the job. Occupation, education, living arrangements and relationship take the values of the real application form. Employment and education fit the occupation: pupils have at most a mini job, seasonal work is always temporary, and people on leave still count as employed.
2. **Income, expenses and existing credit:** income follows occupation, education and time in the job; expenses follow housing and household size. Disposable income is what remains after expenses and credit installments.
3. **Loan:** the purpose sets the typical amount, income scales it, and the duration follows the amount.
4. **Outcome:** a lead converts when two things come together.
   - _Eligibility:_ can the lead afford the loan and qualify for it?
   - _Intent:_ does the lead want it? A tight budget or existing credit raises the need.

**Why the outcome is built this way:**

- Need raises intent but lowers eligibility. Conversion is therefore highest for low to middle disposable incomes, and high earners still convert.
- Random noise is added because, from knowledge of the business, nearly any lead can convert. No model can predict everything, just as in reality.
- The overall rate is set to about 3%, a business estimate.

**What makes the data trustworthy as a test:** the fields are checked against the data dictionary, a fixed seed gives identical data, other seeds also give about 3%, and built-in checks stop the notebook when a rule is broken.

**What the numbers are based on:** published figures for Austria, mainly from Statistik Austria and the Austrian National Bank (OeNB), listed with sources and calculations in [public-statistics.md](data/public-statistics.md).

| Data used | Source |
|---|---|
| Who borrows, by age, occupation, housing and education | OeNB household survey, 2014 |
| Age, occupation, income, education, housing | Statistik Austria, 2024 and 2025 |
| Residual debt | OeNB household survey, 2021 |
| Loan amount and purposes, open credit, installments | Press releases of the comparison portal durchblicker, 2023 and 2025; purposes also OeNB, 2014 |
| Social assistance, mini-job limit, family allowance | Official rates for 2025 |
| Accepted values of occupation, education, living arrangements and relationship | Real application form |
| Conversion rate of 3%, need and noise | Knowledge of the business |

No records or statistics from the company and no Kaggle data are used. The published figures are totals, shares and medians, never records of people. They were looked up with an AI tool, so check them against the source before citing them.

Each group counts by its size times how often it borrows. For example, tenants have unsecured loans more than twice as often as owners (30% and 12% of households), so they are more common among the leads than in the population. The notebook compares key figures with the published ones and stops if they drift apart.

This changed the data clearly: the mean loan is now 19,000 EUR, and fewer applicants have open credit (40% instead of 56%). The age distribution hardly changed, so that guess was already close.

**Limits:** the relationships between columns and the conversion are assumptions, and so are shares without a public source. The sources are from different years (2014 to 2025), and the loan amounts come from a single comparison portal. Units (EUR per month, durations in months) must be confirmed on real data. Employment duration has small peaks at whole years, caused by how the generator limits it.

### Preprocessing

The same for all models, learned from the training part only, because a model in use does not know later leads ([notebook 04](../notebooks/04_preprocessing.ipynb), [decision 007](decisions/007-preprocessing.md)). Identifiers and time are not used as features. The 22 features become 72 numeric columns.

| Step | How | Why |
|---|---|---|
| Fill missing numbers | Median, plus a column "was missing" for each number that has gaps in training | The median is not pulled up by a few very high values, and a missing value can be a hint |
| Fill missing categories | Own value `not_given` | An empty relationship means a single applicant |
| Scale numbers | Average 0, standard deviation 1 | Otherwise a column could dominate just because of its unit |
| Encode numbers in bins | Only for the networks with piecewise linear encoding, see [below](#piecewise-linear-encoding) | Makes thresholds easier to learn |
| Encode categories | One column per value; for the networks, an embedding (4 learned numbers per value) | Numbering the values would suggest an order. Unknown values get 0 everywhere |

Some columns have missing values on purpose, to imitate a real export: education 4%, residence duration 3%, employment duration 2%, number of children 2%, occupation group 1%.

_Open:_ derived features.

### Statistical analysis

From [notebook 02](../notebooks/02_eda.ipynb), summarized in the [EDA notes](data/eda-notes.md). These figures describe the generator, not real leads.

- **Target:** 1,482 of 50,000 leads convert (3.0%).
- **Applicants:** 18 to 75 years old, mean 42. The most common occupations are `worker` (32%) and `employee` (28%). 16.2% are not employed, 40% have open credit and 13% have no disposable income.
- **Loans:** the median is 14,900 EUR over 48 months.

| Group | Conversion rate |
|---|---|
| All leads | 3.0% |
| Overdraft replacement / debt conversion | 4.4% / 3.8% |
| Journey / other purpose | 2.2% / 2.2% |
| No disposable income | 0.2% |
| Monthly payment above disposable income | 0.9% |
| In probation / mini job | 1.4% / 1.1% |
| Age 18 to 24 / 25 and older | 1.8% / 2.4 to 3.5% |

**Comparing synthetic and real data:** notebook 02 can load a second dataset and scores the difference per column from 0 (same) to 1 (completely different). It uses the Kolmogorov-Smirnov statistic for numbers and the total variation distance for categories, because both are easy to read and need no binning. Below 0.10 counts as similar, from 0.20 as shifted; these limits are rules of thumb. As a test, two synthetic datasets with different seeds scored at most 0.01, and an income multiplied by 12 scored 0.93.

### Model selection and training

The models are chosen, see [Several models](#3-several-models). The baselines are trained in [notebook 05](../notebooks/05_simple_baselines.ipynb), each with one setting and a few values. The setting with the best log loss on the validation part was kept. The rare class is not rebalanced.

| Synthetic data, improvement in log loss | Setting | Training | Validation |
|---|---|---|---|
| Logistic regression | `C` = 0.01 / **0.1** / 1 | 2.8% / 3.7% / 4.0% | 2.7% / **3.2%** / 3.2% |
| Random forest, 300 trees | at least 1 / 10 / **50** / 200 leads per leaf | 81.4% / 32.5% / 15.2% / 7.3% | -0.3% / 4.0% / **4.3%** / 3.9% |
| Gradient boosting | 2 / **4** / 8 / 31 leaves per tree | 4.6% / 5.5% / 9.0% / 17.9% | 4.4% / **4.7%** / 4.5% / 3.6% |

**Overfitting is the main risk:** with its default setting (one lead per leaf), the random forest is excellent on known leads and useless on new ones. Only 867 of the 30,000 training leads converted, so trees with much freedom learn noise.

**First network** ([notebook 06](../notebooks/06_mlp.ipynb), [decision 008](decisions/008-training-the-networks.md)): an MLP with two hidden layers of 64 units, 20% dropout and embeddings for the categories, 7,077 weights in total. It is trained with the log loss, batches of 256 leads and a learning rate of 0.001. These are common starting values, not tuned ones; the number of layers is defended [below](#architecture-of-the-mlp). Training stops when the validation score has not improved for 10 epochs, and the best epoch is kept.

| Synthetic data, improvement in log loss | Best epoch | Training | Validation |
|---|---|---|---|
| MLP, seed 0 | 10 | 6.1% | 2.5% |
| MLP, seed 1 | 13 | 7.2% | 3.1% |
| MLP, seed 2 | 13 | 7.2% | 3.7% |

**Learning curves:** in the first epochs, the loss falls on training and validation leads. Then the training loss keeps falling, while the validation loss hardly improves any more: the network starts to memorize. Longer training does not help. The validation curve jumps, because only 302 of those leads converted.

#### Architecture of the MLP

Two hidden layers of 64 units were picked before any comparison, as a common starting point:

- **No hidden layer** is basically logistic regression.
- **One layer** can learn bends and thresholds, such as "no money left each month".
- **A second layer** can combine what the first one found, for example "high loan" with "low income".
- **Each further layer** adds weights and so more room to memorize, while only 867 training leads converted.

Afterwards, other shapes were compared, with three seeds each and everything else unchanged:

| Synthetic data, improvement in log loss | Weights | Training, mean | Validation, mean | Lowest to highest seed |
|---|---|---|---|---|
| No hidden layer | 269 | 3.8% | 3.3% | 3.2% to 3.5% |
| 1 layer, 64 units | 2,917 | 8.4% | 3.5% | 3.3% to 3.9% |
| **2 layers, 64 units (used)** | 7,077 | 6.8% | 3.1% | 2.5% to 3.7% |
| 3 layers, 64 units | 11,237 | 6.7% | 3.2% | 2.9% to 3.7% |
| 4 layers, 64 units | 15,397 | 6.6% | 3.2% | 2.8% to 3.4% |
| 2 layers, 32 units | 2,629 | 7.3% | 3.1% | 2.8% to 3.8% |
| 2 layers, 128 units | 22,117 | 7.2% | 2.8% | 2.6% to 3.0% |

- **What can be defended:** the choice is reasonable, and a deeper or wider network would not have been better. The size is not what holds the network back.
- **What cannot be claimed:** that two layers are the best choice. One layer is at least as good, and even no hidden layer scores about the same. The expected benefit of the second layer is not visible on this data.
- **Why two layers stay for now:** the differences are about as small as the chance between seeds, so picking the highest score would mostly pick luck. Step 7 tunes the shape together with the other settings.

**Why embeddings instead of one-hot encoding:** both turn a category into numbers, but only embeddings can express that two values are similar.

| | One-hot encoding (baselines) | Embedding (networks) |
|---|---|---|
| Input for one occupation | 25 numbers: a 1 in its own column, otherwise 0 | 4 numbers |
| Where the numbers come from | Fixed | Learned during training, together with all other weights |
| Similarity | Every occupation is equally different from all others | Occupations that behave alike can get similar numbers |

- **Main reason:** the numbers can take on a meaning for the task. What the network learns about one occupation can then help with a similar one.
- **How they are related:** an embedding gives the same result as one-hot encoding followed by a small linear layer. It looks up the row directly instead of multiplying by zeros.
- **Also:** the FT-Transformer needs embeddings anyway.
- **Not tested:** whether similar occupations really got similar numbers here, and whether embeddings score better than one-hot encoding in this network.

**Size of the embeddings:** each category value is described by 4 learned numbers, also picked before any comparison. The categories have 4 to 25 values, so a few numbers should be enough. Fewer could be too coarse, and more add weights that rare values have too few leads to learn from.

| Synthetic data, improvement in log loss | Weights | Training, mean | Validation, mean | Lowest to highest seed |
|---|---|---|---|---|
| 1 number per value | 5,946 | 6.7% | 2.9% | 2.4% to 3.3% |
| 2 numbers | 6,323 | 7.2% | 2.8% | 2.4% to 3.2% |
| **4 numbers (used)** | 7,077 | 6.8% | 3.1% | 2.5% to 3.7% |
| 8 numbers | 8,585 | 6.0% | 3.3% | 2.6% to 3.7% |
| 16 numbers | 11,601 | 5.3% | 3.2% | 2.9% to 3.6% |

Again a reasonable, small choice, not a proven best one: the differences are smaller than the chance between seeds.

#### Piecewise linear encoding

**What it does** ([notebook 07](../notebooks/07_mlp_piecewise_linear.ipynb), [decision 009](decisions/009-piecewise-linear-encoding.md)): each of the 13 numbers is cut into bins that hold about the same number of training leads. The network gets one value per bin: 1 if the number lies above the bin, 0 if below, and a share if inside. Each bin has its own weight in the first layer, so the effect of a number can differ between low and high values. Network, training and seeds stay the same.

| Synthetic data, improvement in log loss | Weights | Training, mean | Validation, mean | Lowest to highest seed |
|---|---|---|---|---|
| Plain MLP | 7,077 | 6.8% | 3.1% | 2.5% to 3.7% |
| Up to 4 bins | 8,997 | 6.7% | 2.8% | 2.8% to 2.9% |
| Up to 8 bins | 11,429 | 6.3% | 3.5% | 3.3% to 3.9% |
| **Up to 16 bins (best)** | 15,653 | 7.7% | 3.6% | 3.5% to 3.8% |
| Up to 32 bins | 23,909 | 7.2% | 3.5% | 3.4% to 3.7% |

- **Four bins are too coarse:** the lowest bin of the disposable income reaches from about -20,000 to 644 EUR, so the threshold at 0 EUR disappears in it. From 8 bins on, one edge lies exactly at 0.
- **Between 8 and 32 bins,** no clear difference can be seen.
- **Not tested:** bins chosen with the target, and extra learned layers per number. The paper describes both.

#### FT-Transformer

**What it does** ([notebook 08](../notebooks/08_ft_transformer.ipynb), [decision 010](decisions/010-ft-transformer.md)): every field of a lead becomes a token, a list of 64 learned numbers. An extra token takes in information from all fields and ends up as a summary of the whole lead; the prediction is made from it. In each **block**, the tokens of a lead look at each other (**attention**): each takes over more from those that are important for it, and the weights are calculated anew for every lead. The MLP, in contrast, mixes all fields in its first layer.

**Training from scratch,** with the same inputs, seeds and settings as the MLP, so that only the network differs:

| Synthetic data, improvement in log loss | Weights | Training, mean | Validation, mean | Lowest to highest seed | Time per training |
|---|---|---|---|---|---|
| Plain MLP | 7,077 | 6.8% | 3.1% | 2.5% to 3.7% | 6 seconds |
| **FT-Transformer, 2 blocks, 64 numbers (used)** | 73,557 | 5.3% | 4.6% | 4.1% to 5.1% | 141 seconds |
| 1 block, 64 numbers | 40,107 | 5.8% | 5.1% | 4.9% to 5.2% | |
| 3 blocks, 64 numbers | 107,007 | 6.1% | 5.0% | 4.7% to 5.1% | |
| 2 blocks, 32 numbers | 20,329 | 6.4% | 4.7% | 4.7% to 4.8% | |

Times are for 4 processor cores without a graphics card. Those of the other sizes are not comparable, because several networks were trained at once. Scores can shift slightly on another computer.

- **Why this size:** it was fixed before the first run. Two blocks let the fields look at each other before the extra token reads them. Half the token size that the library suggests leaves less room to memorize.
- **What can be defended:** every one of the 12 runs beats the best seed of the plain MLP, so the kind of network matters more than its size.
- **What cannot be claimed:** that two blocks are the best choice. One block is at least as good, so comparing the fields with each other first brings no visible gain on this data. Why the FT-Transformer is better was not tested.
- **Learning curves:** training and validation loss fall together for 7 or 8 epochs, longer than for the MLP, then the network starts to memorize. Both curves jump, possibly because the learning rate of the MLP is a bit too high here.

#### FT-Transformer with piecewise linear encoding

**What it does** ([notebook 09](../notebooks/09_ft_transformer_piecewise_linear.ipynb), [decision 011](decisions/011-ft-transformer-with-encoding.md)): a number used to move its token along a straight line. Now it is split into bins first, and each bin has its own learned list of 64 numbers. The token is the sum of these lists, each multiplied by the value of its bin, so the line can bend at every bin edge. Everything else stays the same.

| Synthetic data, improvement in log loss | Weights | Training, mean | Validation, mean | Lowest to highest seed |
|---|---|---|---|---|
| FT-Transformer without bins | 73,557 | 5.3% | 4.6% | 4.1% to 5.1% |
| **Up to 16 bins, version A (used)** | 86,037 | 6.5% | 4.8% | 4.7% to 4.8% |
| Up to 8 bins, version A | 79,381 | 6.2% | 4.9% | 4.8% to 5.1% |
| Up to 32 bins, version A | 99,349 | 6.9% | 4.7% | 4.6% to 5.0% |
| Up to 16 bins, version B | 86,869 | 6.8% | 4.7% | 4.6% to 4.8% |

Version A is the encoding from the paper. Version B, recommended by the library, keeps the straight line and learns the bends as a correction.

- **Why this setting:** 16 bins were taken over from the MLP and version A was fixed before the first run. The other rows were only checked afterwards.
- **What can be defended:** the setting hardly matters, so another one would not have changed the conclusion.
- **Cost:** one training takes 134 seconds instead of 112, in this run on 4 processor cores.

The generator notebook contains one quick check, which is not a project result. A gradient boosting model was trained on the first 80% of the year and tested on the last 20%, because a model in use also predicts later leads from earlier ones.

| Synthetic data, seed 42 | ROC AUC | PR AUC |
|---|---|---|
| Random guessing | 0.500 | 0.031 |
| Gradient boosting, default settings | 0.636 | 0.049 |
| Noise-free signal (roughly the best possible) | 0.704 | 0.068 |

The model finds part of the signal that was put in, and the low ceiling comes from the noise. The [journal](journal/2026-11-01.md) gives 0.65 and 0.69; those are from an earlier version of the generator.

### Optimization

_Open._ To collect: what was tuned, how, on which validation data, and the scores before and after.

### Error analysis

First finding from [notebook 05](../notebooks/05_simple_baselines.ipynb), synthetic data: logistic regression misjudges leads without disposable income. It gives them 1.7% on average, gradient boosting 0.4%, and 0.2% really converted. This is a threshold, and a linear model can only draw a gradual line. The pattern was built into the data on purpose.

_Open:_ the full analysis in step 8. To collect: which leads are misjudged, in which groups, and the likely reasons.

### Test and evaluation

**Split:** by time, the oldest 60% of the leads for training, the next 20% for validation, the newest 20% only for the final test. A model in use also predicts later leads from earlier ones.

**How the metrics were chosen** ([notebook 03](../notebooks/03_choosing_metrics.ipynb), [decision 003](decisions/003-baseline-models-and-evaluation.md)), with gradient boosting as an example model:

1. **Accuracy misleads.** The model and always saying "no" both reach 97.0%, and neither finds one of the 302 converting leads.
2. **"Yes from 50%" does not work.** The highest probability is 45%, the average 2.9%. Recall is 0% and precision cannot be calculated.
3. **Precision and recall in the top 10%** count the 10% of leads with the highest probability as "yes". This always gives a cutoff.
4. **Log loss** is needed too, because precision and recall only use the order. A copy of the model with far too high probabilities (69% on average in the top 10%) has the same precision and recall, but a far worse log loss.

| Synthetic data, validation part | Improvement in log loss | Precision, top 10% | Recall, top 10% |
|---|---|---|---|
| Average rate for every lead | 0% | 3.0% | 10% |
| Example model | 4.5% (3.3 to 5.9) | 6.4% (5.1 to 8.3) | 21% (18 to 26) |
| Overconfident copy | -340% | 6.4% | 21% |

In brackets: 95% ranges. They are wide because the part has only 302 converting leads. In a trial, the noise-free signal of the generator reached an improvement of only about 5%, so small numbers are expected.

**Comparing two models:** the ranges of two models may overlap although one is really better, because both are scored on the same leads. The difference is therefore measured on the same random redraws; if its range includes 0, there is no clear winner.

Results of the baselines: [Several models](#3-several-models). _Open:_ results of the tuned networks and of the final test.

## 3. Several models

**Question:** can deep learning improve the prediction compared with simple models?

- **Baselines, kept short:** logistic regression as the simple reference, plus random forest and histogram-based gradient boosting, two ensembles known from the course.
- **Main part:** an MLP (simple neural network) and an FT-Transformer, both trained from scratch, each with and without piecewise linear encoding. This shows whether a gain comes from the transformer or from the encoding.

Reasons, rejected alternatives (CatBoost, AdaBoost) and what is postponed (stacking): [decision 003](decisions/003-baseline-models-and-evaluation.md). Literature: [links](references/links.md).

**The path:** each step changes one thing and states an expectation before the run. The expectations are drafts until the step starts.

| Step | Expectation | Result |
|---|---|---|
| [1. Set up a fair comparison](https://github.com/albiosz/loan-matcher/issues/16) | Always "no" is 97% accurate, so accuracy does not help | Confirmed; log loss chosen as the main metric. Split, preprocessing and metrics are shared by all models |
| [2. Simple baselines](https://github.com/albiosz/loan-matcher/issues/17) | Tree ensembles rank somewhat better than logistic regression | Partly confirmed: better log loss and ROC AUC, but not better in the top 10% |
| [3. MLP](https://github.com/albiosz/loan-matcher/issues/18) | About the level of the baselines, probably not better than boosting | Partly confirmed: level of logistic regression, behind the tree models |
| [4. MLP with piecewise linear encoding](https://github.com/albiosz/loan-matcher/issues/19) | Better than the plain MLP | Not confirmed: better on average, but not by more than the variation between seeds |
| [5. FT-Transformer](https://github.com/albiosz/loan-matcher/issues/20) | Better than the plain MLP, slower to train | Confirmed: its weakest seed is above the best seed of the MLP, at roughly 25 times the training time. On the level of gradient boosting, not better |
| [6. FT-Transformer with piecewise linear encoding](https://github.com/albiosz/loan-matcher/issues/21) | Better than without the encoding | Not confirmed: slightly better on average, but not by more than the variation between seeds. The gain over the MLP comes from the transformer, not from the encoding |
| [7. Tune the networks](https://github.com/albiosz/loan-matcher/issues/22) | Small gain | _Open_ |
| [8. Final test and error analysis](https://github.com/albiosz/loan-matcher/issues/23) | Small differences between the best models | _Open_ |
| [9. Explain the predictions](https://github.com/albiosz/loan-matcher/issues/24) | Affordability, employment and purpose matter most | _Open_ |

**Results of the baselines** ([notebook 05](../notebooks/05_simple_baselines.ipynb)), best setting each:

| Synthetic data, validation part | Improvement in log loss | Precision, top 10% | Recall, top 10% | Average precision | ROC AUC |
|---|---|---|---|---|---|
| Average rate for every lead | 0% | 3.0% | 10% | 0.030 | 0.500 |
| Logistic regression | 3.2% (2.0 to 4.7) | 6.5% (5.0 to 8.1) | 22% (17 to 27) | 0.056 | 0.653 |
| Random forest | 4.3% (3.3 to 5.2) | 5.9% (4.5 to 7.3) | 20% (16 to 24) | 0.055 | 0.679 |
| Gradient boosting | **4.7%** (3.8 to 5.5) | 6.2% (4.7 to 8.1) | 21% (16 to 26) | 0.053 | 0.677 |

- **Difference in log loss improvement, in percentage points:** random forest minus logistic regression +1.1 (0.1 to 2.0), gradient boosting minus logistic regression +1.4 (0.4 to 2.4), gradient boosting minus random forest +0.4 (-0.1 to 0.9), so no clear winner between the two.
- **Why the trees are better:** they recognize leads with little or no disposable income, which almost never convert. Those leads are not in the top 10% anyway, so precision and recall do not improve.
- **The score to beat is 4.7%.** Little room is left: the generator's noise-free signal reached only about 5% in a trial.
- The settings were chosen on the same leads that are scored here, so the scores are slightly too good. The expectation was written after a first trial, not before any run.

**Results of the MLP** ([notebook 06](../notebooks/06_mlp.ipynb)), three runs that differ only in the random seed:

| Synthetic data, validation part | Improvement in log loss | Precision, top 10% | Recall, top 10% | Average precision | ROC AUC |
|---|---|---|---|---|---|
| Mean of the seeds | 3.1% | 6.2% | 20.6% | 0.054 | 0.661 |
| Lowest to highest seed | 2.5% to 3.7% | 5.3% to 6.9% | 17.5% to 22.8% | 0.051 to 0.058 | 0.650 to 0.669 |

- **About as good as logistic regression:** the difference in log loss improvement is -0.7 to +0.4 percentage points, depending on the seed, and never clear.
- **Behind gradient boosting:** by 2.1, 1.5 and 1.0 points. The first is clear, the second only just, the third is not.
- **One reason:** leads without disposable income are recognized only partly. The MLP gives them 1.0% on average, gradient boosting 0.4%, logistic regression 1.7%, and 0.2% really converted. A tree cuts at 0 EUR with one question; a network has to build the step from many small bends.
- **One run is not enough:** the seed alone changes the score by up to 1.2 points, as much as the gap between some models.
- The best epoch was chosen on the same leads that are scored here, so the scores are slightly too good.

**Results of the MLP with piecewise linear encoding** ([notebook 07](../notebooks/07_mlp_piecewise_linear.ipynb)), up to 16 bins, same three seeds:

| Synthetic data, validation part | Improvement in log loss | Precision, top 10% | Recall, top 10% | Average precision | ROC AUC |
|---|---|---|---|---|---|
| Mean of the seeds | 3.6% | 6.0% | 19.9% | 0.051 | 0.662 |
| Lowest to highest seed | 3.5% to 3.8% | 5.8% to 6.1% | 19.2% to 20.2% | 0.050 to 0.051 | 0.658 to 0.667 |

- **The gain is not larger than chance.** Before the run, "it helped" was defined as: the lowest seed with encoding is above the highest seed without. It is not (3.5% and 3.7%). Seed by seed, the difference is +1.0, +0.7 and -0.2 percentage points, never clear.
- **The threshold is found:** leads without disposable income now get 0.5% on average instead of 1.0%. Gradient boosting gives 0.4%, and 0.2% really converted. These are only 13% of the leads, so the total score changes little.
- **Still behind gradient boosting** by 0.9 to 1.2 points, for one seed clearly.
- **Limits:** the number of bins was chosen on the same leads that are scored here, which favors the encoding. With about 300 converting leads and three seeds, a small gain cannot be told from chance, so the result does not show that the encoding is useless.

**Results of the FT-Transformer** ([notebook 08](../notebooks/08_ft_transformer.ipynb)), same three seeds:

| Synthetic data, validation part | Improvement in log loss | Precision, top 10% | Recall, top 10% | Average precision | ROC AUC |
|---|---|---|---|---|---|
| Mean of the seeds | 4.6% | 7.2% | 24.0% | 0.057 | 0.685 |
| Lowest to highest seed | 4.1% to 5.1% | 6.3% to 7.8% | 20.9% to 25.8% | 0.052 to 0.061 | 0.673 to 0.693 |

- **Better than the plain MLP.** Before the run, "better" was defined as: the lowest seed is above the highest seed of the MLP. It is (4.1% and 3.7%). Seed by seed, the difference is +2.6, +1.7 and +0.4 percentage points, clear for the first two.
- **Better than logistic regression** by 0.8 to 1.8 points, clear for all three seeds, for one only just.
- **Level with gradient boosting:** +0.4, +0.1 and -0.6 points, never clear. So far, deep learning catches up with the best simple model but does not beat it, and it takes more time.
- **The threshold is still found only partly:** leads without disposable income get 0.8% on average, the plain MLP gives 1.0%, gradient boosting 0.4%, and 0.2% really converted. The gain comes from elsewhere. The encoding in bins solved this for the MLP, which is why the combination was tested next.
- **Limits:** the best epoch was chosen on the leads that are scored here, and the training settings were not adapted to this network.

**Results of the FT-Transformer with piecewise linear encoding** ([notebook 09](../notebooks/09_ft_transformer_piecewise_linear.ipynb)), up to 16 bins, same three seeds:

| Synthetic data, validation part | Improvement in log loss | Precision, top 10% | Recall, top 10% | Average precision | ROC AUC |
|---|---|---|---|---|---|
| Mean of the seeds | 4.8% | 6.6% | 22.0% | 0.055 | 0.681 |
| Lowest to highest seed | 4.7% to 4.8% | 6.4% to 6.8% | 21.2% to 22.5% | 0.054 to 0.056 | 0.679 to 0.683 |

**Where the gain comes from,** mean improvement in log loss of three seeds (synthetic data, gains in percentage points, calculated before rounding):

| | Without encoding | With encoding | Gain from the encoding |
|---|---|---|---|
| MLP | 3.1% | 3.6% | +0.5 |
| FT-Transformer | 4.6% | 4.8% | +0.1 |
| **Gain from the transformer** | +1.5 | +1.2 | |

- **The transformer matters, the encoding hardly.** Even the weakest FT-Transformer without encoding (4.1%) is above the best MLP with encoding (3.8%).
- **The gain from the encoding is not larger than chance.** Before the run, "it helped" was defined as: the lowest seed with encoding is above the highest seed without. It is not (4.7% and 5.1%). Seed by seed, the difference is -0.3, -0.1 and +0.7 percentage points, never clear.
- **The threshold is found:** leads without disposable income now get 0.5% on average instead of 0.8%. Gradient boosting gives 0.4%, and 0.2% really converted.
- **Level with gradient boosting:** +0.1 points for each seed, never clear. Against logistic regression, it is clearly better for all three seeds (+1.5 points each).
- **Steadier, perhaps:** for both networks, the seeds lie closer together with the encoding. Three seeds are too few to be sure.
- **Limits:** the best epoch and the number of bins were chosen on the leads that are scored here. A small gain cannot be told from chance with about 300 converting leads, so the result does not show that the encoding is useless.

## 4. Explainable AI

_Open._ The criteria name LIME, Shapley values and LIT, and ask for an own interpretation.

Useful for later: on synthetic data the true drivers are known (affordability, need, purpose, employment). This makes it possible to check whether an explanation method finds them, before trusting it on real data.

## 5. Presentation

_Open._ There are 20 minutes, so it shows only the main facts, such as the decisions and the dataset. The criteria say about 5 minutes per person plus at least 5 minutes of discussion. Slides go to [presentations/](presentations/).
