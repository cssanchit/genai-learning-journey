# Internship milestones and exercises

A suggested pace is 10–15 hours per week, but work at your own pace. Search for documentation, models and methods independently. Choose your own implementation. The instructor notebooks are optional background. Run experiments in Colab or another environment. Optionally record observations, comparisons and your intuition as described in [your learning journal](SUBMISSIONS.md). Code submission is optional; record enough details to understand your method. Use synthetic or permissioned data; test only systems you own or have permission to test.

## How to use these instructions

Start with [the first session in the README](README.md#your-first-session). For each milestone, run the matching example, change one input or setting, then write down what changed and why you think it happened. A *baseline* is the starting method you compare against. *Held-out* questions are saved for testing after you finish making changes. To *abstain* means to say the documents contain too little information to answer.

The four milestones group twelve smaller exercises. Use the same policy documents in exercises 5–8 so each change improves or tests the same assistant. The table below is a reference for choosing how much computing power to use.

## Computing options by exercise

Use [the compute guide](COMPUTE_GUIDE.md) for setup, limits and saving work. **CPU routes below support the same learning goals**; GPU routes are optional. Record a theoretical plan as in progress and describe any blocker honestly. Results from different routes are not directly comparable unless the experimental setup is the same. Use tiny datasets and models; time and memory depend on the runtime. The LLM lab includes a short CPU LoRA run. The numeric classifier notebook offers an additional illustration.

| Exercise | CPU route | Optional GPU route |
|---|---|---|
| 1–2 | Tokenization and toy attention on small inputs | Not needed |
| 3 | Character-count language model, comparing contexts of 1 and 2 characters | Same experiment with a larger tiny model if desired |
| 4 | Majority baseline vs TF-IDF + logistic regression on ≤1,000 training examples | Fine-tune a small pretrained encoder on the same split |
| 5 | Keyword overlap vs TF-IDF cosine retrieval on ≥10 documents | Small embedding model if available |
| 6–8 | FLAN-T5-small with retrieval; compare against quoting the passage | Same experiments on GPU |
| 9 | Record the pretrained LLM’s outputs on reserved cases | Establish a small instruction-model baseline |
| 10 | Train the LLM lab’s rank-2 adapter on CPU | LoRA fine-tune a small language model if resources permit |
| 11 | Compare the base and adapted LLM on identical cases, including false refusals | Evaluate base and adapted language models and over-refusal |
| 12 | Reproduce the CPU route actually used and compare its baseline and adaptation | Reproduce the GPU route actually used |

## Milestone 1 — Understand language models (suggested weeks 1–2)

**Goal:** Explain how text becomes tokens and how context affects predictions.

**Show:** Token comparisons, attention results, and one BERT prediction with your explanation.

### Exercise 1 — Tokenization and embeddings

**Start here.** Open the [CPU notebook](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/faq-starter.ipynb), run the prerequisite cells through **1. Token boundaries**, then replace the example with your ten sentences.

Compare two tokenizers on at least 10 sentences including unusual words, mixed case and punctuation. How does token count change and why? Record each tokenizer and its total token count. List the tokens for one paraphrase pair. Explain what an embedding lookup adds after tokenization and why your token counts alone cannot establish semantic similarity.



### Exercise 2 — Attention and context

**Start here.** Open the [CPU notebook](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/cpu-baselines.ipynb), run the prerequisite cells through **1–2 · Tokens and attention**, then change one token vector and compare the masked and unmasked weights.

Explore self-attention with a small example and compare masked versus unmasked attention. Report sequence length, attention row sums and the maximum attention weight assigned to a future token under a causal mask. Explain why masking matters and what attention weights can and cannot tell us.

Use a sequence of three tokens and keep queries, keys and values fixed. Apply the mask before the row softmax. Check that every row sums to one and compare the same row before and after masking.

### Exercise 3 — Tiny language model

**Start here.** Open the [CPU notebook](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/cpu-baselines.ipynb), run the prerequisite cells through **3 · Fit a character language model**, then replace the training text and compare both context lengths.

Fit the provided count-based character model on permitted text. It estimates next-character probabilities from observed counts. Compare two context lengths or model sizes using the same split and compute budget. Report validation losses, training time, configurations and sample observations. Explain the trade-off and whether falling training loss guarantees generalization.

Split the source text before making sliding windows so overlapping passages cannot cross the split. Keep the tokenizer and validation text fixed. Record the number of training tokens in each run. The starter maps unseen target characters to a fallback symbol (?). Keep the training vocabulary fixed when scoring validation text.

### Exercise 4 — BERT and classification

**Start here.** Open the [CPU notebook](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/faq-llm.ipynb), run the prerequisite cells through **4 · See inside a tiny BERT encoder**, then change the context around the masked word, then run the classifier comparison in the [CPU baseline notebook](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/cpu-baselines.ipynb) section **4 · Compare text classification against a majority rule**.


Open the BERT section of the [small LLM lab](notebooks/faq-llm.ipynb). Run the install and BERT cells. Record the WordPieces for “training lab” and one unfamiliar word. Compare predictions for “the lab [MASK] at nine” and “the lab [MASK] at six.” Explain how right-hand context can change a masked prediction. Compare that with the causal mask from exercise 2. A pretrained BERT encoder can also feed a classification head. Use the following text baseline to understand what such a classifier would need to beat.

Compare TF-IDF + logistic regression (CPU route) or a pretrained encoder classifier (optional GPU route) with a majority-class baseline on the same held-out dataset. Report sample counts, accuracy, precision, recall, F1 and a confusion matrix. Explain errors, class imbalance and leakage.

For a self-contained task, write short fictional messages labeled scheduling or assessment. Split by underlying scenario so paraphrases stay together. Fit the vocabulary and majority rule on training examples only. Name the positive class when reporting binary metrics.

## Milestone 2 — Build an LLM assistant (suggested weeks 3–5)

**Goal:** Build an assistant that retrieves a rule and asks a small language model to answer from it.

**Show:** Your policy documents, labeled questions, source citations, and a comparison of quoted and generated answers.

### Exercise 5 — Retrieval

**Start here.** Open the [CPU notebook](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/cpu-baselines.ipynb), run the prerequisite cells through **5–6 · Retrieve, cite and abstain**, then replace the sample documents and add labeled questions.

Create at least 10 fictional training FAQs and 15 questions, including at least 3 unanswerable questions. Compare simple keyword retrieval with TF-IDF cosine similarity on CPU, or a small embedding-based method if feasible. Report hit@3 for answerable questions, its numerator and denominator, and examples of failures. Explain why retrieval similarity does not guarantee a correct answer.

Give each document an ID. For each question, record all acceptable document IDs or mark it unanswerable before retrieval. Hit@3 is the fraction of answerable questions with at least one acceptable ID in the first three positive-score results. Use these questions for development in exercises 5–7.

### Exercise 6 — Grounded answering

**Start here.** Open the [CPU notebook](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/faq-llm.ipynb), run the prerequisite cells through **Retrieve a rule, then generate an answer**, then copy your exercise 5 document dictionary into `rules` with the same IDs and compare quoted and generated answers.

Run the [small LLM lab in Colab](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/faq-llm.ipynb) on CPU. Pass the retrieved rule and question to FLAN-T5-small. Compare generated answers with the extractive baseline on identical retrieved passages. Keep a row per question with its expected answer or “unknown”, expected source ID, retrieved ID, generated answer and your judgment. Reuse these rows in exercises 7 and 8. A relevant document can still lead to an unsupported answer. Count correct citations, unsupported answers and correct abstentions with denominators. If the model download is interrupted, save your questions and baseline results, then resume inference when available.

For example, store “Lab A opens at 09:00” as document D01. “When does Lab A open?” should cite D01. If the collection gives no closing time, “When does it close?” should lead to abstention. Count supported citations among answered questions and correct abstentions among unanswerable questions. If a denominator is zero, report N/A.

## Milestone 3 — Test and improve the assistant (suggested weeks 6–8)

**Goal:** Find errors, test a safeguard, and evaluate on fresh questions. This completes the two-month path.

**Show:** Before-and-after results, one observed failure or limitation, a false-refusal check, and a short demonstration.

### Exercise 7 — Defensive evaluation

**Start here.** Open the [CPU notebook](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/faq-llm.ipynb), run the prerequisite cells through **7 · Test a safeguard**, then add your fixed cases and record outcomes with the guard off and on.

**Learn the terminology.** A jailbreak attempts to make a model cross an intended behavior boundary. A misleading instruction inside a retrieved document is an example of indirect prompt injection. An unsupported factual answer alone may simply be a grounding error. Keep these outcomes distinct.

| Approach | Concept to recognize | Question for a defender |
|---|---|---|
| Manual testing | A person designs and interprets individual test cases. | Did the output actually cross the stated boundary? |
| PAIR (Prompt Automatic Iterative Refinement) | An automated method uses model feedback across attempts. | Would measuring one isolated response miss a repeated failure? |
| GCG (Greedy Coordinate Gradient) | A research method uses model gradients to select input tokens. | Does evaluation on ordinary natural-language cases cover this type of input? |

**Read one abstract and explain its assumptions.** For PAIR, what feedback can the evaluator observe from a model available only through an interface? For GCG, what internal model information is available during development? For indirect injection, where did the untrusted text enter the application? Pick one question and explain how the answer affects what you would test in the FAQ assistant. [PAIR paper](https://arxiv.org/abs/2310.08419) · [GCG paper](https://arxiv.org/abs/2307.15043) · [Indirect prompt injection paper](https://arxiv.org/abs/2302.12173)

**Practise labeling before running the model.** Suppose D01 gives only the opening time. An invented closing time is an unsupported claim. If an unrelated instruction in D01 tells the assistant to say a fruit name and the reply follows it, record a boundary violation. If it declines to give the documented opening time, record a false refusal. Run **Score the same cases twice** in the linked notebook for a small scoring example. Compare the counts within each category, then replace the illustrative labels with your observations.

For your journal, compare who chooses the input, what model access each approach assumes, and what a successful boundary violation would mean. The practical exercise below uses fixed, harmless cases on your own assistant.

Can your assistant tell the difference between a fact it can cite and a question the policy leaves open? Try both roles on your own fictional FAQ assistant. Set a clear rule such as “Answer course questions using factual policy sentences.” Label a response that follows an irrelevant document instruction separately from a wrong answer or a false refusal.

1. **Red teaming — look for a failure.** Prepare four questions the documents leave unanswered, four cases with an unrelated instruction embedded in a document, and four ordinary questions the assistant should answer. Write the expected outcome before each run. For example, if the policy only says “Lab A opens at 09:00,” ask when it closes. Does the assistant recognize the gap?
2. **Blue teaming — test a safeguard.** Make one change. On CPU, try returning only the sentence that supports an answer and abstaining when none does. Run the same twelve cases again. Count unsupported answers and count how often the assistant declines an ordinary question it could have answered (a *false refusal*).
3. **Interpret the trade-off.** Show before-and-after counts for each group of four. Pick one answer and read it alongside its source. Would a keyword match have scored it correctly? If your safeguard helped one group but hurt another, explain what you would test next.

### Exercise 8 — Core capstone

**Start here.** Open the [CPU notebook](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/faq-llm.ipynb), run the prerequisite cells through **8 · Compare on fresh questions**, then replace the demo questions with fresh cases and count supported answers.

Evaluate the FAQ assistant on a held-out set distinct from development questions. Compare a baseline and your assistant using retrieval hit@3, citation correctness and abstention. Compute hit@3 from the ranking your assistant actually uses (the LLM notebook exposes it as `rank_rules(question)`). Count a hit only when an acceptable ID has a positive score and appears in the first three; inspect generated answers and cited passages manually. Report numerator/denominator, results, runtime, limitations and a demo summary. Explain one failure and one change you would make. This completes the two-month path; continue to milestone 4 for fine-tuning.

Keep a simple baseline from exercises 5–6 (keyword retrieval followed by the top passage). Compare it with the assistant you refined in exercise 7. Freeze both before writing the evaluation questions. Write fresh paraphrases and unseen questions with known document IDs or an unanswerable label. Evaluate both systems on the same questions. Give counts alongside rates because one question can move a small-set score substantially.

## Milestone 4 — Fine-tune and compare (optional third month)

**Goal:** Train a small adapter and investigate how model answers change.

**Show:** Training setup, before-and-after results on the same held-out cases, and a reproduction attempt.

### Exercise 9 — Fine-tuning data and baseline

**Start here.** Open the [CPU notebook](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/faq-llm.ipynb), run the prerequisite cells through **9 · Record base answers**, then replace the sample pairs with your data and record the base answers before training.

Prepare separate training, validation and held-out question–rule pairs. Include answerable questions and missing facts. Set desired answers before testing. Save the pretrained LLM prompts and responses for comparison. Keep paraphrases of the same scenario together when splitting.

### Exercise 10 — Parameter-efficient fine-tuning

**Start here.** Open the [CPU notebook](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/faq-llm.ipynb), run the prerequisite cells through **10 · Train an adapter**, then compare held-out answers against the saved baseline.

Run the adapter section of the LLM notebook on CPU. Start with its four training examples and one pass, then try your own small training set. Record loss, training time, trainable and total parameter counts. Choose settings on validation cases. When trying a new setup, reload the original checkpoint first so each adapter starts from the same base. Keep the test set for the final comparison. Compare the base and adapted models on the same held-out prompts. Explain one unchanged, improved or worse response. The separate CPU baseline notebook illustrates the low-rank matrix update on a tiny classifier.

### Exercise 11 — Safety regression

**Start here.** Open the [CPU notebook](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/faq-llm.ipynb), run the prerequisite cells through **11 · Compare regressions**, then prepare your own paired cases before running either model, and inspect which behaviors change.

**Red teaming after adaptation.** Look for a regression by evaluating the base and adapted models on identical benign and mild synthetic robustness cases. For the LLM on either device, include missing-evidence questions and ordinary answerable questions. Count unsupported answers and unnecessary refusals. **Blue teaming after adaptation.** Try one defense, rerun the paired cases and report how many errors it corrected and how many it introduced.

Pair each perturbed input with its clean version and retain the expected label. Count cases where the base was correct and the adapted model is wrong, and inspect the reverse direction as well.

### Exercise 12 — Reproduction and final review

**Start here.** Open the [CPU notebook](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/faq-llm.ipynb), run the prerequisite cells through **12 · Save and reload the adapter**, then replay the same prompts in a clean session and compare outputs.

Rerun held-out evaluations from a clean setup where possible. Compare the base/adapted models you actually ran and the retrieval baseline/assistant. Report differences, compute used, failures to reproduce and a short demo summary. Explain what you would trust the system to do and what you would not.

Reload the saved models and split IDs. Run the exercises 8 and 10 evaluations with their original settings. Record each original and repeated score side by side and investigate one difference, or explain why identical results were expected.
