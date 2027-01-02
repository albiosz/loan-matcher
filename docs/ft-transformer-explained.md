# The FT-Transformer explained

A reference to come back to when the details have faded. It explains how the network works, why each part exists, and how piecewise linear encoding (PLE) fits in. Scores and the reasons for our settings are in [report.md](report.md) and [decision 010](decisions/010-ft-transformer.md).

**State:** the FT-Transformer is built ([notebook 08](../notebooks/08_ft_transformer.ipynb)). PLE is built for the MLP ([notebook 07](../notebooks/07_mlp_piecewise_linear.ipynb)), but not yet for the FT-Transformer ([step 6](https://github.com/albiosz/loan-matcher/issues/21)).

All example values marked _made up_ only show the calculation. They do not come from a trained network.

1. [The short version](#1-the-short-version)
2. [Feature tokenizer: every field becomes 64 numbers](#2-feature-tokenizer-every-field-becomes-64-numbers)
3. [Attention: the fields look at each other](#3-attention-the-fields-look-at-each-other)
4. [The extra token: one summary per lead](#4-the-extra-token-one-summary-per-lead)
5. [PLE: letting a number bend](#5-ple-letting-a-number-bend)
6. [Questions that come up again](#6-questions-that-come-up-again)
7. [Our settings and the papers](#7-our-settings-and-the-papers)

## 1. The short version

FT stands for **feature tokenizer**. The diagram shows the whole network, with its three most important parts in color: the feature tokenizer, PLE and the extra token.

[![A lead goes through the feature tokenizer, where numbers can be split into bins by PLE. Each field becomes a token of 64 numbers, and an extra token joins them. In block 1 all tokens look at each other, in block 2 only the extra token reads the others. It alone gives the prediction.](ft-transformer-architecture.svg)](ft-transformer-architecture.svg)

PLE is optional. Without it, the scaled income is multiplied by one learned list, like the yes/no field. Click the diagram to enlarge it. It has the format of a slide, so it can also be used in a presentation.

| Part | Problem it solves |
|---|---|
| Feature tokenizer | An income and an occupation cannot be compared directly. As lists of the same length, they can |
| Attention | What one field means often depends on another, such as the loan amount and the income |
| Extra token | There are 25 tokens, but only one prediction is needed |
| PLE (optional) | Without it, a number can only move its token along a straight line |

The data keeps this shape on its way:

| After | Shape for one lead |
|---|---|
| Input | 25 values |
| Tokenizer | 25 × 64 |
| Adding the extra token | 26 × 64 |
| Block 1 | 26 × 64 |
| Block 2 | 1 × 64, only the extra token |
| Last layer | 1 number |

The 20 number columns are 13 real numbers, 3 "was missing" columns and 4 yes/no fields.

## 2. Feature tokenizer: every field becomes 64 numbers

A **token** is a list of 64 numbers that stands for one field of one lead. The paper's formula is `token = bias + f(value)`.

### A token is an embedding

An embedding is a list of learned numbers that stands for something, such as the word "king" in a language model. A token here is the embedding of one field. The name _tokenizer_ is a bit misleading: in a language model, it cuts text into pieces, and the embedding comes afterwards. A lead is already split into fields, so only the embedding is left to do.

**Why is a special part needed for this?** A language model only has words, and each word has its own learned row in a table. A lead has words **and** numbers. A table cannot hold a row for every possible income, so numbers need another way:

| | What is learned | How the embedding is made |
|---|---|---|
| Word in a language model | One list per word | Look up |
| Category | One list per value | Look up, add the bias |
| Number | One list per field | Multiply by the value, add the bias |
| Number with [PLE](#5-ple-letting-a-number-bend) | One list per bin | Multiply by how full each bin is, add up, add the bias |

Afterwards all fields have the same form, and the transformer can treat them alike.

### A number field

**Step 1: scale the value.** Say the average income is 2,500 EUR and the standard deviation is 1,000 EUR (_made up_). An income of 3,000 EUR becomes `(3000 - 2500) / 1000 = 0.5`.

**Step 2: do the same small calculation 64 times,** each time with another learned weight and bias (_made up_):

| Position | Weight | Bias | Calculation | Result |
|---|---|---|---|---|
| 1 | 0.8 | 0.1 | 0.5 × 0.8 + 0.1 | **0.5** |
| 2 | -0.4 | 0.3 | 0.5 × -0.4 + 0.3 | **0.1** |
| 3 | 0.2 | -0.5 | 0.5 × 0.2 - 0.5 | **-0.4** |
| … | … | … | … | … |
| 64 | 1.0 | 0.0 | 0.5 × 1.0 + 0.0 | **0.5** |

The result column is the income token. 3,000 is not split into 64 parts: it is one number in 64 versions.

### A category field

There is nothing to multiply. Each value, such as `worker`, has its own learned row of 64 numbers in a table. The network looks up the row and adds the bias of the field.

### Which numbers are shared?

- **Each field has its own weights and bias.** Income and age do not share them.
- **All leads share them.** Only the value differs from lead to lead.
- **Training finds them.** They start random and are adjusted together with the rest of the network.

### Why 64 versions of one number?

For the income alone it would be pointless, because the 64 numbers contain nothing new. They are needed for the next step:

1. **Identity.** After scaling, an income and an age can both be 0.5. Attention handles all tokens with the same calculation and does not know their position. Own weights and biases turn the same 0.5 into two different tokens.
2. **Several kinds of relationship.** The loan amount may matter with the income in one way and with the age in another. Different positions in the list can serve different relationships.
3. **Working space.** Attention later mixes information from other fields into the token. One number could not hold "average income, but a high loan and two children".

Think of a form with 64 boxes per field. At first, all boxes are filled from the field's own value. The space is there so that notes from other fields can be added. Nobody can say what box 17 means.

### Why the bias?

Without it, an exactly average income (0 after scaling) would give a token of 64 zeros, the same as an exactly average age. The bias keeps the identity of the field. The paper also tested the network without biases and concludes that they are needed (section 5.2).

## 3. Attention: the fields look at each other

In attention, each token collects information from the other tokens of the **same lead**. Leads never look at each other.

### Three roles: query, key and value

From each token, the network calculates three new lists with learned weights:

| List | Question it answers |
|---|---|
| **Query** | What am I looking for? |
| **Key** | What do I have to offer? |
| **Value** | What do I pass on if someone listens to me? |

The learned weights for this are shared by all tokens and all leads. That is why each token must carry its own identity.

### One calculation by hand

One token asks four tokens, itself included. All numbers are _made up_, with 2 numbers per list. Its query is `[1, 0.5]`.

| Token | Key | 1. Query × key | 2. Divided by √2 | 3. Attention weight | Value |
|---|---|---|---|---|---|
| itself | [0, 0] | 0 | 0 | 12% | [0, 0] |
| income | [2, 0] | 2 | 1.41 | 48% | [1, 0] |
| loan amount | [1, 1] | 1.5 | 1.06 | 34% | [0, 2] |
| education | [-1, 0] | -1 | -0.71 | 6% | [-1, 1] |

1. **Compare:** multiply query and key position by position and add up. For the income: `1 × 2 + 0.5 × 0 = 2`. A high score means a good match.
2. **Shrink:** divide by the square root of the list length, so that long lists do not give extreme scores.
3. **Turn into shares:** the function _softmax_ makes all scores positive and lets them add up to 100%. These are the **attention weights**.
4. **Mix:** add up the values, each multiplied by its weight. The result here is `[0.43, 0.74]`.

The learned weights are the same for every lead, but the tokens differ. So the attention weights are calculated anew for each lead, and the loan amount can listen closely to the income for one lead and hardly at all for another.

### Eight heads

One such calculation is a **head**. We use 8 side by side, each with its own learned weights. A query, key or value of 64 numbers is cut into 8 pieces of 8, one per head. Each head can pay attention to something else. The 8 results are joined to 64 numbers again and mixed by one more layer.

This is the reason for the only hard rule about the token size: **it must be divisible by the number of heads.**

### The rest of a block

A **block** is attention plus a small network:

| Piece | What it does | Why |
|---|---|---|
| Attention | Mixes information **between** tokens | Fields can take each other into account |
| Small network (feed-forward) | Processes **each token alone**, from 64 to 170 numbers, multiplied in pairs to 85, and back to 64 | Attention only mixes. This part can react to what was mixed, for example with thresholds |
| Adding instead of replacing (residual) | `new token = old token + change` | The original information is not lost, and training is easier |
| Normalization | Brings the numbers of a token to a similar size before each piece | Training is more stable. The first attention has none, because the paper found that better |
| Dropout | Switches off random parts during training: 20% in attention, 10% in the small network | Less memorizing |

### Why two blocks?

With one block, the extra token reads every field, but the fields have not exchanged anything before. With two, the fields first look at each other, and the extra token then reads tokens that already contain combinations such as "high loan for this income".

That was the idea. On our synthetic data, one block scored at least as well as two, so we cannot claim that the second one helps.

In the **last** block, only the extra token asks. The other tokens are still read, but they are not updated, because nobody would use them afterwards. The library does this to save time.

## 4. The extra token: one summary per lead

**The problem:** after the tokenizer, a lead consists of 25 lists, but we need one probability.

**The solution:** a 26th token that belongs to no field. The paper calls it **CLS**, for _classification_, a name taken from language models.

**Think of a meeting.** 25 experts each know one thing about the lead. The extra token is the note-taker:

1. **It starts with the same 64 learned numbers for every lead,** so it knows nothing about this lead yet.
2. **It listens to everyone,** but more closely to those who seem relevant. These are the attention weights from section 3.
3. **It adds what it heard to its notes,** once per block.
4. **At the end, only the notes are read.** They pass through a normalization, a simple cut (negative numbers become 0) and one last layer that gives a single number. That number is then turned into a probability.

### What it is not

**The extra token does not store which field was most important.** Two things are easy to mix up:

| | What it is |
|---|---|
| Attention weights | How much each field counts in the mix, such as 48% income |
| Extra token | The **result** of the mix: 64 numbers that summarize the lead |

**Can the attention weights explain the model?** Partly. The paper averages the weights of the extra token over all heads, blocks and leads, and gets a reasonable ranking of the fields (section 5.3). This describes the model as a whole, not why one lead got its probability. Step 9 of the roadmap uses Shapley values and LIME for that.

### How does it learn what to ask?

Its 64 starting numbers are learned like all other weights. If the notes lead to a poor prediction, training adjusts the starting numbers, the queries, the keys and the values, so that it listens better next time.

### Why not simply take the average of all tokens?

That works too and is called **average pooling**. It gives every field the same say, while the extra token can choose for each lead. The FT-Transformer paper does not compare the two.

The Mambular paper does, but for a different kind of network: there, the average was better than a CLS token on two of four datasets and no worse on the others. Mambular reads the fields one after the other instead of using attention, so this does not tell us which is better for the FT-Transformer.

## 5. PLE: letting a number bend

### The problem

The tokenizer from section 2 multiplies a number by fixed weights. Every additional euro therefore moves the token by the same amount in the same direction, whether the income rises from 0 to 1,000 EUR or from 7,000 to 8,000 EUR. The token moves along a **straight line**.

Reality often has bends. In our synthetic training data, leads without disposable income almost never convert (0.3%). The rate then climbs to about 4% at 500 to 1,000 EUR and slowly falls again to below 3%. Later layers can learn such a bend, but they have to build it themselves. In notebook 08, the FT-Transformer found the threshold at 0 EUR only partly.

### Step 1: encode the number in bins

**Piecewise linear encoding** cuts the range of a number into sections, called **bins**, and gives one value per bin:

- **1** if the number lies above the bin,
- **0** if it lies below,
- **a share** if it lies inside, such as 0.5 for halfway.

It is like filling a row of glasses: the next one only starts when the one before is full. With four _made-up_ bins:

| Income | 0 to 1,000 | 1,000 to 2,000 | 2,000 to 4,000 | 4,000 to 8,000 |
|---|---|---|---|---|
| 500 EUR | 0.5 | 0 | 0 | 0 |
| 1,500 EUR | 1 | 0.5 | 0 | 0 |
| 3,000 EUR | 1 | 1 | 0.5 | 0 |
| 4,500 EUR | 1 | 1 | 1 | 0.125 |

The share inside a bin is `(value - lower edge) / (upper edge - lower edge)`, for 3,000 EUR `(3000 - 2000) / (4000 - 2000) = 0.5`. Nothing is learned in this step, and no information is lost. In the code, value and edges are both scaled, which gives the same shares. Values outside all bins simply continue in the first or last bin, so they can go below 0 or above 1.

### Step 2: turn the bins into a token

Each bin has its **own learned list**. The token is the bias plus all lists, each multiplied by the value of its bin. Here with 4 numbers per token instead of 64 (_made up_), for 3,000 EUR:

| Part | Learned list | Times | Gives |
|---|---|---|---|
| Bias | | | [0.1, 0.3, 0.0, -0.5] |
| Bin 1 | [1.0, -0.5, 0.0, 0.2] | 1 | [1.0, -0.5, 0.0, 0.2] |
| Bin 2 | [0.4, 0.1, -0.3, 0.0] | 1 | [0.4, 0.1, -0.3, 0.0] |
| Bin 3 | [0.0, 0.6, 0.2, -0.4] | 0.5 | [0.0, 0.3, 0.1, -0.2] |
| Bin 4 | [0.0, 0.0, 0.1, 0.0] | 0 | [0, 0, 0, 0] |
| **Token** | | | **[1.5, 0.2, -0.2, -0.5]** |

Now follow only the first position of the token while the income rises:

| Income | 0 | 1,000 | 2,000 | 3,000 | 4,000 |
|---|---|---|---|---|---|
| First position | 0.1 | 1.1 | 1.5 | 1.5 | 1.5 |

It rises steeply, then slowly, then not at all. Without PLE, every step would have to be equally large. Inside a bin the line is straight, and it can bend at each edge. Hence the name: **piecewise linear**.

### Where it sits in the network

PLE changes only how the 13 real numbers become tokens. Everything after that stays the same:

```mermaid
flowchart LR
    subgraph without ["Without PLE"]
        A1["scaled income<br/>1 number"] --> B1["× 64 weights<br/>+ bias"] --> C1["token<br/>64 numbers"]
    end
    subgraph with ["With PLE"]
        A2["scaled income<br/>1 number"] --> P["bins<br/>up to 16 values"] --> B2["one learned list<br/>per bin, + bias"] --> C2["token<br/>64 numbers"]
    end
```

Yes/no and "was missing" columns have only two values, so there is nothing to bend. Categories already have a row per value.

**Why is step 2 needed for the transformer but not for the MLP?** The MLP gets all bins of all numbers as one long row, and its first layer gives each bin a weight. The FT-Transformer needs one token of 64 numbers per field, whatever the number of bins. Since attention does not know which position a token is in, each field again needs its own lists.

### Where the bin edges come from

| Method | How | Note |
|---|---|---|
| **Quantiles (ours)** | Each bin holds about the same number of training leads | Does not look at the target. Edges lie close together where there are many leads |
| Decision tree | A small tree per field splits where the conversion changes most | May place the edges better, but can overfit with only 867 converting training leads. The Mambular paper does it this way |

Equal edges are merged. Most leads have no open credit, for example, so that field gets fewer bins. With up to 16 bins, our 13 numbers have 147 bins in total. Four bins were too few in notebook 07: the edge at 0 EUR of disposable income disappeared. From 8 on, it was there.

### What to expect from it

- **The price:** each bin needs its own list. That makes 147 × 64 = 9,408 weights instead of 13 × 64 = 832, which adds about 12% to the 73,557 weights of the whole network. More weights leave more room to memorize.
- **In the paper that introduced PLE,** it often helps MLPs and transformers, but not on every dataset.
- **For our MLP (synthetic data),** the gain was not larger than chance, although the threshold at 0 EUR was found much better.
- **For our FT-Transformer:** open until step 6.

**To decide in step 6:** the library [`rtdl_num_embeddings`](https://github.com/yandex-research/rtdl-num-embeddings) offers both steps in one module, `PiecewiseLinearEmbeddings`, in two versions. A is the one described above, from the paper. B, which the library recommends, starts as the plain tokenizer from section 2 and learns the bends as a correction on top.

## 6. Questions that come up again

**Is there a rule for the number 64?**
No, it is a setting. The only hard rule is that it can be divided by the 8 heads. The paper uses 192 with three blocks, and the library suggests 128 for two. We took 64 because few leads converted and more weights mean more room to memorize. With 32, the score was about the same.

**What about 48?**
48 is the default number of **bins** in the PLE library. It has nothing to do with the token size, and we use up to 16 bins instead.

**Number of bins or token size?**
The bins describe how finely one number is cut, 16 at most. The token size is the length of every token, always 64. Step 2 of PLE translates from one to the other.

**Is a learned weight the same as an attention weight?**
No. Learned weights are fixed after training and the same for all leads. Attention weights are calculated from the tokens, anew for each lead.

**Does the order of the fields matter?**
No. Attention treats the tokens as a set. In the code the extra token comes first, but it could stand anywhere.

**Why is it so slow?**
In block 1, each of the 26 tokens looks at all 26, which gives 676 attention weights per head and lead. Twice as many fields would mean about four times as many.

**How does it differ from the MLP?**
The MLP puts all fields into one long row and mixes them with the same weights for every lead. The FT-Transformer keeps the fields apart and decides for each lead which ones to combine.

**Is it better?**
On our synthetic data, it beats the plain MLP and is level with gradient boosting, with far more computing time. The paper also finds no model that is always best.

## 7. Our settings and the papers

| | Ours | Paper's default | Where it is set |
|---|---|---|---|
| Token size | 64 | 192 | `token_size` |
| Blocks | 2 | 3 | `n_blocks` |
| Heads | 8 | 8 | `n_heads` |
| Dropout: attention / small network | 20% / 10% | 20% / 10% | `attention_dropout`, `dropout` |
| Learning rate | 0.001 | 0.0001 | `train_network` |

Our class `FTTransformer` in [`networks.py`](../notebooks/networks.py) sets these values. The network itself comes from the library [`rtdl_revisiting_models`](https://github.com/yandex-research/rtdl-revisiting-models), written by the authors of the paper.

Where the 73,557 weights are:

| Part | Weights |
|---|---|
| Tokenizer, 20 number columns (64 weights + 64 biases each) | 2,560 |
| Tokenizer, 5 categories (57 rows + 5 biases, 64 each) | 3,968 |
| Extra token | 64 |
| Block 1 | 33,322 |
| Block 2 | 33,450 |
| Last layer with its normalization | 193 |

**Which paper explains what:**

| Paper | Use it for |
|---|---|
| [Revisiting Deep Learning Models for Tabular Data](https://arxiv.org/abs/2106.11959) (Gorishniy et al., 2021) | The FT-Transformer. Section 3.3 and figures 1 and 2: tokenizer, blocks, extra token. Section 5.2: biases. Section 5.3: attention weights as importance. Appendix E: formulas and default settings |
| [On Embeddings for Numerical Features in Tabular Deep Learning](https://arxiv.org/abs/2203.05556) (Gorishniy et al., 2022) | The **original source of PLE**. Section 3.2: the encoding, both ways to find the bins, and the step to a token |
| [Mambular](https://arxiv.org/abs/2408.06291) (Thielmann et al., 2024) | A different network that **uses** PLE, also for the FT-Transformer it compares itself with. Section 2 gives a short version of PLE |

**Careful when citing PLE from the Mambular paper:** it calls the method "Periodic Linear Encodings", and the lower part of the fraction in its equation 1 reads `b(t-2) - b(t-1)`. The original has `b(t) - b(t-1)`, the width of the bin, which is also what our library calculates. Cite the 2022 paper instead.
