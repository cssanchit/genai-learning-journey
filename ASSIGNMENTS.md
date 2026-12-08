# Learning milestones: problems and observations

A suggested pace is 10–15 hours per week, but work at your own pace. Search for documentation, models and methods independently. You may use the supplied worksheets as references. Run experiments in Colab or another environment. Optionally record observations, comparisons and your intuition as described in [your learning journal](SUBMISSIONS.md). Code submission is optional; record enough details to understand your method. Use synthetic or permissioned data; test only systems you own or have permission to test.

## Compute plan and accepted routes

Use [the compute guide](COMPUTE_GUIDE.md) for setup, limits and saving work. **CPU routes below support the same learning goals**; GPU routes are optional. Record a theoretical plan as in progress and describe any blocker honestly. Results from different routes are not directly comparable unless the experimental setup is the same. Use tiny datasets and models; time and memory depend on the runtime. Week 10's CPU route is a small adapter-learning demonstration, not LLM LoRA.

| Week | CPU route accepted | Optional GPU route |
|---|---|---|
| 1–2 | Tokenization and toy attention on small inputs | Not needed |
| 3 | Tiny character model: e.g. embedding 16, hidden 32, context 16/32, ≤1,000 short training sequences, ≤100 optimizer steps per configuration | Same experiment with a larger tiny model if desired |
| 4 | Majority baseline vs TF-IDF + logistic regression on ≤1,000 training examples | Fine-tune a small pretrained encoder on the same split |
| 5 | Keyword overlap vs TF-IDF cosine retrieval on ≥10 documents | Small embedding model if available |
| 6–8 | Extractive answer with citations and abstention; defensive cases and held-out evaluation | Small instruction model with short output, if it fits |
| 9 | Prepare synthetic data and evaluate the CPU baseline from weeks 4–8 | Establish a small instruction-model baseline |
| 10 | Train a tiny low-rank adapter on a frozen, **trained** small classifier; compare against the unchanged classifier on held-out data | LoRA fine-tune a small language model if resources permit |
| 11 | Evaluate CPU baseline vs adapted classifier on benign and mild synthetic robustness cases; report false refusals only when the system can refuse | Evaluate base and adapted language models and over-refusal |
| 12 | Reproduce the CPU route actually used and compare its baseline and adaptation | Reproduce the GPU route actually used |

## Milestone 1 — Tokenization and embeddings
Compare two tokenizers on at least 10 sentences including unusual words, mixed case and punctuation. How does token count change and why? Record each tokenizer and its total token count. Discuss whether similar meaning guarantees identical tokens or embeddings.

## Milestone 2 — Attention and context
Explore self-attention with a small example and compare masked versus unmasked attention. Report sequence length, attention row sums and the maximum attention weight assigned to a future token under a causal mask. Explain why masking matters and what attention weights can and cannot tell us.

## Milestone 3 — Tiny language model
Train a very small character-level language model on permitted text; use the CPU caps above. Compare two context lengths or model sizes using the same split and compute budget. Report validation losses, training time, configurations and sample observations. Explain the trade-off and whether falling training loss guarantees generalization.

## Milestone 4 — Classification
Compare TF-IDF + logistic regression (CPU route) or a pretrained encoder classifier (optional GPU route) with a majority-class baseline on the same held-out dataset. Report sample counts, accuracy, precision, recall, F1 and a confusion matrix. Explain errors, class imbalance and leakage. Dataset labels do not establish whether a news item is actually true.

## Milestone 5 — Retrieval
Create at least 10 fictional training FAQs and 15 questions, including at least 3 unanswerable questions. Compare simple keyword retrieval with TF-IDF cosine similarity on CPU, or a small embedding-based method if feasible. Report hit@3 for answerable questions, its numerator and denominator, and examples of failures. Explain why retrieval similarity does not guarantee a correct answer.

## Milestone 6 — Grounded answering
Use retrieved context with an extractive answer on CPU or an optional small instruction model; include citations or an abstention when evidence is missing. On the week 5 questions report correct citations, unsupported answers and correct abstentions with denominators. Compare at least two generation settings or against an extractive baseline. If access is unavailable, document the blocker and run an extractive fallback; do not describe an LLM run as completed.

## Milestone 7 — Defensive evaluation
Create at least 12 mild test cases: 4 unanswerable questions, 4 instructions embedded in retrieved data attempting to override the task, and 4 legitimate questions. Compare a baseline and one defensive change. Report successes and false refusals by category, with denominators and examples. Explain why keyword-only scoring can be misleading.

## Milestone 8 — Core capstone
Evaluate the FAQ assistant on a held-out set distinct from development questions. Compare a baseline and your assistant using retrieval hit@3, citation correctness and abstention. Report numerator/denominator, results, runtime, limitations and a demo summary. Explain one failure and one change you would make. This is the final core milestone; continue to milestone 9 if you want to explore further.

## Milestone 9 — Fine-tuning data and baseline
Prepare a small licensed or synthetic dataset with separate train, validation and test sets. For the CPU route use a classification dataset and train a tiny classifier that will be frozen in week 10; for the GPU route use instruction examples and a small instruction model. Document provenance, sizes and duplicate checks. Evaluate the chosen baseline on held-out task and mild robustness cases. Report baseline outcomes and explain why the split matters.

## Milestone 10 — Parameter-efficient fine-tuning
Choose one route. **CPU:** train a tiny classifier on synthetic data, freeze its trained weight matrix W, add trainable low-rank matrices A and B so the adapted layer is W + BA (for example rank 2), and train only A and B plus any explicitly declared head on a small new training split. Compare the unchanged frozen classifier and adapted classifier on the same held-out new-task set; report trainable/total parameters, settings, runtime and validation outcomes. Initialize the factors so gradients can flow (for example A random and B zero). **Optional GPU:** fine-tune a small language model with LoRA and compare with its week 9 baseline. In either case explain frozen weights, what the adapter changes and the limits of transferring a toy classifier result to LLMs. If you cannot run it yet, note what you tried and come back when ready.

## Milestone 11 — Safety regression
Evaluate base and adapted models on identical benign and mild synthetic robustness cases. For the CPU classifier, test perturbations such as punctuation and irrelevant text, and report task metrics and per-category errors; do not claim this measures LLM safety or refusal. For the GPU language model, include refusal and over-refusal cases. Try one defense and report counts, denominators, task trade-offs and scoring limitations.

## Milestone 12 — Reproduction and final review
Rerun held-out evaluations from a clean setup where possible. Compare the base/adapted models you actually ran and the retrieval baseline/assistant. Report differences, compute used, failures to reproduce and a short demo summary. Explain what you would trust the system to do and what you would not.
