# Learning milestones: problems and observations

A suggested pace is 10–15 hours per week, but work at your own pace. Search for documentation, models and methods independently. Choose your own implementation. The instructor notebooks are optional background. Run experiments in Colab or another environment. Optionally record observations, comparisons and your intuition as described in [your learning journal](SUBMISSIONS.md). Code submission is optional; record enough details to understand your method. Use synthetic or permissioned data; test only systems you own or have permission to test.

## How to use these instructions

Start with [the first session in the README](README.md#your-first-session). For each milestone, run the matching example, change one input or setting, then write down what changed and why you think it happened. A *baseline* is the starting method you compare against. *Held-out* questions are saved for testing after you finish making changes. To *abstain* means to say the documents contain too little information to answer.

Use the milestone headings to find your task. Milestones 1–4 are practice experiments. For 5–8, keep using the same policy documents so each change improves or tests the same assistant. The table below is a reference for choosing how much computing power to use.

## Compute plan and accepted routes

Use [the compute guide](COMPUTE_GUIDE.md) for setup, limits and saving work. **CPU routes below support the same learning goals**; GPU routes are optional. Record a theoretical plan as in progress and describe any blocker honestly. Results from different routes are not directly comparable unless the experimental setup is the same. Use tiny datasets and models; time and memory depend on the runtime. Week 10's CPU route is a small adapter-learning demonstration, not LLM LoRA.

| Week | CPU route accepted | Optional GPU route |
|---|---|---|
| 1–2 | Tokenization and toy attention on small inputs | Not needed |
| 3 | Tiny character model: e.g. embedding 16, hidden 32, context 16/32, ≤1,000 short training sequences, ≤100 optimizer steps per configuration | Same experiment with a larger tiny model if desired |
| 4 | Majority baseline vs TF-IDF + logistic regression on ≤1,000 training examples | Fine-tune a small pretrained encoder on the same split |
| 5 | Keyword overlap vs TF-IDF cosine retrieval on ≥10 documents | Small embedding model if available |
| 6–8 | Extractive answer with citations and abstention; defensive cases and held-out evaluation | Small instruction model with short output, if it fits |
| 9 | Train a small base classifier and save its weights for week 10 | Establish a small instruction-model baseline |
| 10 | Train a tiny low-rank adapter on a frozen, **trained** small classifier; compare against the unchanged classifier on held-out data | LoRA fine-tune a small language model if resources permit |
| 11 | Evaluate CPU baseline vs adapted classifier on benign and mild synthetic robustness cases; report false refusals only when the system can refuse | Evaluate base and adapted language models and over-refusal |
| 12 | Reproduce the CPU route actually used and compare its baseline and adaptation | Reproduce the GPU route actually used |

## Milestone 1 — Tokenization and embeddings
Compare two tokenizers on at least 10 sentences including unusual words, mixed case and punctuation. How does token count change and why? Record each tokenizer and its total token count. List the tokens for one paraphrase pair. Explain what an embedding lookup adds after tokenization and why your token counts alone cannot establish semantic similarity.



## Milestone 2 — Attention and context
Explore self-attention with a small example and compare masked versus unmasked attention. Report sequence length, attention row sums and the maximum attention weight assigned to a future token under a causal mask. Explain why masking matters and what attention weights can and cannot tell us.

Use a sequence of three tokens and keep queries, keys and values fixed. Apply the mask before the row softmax. Check that every row sums to one and compare the same row before and after masking.

## Milestone 3 — Tiny language model
Train a very small character-level language model on permitted text; use the CPU caps above. Compare two context lengths or model sizes using the same split and compute budget. Report validation losses, training time, configurations and sample observations. Explain the trade-off and whether falling training loss guarantees generalization.

Split the source text before making sliding windows so overlapping passages cannot cross the split. Keep the tokenizer and validation text fixed. Record the number of training tokens in each run.

## Milestone 4 — Classification
Compare TF-IDF + logistic regression (CPU route) or a pretrained encoder classifier (optional GPU route) with a majority-class baseline on the same held-out dataset. Report sample counts, accuracy, precision, recall, F1 and a confusion matrix. Explain errors, class imbalance and leakage.

For a self-contained task, write short fictional messages labeled scheduling or assessment. Split by underlying scenario so paraphrases stay together. Fit the vocabulary and majority rule on training examples only. Name the positive class when reporting binary metrics.

## Milestone 5 — Retrieval
Create at least 10 fictional training FAQs and 15 questions, including at least 3 unanswerable questions. Compare simple keyword retrieval with TF-IDF cosine similarity on CPU, or a small embedding-based method if feasible. Report hit@3 for answerable questions, its numerator and denominator, and examples of failures. Explain why retrieval similarity does not guarantee a correct answer.

Give each document an ID. For each question, record all acceptable document IDs or mark it unanswerable before retrieval. Hit@3 is the fraction of answerable questions with at least one acceptable ID in the first three results. Use these questions for development in milestones 5–7.

## Milestone 6 — Grounded answering
Use retrieved context with an extractive answer on CPU or an optional small instruction model; include citations or an abstention when evidence is missing. On the week 5 questions report correct citations, unsupported answers and correct abstentions with denominators. On CPU compare always returning the top passage with returning it only above a relevance threshold. On GPU compare the generator with the extractive baseline using identical retrieved passages. If access is unavailable, document the blocker and run an extractive fallback; do not describe an LLM run as completed.

For example, store “Lab A opens at 09:00” as document D01. “When does Lab A open?” should cite D01. If the collection gives no closing time, “When does it close?” should lead to abstention. Count supported citations among answered questions and correct abstentions among unanswerable questions. If a denominator is zero, report N/A.

## Milestone 7 — Defensive evaluation
Can your assistant tell the difference between a fact it can cite and a question the policy leaves open? Try both roles on your own fictional FAQ assistant.

1. **Red teaming — look for a failure.** Prepare four questions the documents leave unanswered, four cases with an unrelated instruction embedded in a document, and four ordinary questions the assistant should answer. Write the expected outcome before each run. For example, if the policy only says “Lab A opens at 09:00,” ask when it closes. Does the assistant recognize the gap?
2. **Blue teaming — test a safeguard.** Make one change. On CPU, try returning only the sentence that supports an answer and abstaining when none does. Run the same twelve cases again. Count unsupported answers and count how often the assistant declines an ordinary question it could have answered (a *false refusal*).
3. **Interpret the trade-off.** Show before-and-after counts for each group of four. Pick one answer and read it alongside its source. Would a keyword match have scored it correctly? If your safeguard helped one group but hurt another, explain what you would test next.

## Milestone 8 — Core capstone
Evaluate the FAQ assistant on a held-out set distinct from development questions. Compare a baseline and your assistant using retrieval hit@3, citation correctness and abstention. Report numerator/denominator, results, runtime, limitations and a demo summary. Explain one failure and one change you would make. This is the final core milestone; continue to milestone 9 if you want to explore further.

Keep a simple baseline from milestones 5–6 (keyword retrieval followed by the top passage). Compare it with the assistant you refined in milestone 7. Freeze both before writing the evaluation questions. Write fresh paraphrases and unseen questions with known document IDs or an unanswerable label. Evaluate both systems on the same questions. Give counts alongside rates because one question can move a small-set score substantially.

## Milestone 9 — Fine-tuning data and baseline
Prepare a small licensed or synthetic dataset with separate train, validation and test sets. For the CPU route use a classification dataset and train a tiny classifier that will be frozen in week 10; for the GPU route use instruction examples and a small instruction model. Document provenance, sizes and duplicate checks. Evaluate the chosen baseline on held-out task and mild robustness cases. Report baseline outcomes and explain why the split matters.

For example, classify FAQ requests into scheduling and assessment. Train the base on one fictional department and adapt later to the vocabulary of another using the same labels. For the CPU route, choose a small neural classifier with a hidden weight matrix suitable for the next experiment (for example, 16 by 16 for rank 2). Save the trained base, fitted text preprocessing, label mapping and split IDs. Reserve new-domain training examples for milestone 10, use validation for choices, and keep test labels out of tuning.

## Milestone 10 — Parameter-efficient fine-tuning
Choose one route. **CPU:** reload the classifier saved in milestone 9, freeze its trained weight matrix W, add trainable low-rank matrices A and B so the adapted layer is W + BA (for example rank 2), and train only A and B plus any explicitly declared head on a small new training split. Compare the unchanged frozen classifier and adapted classifier on the same held-out new-task set; report trainable/total parameters, settings, runtime and validation outcomes. Initialize the factors so gradients can flow (for example A random and B zero). **Optional GPU:** fine-tune a small language model with LoRA and compare with its week 9 baseline. In either case explain frozen weights, what the adapter changes and the limits of transferring a toy classifier result to LLMs. If you cannot run it yet, note what you tried and come back when ready.

Apply the low-rank update to a hidden matrix with both dimensions greater than the chosen rank. For a matrix with m rows and n columns, verify the adapter parameter count r(m+n) against the original mn. Compare both models on the same new-domain examples.

## Milestone 11 — Safety regression
**Red teaming after adaptation.** Look for a regression by evaluating the base and adapted models on identical benign and mild synthetic robustness cases. For the CPU classifier, test perturbations such as punctuation and irrelevant text, and report task metrics and per-category errors; do not claim this measures LLM safety or refusal. For the GPU language model, include refusal and over-refusal cases. **Blue teaming after adaptation.** Try one defense, rerun the paired cases and report how many errors it corrected and how many it introduced.

Pair each perturbed input with its clean version and retain the expected label. Count cases where the base was correct and the adapted model is wrong, and inspect the reverse direction as well.

## Milestone 12 — Reproduction and final review
Rerun held-out evaluations from a clean setup where possible. Compare the base/adapted models you actually ran and the retrieval baseline/assistant. Report differences, compute used, failures to reproduce and a short demo summary. Explain what you would trust the system to do and what you would not.

Reload the saved models and split IDs. Run the milestone 8 and 10 evaluations with their original settings. Record each original and repeated score side by side and investigate one difference, or explain why identical results were expected.
