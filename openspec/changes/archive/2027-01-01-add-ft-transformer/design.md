# Design

## Context

See proposal.md. `notebooks/networks.py` holds the MLP, the preparation of the inputs and the training loop of steps 3 and 4.

## Goals / Non-Goals

**Goals:** isolate the effect of the network design; inputs and training stay as in step 3.

**Non-Goals:** the best possible FT-Transformer.

## Decisions

- **`rtdl_revisiting_models`** provides the network. It is written by the authors of the paper, like the package for the encoding. Alternative: our own attention layers from PyTorch parts, which would be more code to test and explain.
- **Same inputs as the plain MLP:** 20 number and yes/no columns and 5 categories. Each becomes one token.
- **Size fixed before the run:** 2 blocks, 64 numbers per token, 8 attention heads, 20% attention dropout and 10% dropout. Two blocks match the two layers of the MLP. The library's default for two blocks is twice as wide (128), which is slower and leaves more room to memorize with only 867 converting leads.
- **Same training as the MLP:** Adam, learning rate 0.001, batches of 256, early stopping after 10 epochs, seeds 0 to 2. Alternative: the paper's default optimizer settings (AdamW, learning rate 0.0001). That would change two things at once; the learning rate belongs to step 7.
- **Unknown category values get zeros,** as in the MLP. The library has no such rule, so the row is set to 0 once and never trained.
- **The criterion is set before the run:** the FT-Transformer is better if the lowest of its three seeds is above the highest seed of the plain MLP.
- **Other sizes are shown, not chosen from:** 1 and 3 blocks and 32 numbers per token. The network with the size fixed above is the one that is compared, whatever this table says.
- **Time is measured in the training loop,** one network at a time. The other sizes are trained side by side to save time, so their times are not reported.

## Risks / Trade-offs

- [A learning rate that suits the MLP may not suit a transformer] → stated as a limitation, tuned in step 7.
- [Training takes minutes instead of seconds] → a small network, and the notebook states its running time.
- [Changing the shared code could change notebooks 06 and 07] → their scores are compared before and after.
