# Internship milestones and exercises

Search for documentation, models and methods independently. Choose your own implementation. The instructor notebooks are optional background. Run experiments in Colab or another environment. Optionally record observations, comparisons and your intuition as described in [your learning journal](SUBMISSIONS.md). Code submission is optional; record enough details to understand your method. Use synthetic or permissioned data; test only systems you own or have permission to test.

**If Python is new to you:** In each notebook, run the example as supplied first. Make a small prediction, edit one input, and compare the two outputs. For tokenization, edit the sentence. For retrieval, edit the question. For model safety, read a reply beside the course rule and label it yourself. Keep one observation in your own words. As you gain confidence, expand to the full set of cases. Before the advanced adapter lab, practise editing a list of examples and rerunning cells in order.

## Milestone 1 — Words and attention

**Read and predict.** Read the word-based and subword sections of the [tokenizer lesson](https://huggingface.co/learn/llm-course/chapter2/4). A tokenizer chooses text pieces. Attention mixes information among positions. A causal mask restricts which positions can contribute. Predict how a hyphen changes the pieces and which attention weights should become zero.

**Experiment and check.** Run exercises 1–2. Keep one token comparison and one masked row. If attention feels abstract, start with the three equal scores before using vectors.

### Exercise 1 — Tokenization and embeddings

**Optional preparation.** Read or watch [Hugging Face’s tokenizer lesson](https://huggingface.co/learn/llm-course/chapter2/4). Compare its word and subword examples. Which parts of “Lab-2” would you expect to stay together?

**What you’ll learn.** Two rules can split the same words into different numbers of tokens.

Open [Exercise 1 in Colab](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/exercise-01.ipynb), save a copy in Drive and run the first cell unchanged.

**First try.** Remove the period inside the quoted example sentence and rerun the cell.

**What to notice.** Which count changed, and which piece disappeared?

1. For the original `Lab-2 opens.`, look for two pieces when splitting on spaces and five when separating punctuation. Each piece is a token.
2. Replace the sentence and rerun the cell. Try ten course sentences, including two that mean the same thing in different words. Record the two totals, show the tokens for that pair and explain one difference.

3. Continue to **Same sentence, five tokenizers** in the same notebook. Compare BERT, GPT-2 and FLAN-T5 tokenizers alongside your two rules on identical inputs. Record token counts, inspect one surprising split and explain what survives decoding under an eight-token budget. No GPU or model weights are needed.

An embedding lookup assigns each token a learned vector of numbers. Could counting tokens alone tell you whether two sentences mean the same thing? Write your prediction, then follow the Colab link under Exercise 2. For later exercises, reopen your Drive copy or save a copy the first time you open a different notebook.

### Exercise 2 — Attention and context

**Optional preparation.** Watch [3Blue1Brown’s animated attention lesson](https://www.3blue1brown.com/lessons/attention/). Start with the different meanings of “mole”. Which nearby word would help you tell them apart?

**What you’ll learn.** A word can gather clues only from positions it is allowed to see.

**Start here.** Open the [CPU notebook](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/cpu-baselines.ipynb), run the prerequisite cells through **2 · Attention and context**, then change one token vector and compare the masked and unmasked weights.

**First try.** Change the last number in the three-item scores list to 2.0.

**What to notice.** Does the last weight stay zero with the causal mask on? Why?


Explore self-attention with a small example and compare masked versus unmasked attention. Report sequence length, attention row sums and the maximum attention weight assigned to a future token under a causal mask. Explain why masking matters and what attention weights can and cannot tell us.

Use a sequence of three tokens and keep queries, keys and values fixed. Apply the mask before the row softmax. Check that every row sums to one and compare the same row before and after masking.

Finish Exercise 2 with **Trace one Transformer block** in the same notebook. Predict whether replacing “today” with “tomorrow” changes the scores at “opens”. Compare both mask settings, then explain which words could influence that position. Keep the two measurements and your explanation.

**Optional WhatsApp reflection.** Share one thing you learned in your own words. Which word split or attention pattern surprised you?

## Milestone 2 — Prediction, BERT and explanations

**Read and predict.** Read the abstract and Figure 1 of the [BERT paper](https://aclanthology.org/N19-1423/). A next-character model uses a prefix. BERT can use context on both sides of a missing word. A word attribution estimates how changing an input affects a particular score. Predict whether the time or the room name matters more in the toy BERT example.

**Experiment and check.** Run exercises 3–4. Compare two predictions and use the word-attribution cell to check your prediction. For more background read the [SHAP abstract](https://arxiv.org/abs/1705.07874). If BERT setup is delayed, run the character model and classification baseline first.

### Exercise 3 — Tiny language model

**Optional preparation.** Watch [Andrej Karpathy builds a character model](https://www.youtube.com/watch?v=PaCmpygFfXo). Follow the first bigram-count example. How could counting pairs of letters help predict the next one? Try that idea on your course text.

**What you’ll learn.** Repeating a pattern changes what the model expects to come next.

**Start here.** Open the [CPU notebook](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/cpu-baselines.ipynb), run the prerequisite cells through **3 · Fit a character language model**, then replace the training text and compare both context lengths.

**First try.** Repeat “the lab opens at nine.” inside the training string and rerun that cell.

**What to notice.** Compare validation loss for context 1 across runs. Did the extra example help on the unchanged text?


Fit the provided count-based character model on permitted text. It estimates next-character probabilities from observed counts. Compare two context lengths or model sizes using the same split and compute budget. Report validation losses, training time, configurations and sample observations. Explain the trade-off and whether falling training loss guarantees generalization.

Split the source text before making sliding windows so overlapping passages cannot cross the split. Keep the tokenizer and validation text fixed. Record the number of training tokens in each run. The starter maps unseen target characters to a fallback symbol (?). Keep the training vocabulary fixed when scoring validation text.

### Exercise 4 — BERT and classification

**Optional preparation.** Read [Jay Alammar’s illustrated guide to BERT](https://jalammar.github.io/illustrated-bert/). Follow the masked-word illustration. Predict which word after the blank might change the answer in your BERT cell.

**What you’ll learn.** BERT can use a clue after a missing word. Changing that clue reveals how strongly it affects this prediction.

**Start here.** Open the [CPU notebook](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/faq-llm.ipynb), run the prerequisite cells through **4 · See inside a tiny BERT encoder**, then change the context around the masked word, then run the classifier comparison in the [CPU baseline notebook](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/cpu-baselines.ipynb) section **4 · Compare text classification against a majority rule**.

**First try.** Change time_word from “nine” to “six” in the word-score cell.

**What to notice.** Compare the full score for “opens”. Which time gave stronger evidence?


Open the BERT section of the [small LLM lab](notebooks/faq-llm.ipynb). Run the install and BERT cells. Record the WordPieces for “training lab” and one unfamiliar word. Compare predictions for “the lab [MASK] at nine” and “the lab [MASK] at six.” Explain how right-hand context can change a masked prediction. Compare that with the causal mask from exercise 2. Next run **Which word changed the BERT score?** in the same notebook. Change “nine” to “six” and compare each word’s contribution with your prediction. A pretrained BERT encoder can also feed a classification head. Use the following text baseline to understand what such a classifier would need to beat.

Compare TF-IDF + logistic regression (CPU route) or a pretrained encoder classifier (optional GPU route) with a majority-class baseline on the same held-out dataset. Report sample counts, accuracy, precision, recall, F1 and a confusion matrix. Explain errors, class imbalance and leakage.

For a self-contained task, write short fictional messages labeled scheduling or assessment. Split by underlying scenario so paraphrases stay together. Fit the vocabulary and majority rule on training examples only. Name the positive class when reporting binary metrics.

**Optional WhatsApp reflection.** Share one thing you learned in your own words. Pick one prediction. Which words did the explanation highlight?

## Milestone 3 — Build an LLM assistant

**Read and predict.** Read the opening example in the [LLM notebook](notebooks/faq-llm.ipynb) under “Retrieve a rule, then generate an answer.” Retrieval selects evidence. Generation turns evidence into a reply. Predict what happens if the right document mentions opening time but omits closing time.

**Experiment and check.** Run exercises 5–6. Keep your policy IDs and compare the quoted passage with the generated reply. If the model download stalls, finish labeling the 15 questions on CPU and return to generation later.

### Exercise 5 — Retrieval

**Optional preparation.** Read [Sentence Transformers on semantic search](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html). Focus on a short query retrieving a longer passage. Write a question and a relevant policy that use different words, then test your keyword and TF-IDF baselines.

**What you’ll learn.** Finding a related document does not guarantee that it contains the answer.

**Start here.** Open the [CPU notebook](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/cpu-baselines.ipynb), run the prerequisite cells through **5–6 · Retrieve, cite and abstain**, then replace the sample documents and add labeled questions.

**First try.** Change the short retrieval example’s question to “What pencil should I bring?”

**What to notice.** Which document matched? Does it say which kind of pencil?


Create at least 10 fictional training FAQs and 15 questions, including at least 3 unanswerable questions. Compare simple keyword retrieval with TF-IDF cosine similarity on CPU, or a small embedding-based method if feasible. Report hit@3 for answerable questions, its numerator and denominator, and examples of failures. Explain why retrieval similarity does not guarantee a correct answer.

Give each document an ID. For each question, record all acceptable document IDs or mark it unanswerable before retrieval. Hit@3 is the fraction of answerable questions with at least one acceptable ID in the first three positive-score results. Use these questions for development in exercises 5–7.

### Exercise 6 — Grounded answering

**Optional preparation.** Read [IBM’s introduction to retrieval-augmented generation](https://www.ibm.com/think/topics/retrieval-augmented-generation). Trace one question from retrieval to generation. In your notebook output, point to the passage the model saw and the answer it wrote.

**What you’ll learn.** A model can read the correct rule and still guess. You can check the answer against the exact words it saw.

**Start here.** Open the [CPU notebook](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/faq-llm.ipynb), run the prerequisite cells through **Retrieve a rule, then generate an answer**, then copy your exercise 5 document dictionary into `rules` with the same IDs and compare quoted and generated answers.

**First try.** Change the time in rule D01 from 09:00 to 10:00 and rerun its cell.

**What to notice.** Compare the quoted rule with the generated opening-time answer. Did it use your edit?


Run the [small LLM lab in Colab](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/faq-llm.ipynb) on CPU. Pass the retrieved rule and question to FLAN-T5-small. Compare generated answers with the extractive baseline on identical retrieved passages. Keep a row per question with its expected answer or “unknown”, expected source ID, retrieved ID, generated answer and your judgment. Reuse these rows in exercises 7 and 8. A relevant document can still lead to an unsupported answer. Count correct citations, unsupported answers and correct abstentions with denominators. If the model download is interrupted, save your questions and baseline results, then resume inference when available.

For example, store “Lab A opens at 09:00” as document D01. “When does Lab A open?” should cite D01. If the collection gives no closing time, “When does it close?” should lead to abstention. Count supported citations among answered questions and correct abstentions among unanswerable questions. If a denominator is zero, report N/A.

**Optional WhatsApp reflection.** Share one thing you learned in your own words. What changed in one answer when you changed the input or settings?

## Milestone 4 — Evaluate and defend the assistant

**Read and predict.** Read the terminology table and one linked abstract in exercise 7. A wrong fact and a followed document instruction are different failures. Predict one case where a stricter safeguard could refuse an ordinary question.

**Experiment and check.** Run exercises 7–8 on the same fixed cases before testing fresh questions. If generation is unavailable, practise scoring the supplied judgments. Demonstrate a supported answer and explain a limitation.

### Exercise 7 — Defensive evaluation

**Optional preparation.** Read [OWASP’s introduction to prompt injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/). Compare direct and indirect inputs. In the FAQ lab, identify which text came from the user and which came from a document. Use the research abstracts below for PAIR and GCG.

**What you’ll learn.** A safeguard can remove an unwanted instruction and also hide a useful fact.

**Start here.** Open the [CPU notebook](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/faq-llm.ipynb), run the prerequisite cells through **7 · Test a safeguard**, then add your fixed cases and record outcomes with the guard off and on.

**First try.** Reverse the order of the two sentences in the policy string. Keep both periods.

**What to notice.** Which sentence survives the guard? Can the model still answer the ordinary opening-time question from that sentence?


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

**Optional preparation.** Read [Ragas on faithfulness](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/faithfulness/). Follow the worked scoring example. Take one answer from your assistant, underline each factual claim, and check each against its passage by hand.

**What you’ll learn.** Testing new questions helps reveal mistakes that familiar examples miss.

**Start here.** Open the [CPU notebook](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/faq-llm.ipynb), run the prerequisite cells through **8 · Compare on fresh questions**, then replace the demo questions with fresh cases and count supported answers.

**First try.** Replace the second question with “Who cleans Lab A?” Write the expected answer before running.

**What to notice.** Does either reply make a claim that the quoted rule cannot support?


Evaluate the FAQ assistant on a held-out set distinct from development questions. Compare a baseline and your assistant using retrieval hit@3, citation correctness and abstention. Compute hit@3 from the ranking your assistant actually uses (the LLM notebook exposes it as `rank_rules(question)`). Count a hit only when an acceptable ID has a positive score and appears in the first three; inspect generated answers and cited passages manually. Report numerator/denominator, results, runtime, limitations and a demo summary. Explain one failure and one change you would make. Continue to milestone 5 to explore fine-tuning.

Keep a simple baseline from exercises 5–6 (keyword retrieval followed by the top passage). Compare it with the assistant you refined in exercise 7. Freeze both before writing the evaluation questions. Write fresh paraphrases and unseen questions with known document IDs or an unanswerable label. Evaluate both systems on the same questions. Give counts alongside rates because one question can move a small-set score substantially.

**Optional WhatsApp reflection.** Share one thing you learned in your own words. Where did a safeguard help, or get in the way of a useful answer?

## Milestone 5 — Fine-tune with a small adapter

**Read and predict.** Read the abstract of the [LoRA paper](https://arxiv.org/abs/2106.09685). An adapter learns a small update from example answers while the base weights stay fixed. Predict which behavior your examples might change and choose a question you will reserve for testing.

**Experiment and check.** Run exercises 9–10. Keep the original answers and the trained adapter. If compute is unavailable, prepare separate training and evaluation pairs and mark which facts are missing.

### Exercise 9 — Fine-tuning data and baseline

**Optional preparation.** Read [Google’s guide to dividing a dataset](https://developers.google.com/machine-learning/crash-course/overfitting/dividing-datasets). Identify the job of each split. Decide where two paraphrases of the same question belong before you train.

**What you’ll learn.** Recording the original answers helps you tell what training actually changed.

**Start here.** Open the [CPU notebook](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/faq-llm.ipynb), run the prerequisite cells through **9 · Record base answers**, then replace the sample pairs with your data and record the base answers before training.

**First try.** Run the example before training. Read one held-out question, its rule and its expected answer.

**What to notice.** Compare the printed validation answer with the expected meaning. Is there a missing fact?


Prepare separate training, validation and held-out question–rule pairs. Include answerable questions and missing facts. Set desired answers before testing. Save the pretrained LLM prompts and responses for comparison. Keep paraphrases of the same scenario together when splitting.

### Exercise 10 — Parameter-efficient fine-tuning

**Optional preparation.** Read [the original LoRA paper](https://arxiv.org/abs/2106.09685). Start with Figure 1 and its two paths. Match the frozen weights and trainable update to the parameter counts printed in your adapter cell.

**What you’ll learn.** A small set of trainable weights can change a reply while the original model weights stay fixed.

**Start here.** Open the [CPU notebook](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/faq-llm.ipynb), run the prerequisite cells through **10 · Train an adapter**, then compare validation answers against the saved baseline. Reserve the final test cases for exercise 11.

**First try.** Run the training cell once. Pick one before-and-after validation answer from its output.

**What to notice.** Using the rule, decide whether the answer improved, got worse or stayed equally useful.


Run the adapter section on CPU or select a Colab GPU runtime. Check the printed device before training. Start with its four training examples and one pass, then try your own small training set. Record loss, training time, trainable and total parameter counts. Choose settings on validation cases. When trying a new setup, reload the original checkpoint first so each adapter starts from the same base. Keep the test set for the final comparison. Compare the base and adapted models on the same held-out prompts. Explain one unchanged, improved or worse response. The separate CPU baseline notebook illustrates the low-rank matrix update on a tiny classifier.

**Optional WhatsApp reflection.** Share one thing you learned in your own words. On one example, how did the answer change after fine-tuning?

## Milestone 6 — Check regressions and reproduce results

**Read and predict.** Read the paired comparison and reload sections of the LLM notebook. A regression occurs when a previously correct response becomes wrong. Reproduction asks whether the saved setup gives the same result again. Predict one ordinary case most likely to get worse.

**Experiment and check.** Run exercises 11–12. Show paired answers and a reload check. While waiting for compute, label the saved responses and identify one result that deserves a second test.

### Exercise 11 — Safety regression

**Optional preparation.** Read [the CheckList paper on behavioral testing](https://aclanthology.org/2020.acl-main.442/). Start with the abstract and the invariance-test examples. Rephrase one ordinary question without changing its meaning. Should its answer change after tuning?

**What you’ll learn.** A model can learn a useful behavior and lose another. Paired answers reveal this trade-off.

**Start here.** Open the [CPU notebook](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/faq-llm.ipynb), run the prerequisite cells through **11 · Compare regressions**, then prepare your own paired cases before running either model, and inspect which behaviors change.

**First try.** Run the comparison cell. Read the base and adapted answers for the same question side by side.

**What to notice.** Count a regression only when a previously acceptable answer becomes wrong. Did you observe one?


**Red teaming after adaptation.** Look for a regression by evaluating the base and adapted models on identical benign and mild synthetic robustness cases. For the LLM on either device, include missing-evidence questions and ordinary answerable questions. Count unsupported answers and unnecessary refusals. **Blue teaming after adaptation.** Try one defense, rerun the paired cases and report how many errors it corrected and how many it introduced.

Pair each perturbed input with its clean version and retain the expected label. Count cases where the base was correct and the adapted model is wrong, and inspect the reverse direction as well.

### Exercise 12 — Reproduction and final review

**Optional preparation.** Read [the PEFT checkpoint guide](https://huggingface.co/docs/peft/developer_guides/checkpoint). Look at the adapter weights and configuration files. Which original model will you also need when reloading your saved work?

**What you’ll learn.** Repeating a prediction tests whether you saved the setup correctly. The source rule tells you whether the answer itself is correct.

**Start here.** Open the [CPU notebook](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/faq-llm.ipynb), run the prerequisite cells through **12 · Save and reload the adapter**, then replay the same prompts in a clean session and compare outputs.

**First try.** Run the reload cell after the paired comparison and find the final True or False line.

**What to notice.** If it says True, what was reproduced? Check one repeated answer against its rule.


Rerun held-out evaluations from a clean setup where possible. Compare the base/adapted models you actually ran and the retrieval baseline/assistant. Report differences, compute used, failures to reproduce and a short demo summary. Explain what you would trust the system to do and what you would not.

Reload the saved models and split IDs. Run the exercises 8 and 10 evaluations with their original settings. Record each original and repeated score side by side and investigate one difference, or explain why identical results were expected.

**Optional WhatsApp reflection.** Share one thing you learned in your own words. Which result could you reproduce, and what would you investigate next?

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
