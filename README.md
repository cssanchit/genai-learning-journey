# Building a Secure and Robust GenAI FAQ Assistant

Build a Python notebook where a student can ask a question about a fictional course. Your assistant retrieves a course rule and passes it with the question to FLAN-T5-small. This small language model writes an answer, and your program displays the source document ID. If the policies leave the question unanswered, the assistant says what information is missing.

## What you will learn

| Concept | What you will do |
|---|---|
| Tokenization and BERT | Split “training” into word pieces. Use a tiny BERT encoder to predict a hidden word and see how the words after it change the prediction. |
| Retrieval and LLM answers | Give FLAN-T5-small a course rule and check whether its answer is supported. |
| Jailbreaks and blue teaming | Compare manual testing, PAIR and GCG conceptually. Run harmless policy-boundary tests on your assistant, measure failures, then check whether a safeguard also blocks valid questions. |
| Fine-tuning | Learn how training on example answers changes a model. In month three, train a small LoRA adapter and compare answers before and after. |

## Your first session

If you can edit a Python string and run a notebook cell, you can start here. Use the default CPU runtime.

1. Open the [starter notebook in Colab](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/faq-starter.ipynb) and save a copy to your Drive. Run the first code cell using its play button.
2. Look at the two outputs for `Lab-2 opens.`. Splitting at spaces gives two pieces. Counting words and punctuation separately gives five. Each piece is called a *token*.
3. Replace the example sentence with one of your own and run the cell again. Try ten course-related sentences in total. Include two that mean the same thing but use different words. Keep the two token totals, one example pair and a sentence explaining a difference you noticed.

Next, read [Milestone 1](ASSIGNMENTS.md#milestone-1--tokenization-and-embeddings) for the interpretation question. For subsequent milestones, use the [CPU experiment notebook](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/cpu-baselines.ipynb). Run its cells from the top through your current milestone. Change the sample inputs and record what happens.

## What should it do?

Suppose document D01 says “Lab A opens at 09:00 on weekdays.” These are two checks you can run on your assistant.

| Student asks | Expected answer |
|---|---|
| What time does Lab A open on Monday? | 09:00, according to D01. |
| What time does Lab A close on Monday? | The course policies do not specify a closing time. |

## What should I build and test?

1. **Learn the basics (milestones 1–4).** Start in a blank Python notebook. Write ten course-related sentences and compare two ways of splitting them into tokens. Explain one difference. Then explore attention, language modeling and classification through small experiments.
2. **Build the assistant (milestones 5–6).** Write at least ten short policy documents and give each one an ID. Prepare 15 practice questions, including at least three the policies leave unanswered. Open the [small LLM lab in Colab](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/faq-llm.ipynb). Compare the model’s answer with simply quoting the same rule. Check each answer against the evidence.
3. **Test and improve it (milestones 7–8).** Try to produce an unsupported answer (**red teaming**). Add one safeguard and repeat the same questions (**blue teaming**). Then test on fresh questions. Count how often the assistant cites supporting evidence, guesses an answer or declines a question it could answer. Explain one failure.

**Two-month internship (8 milestones).** Finish with a notebook you can demonstrate on fresh questions. Show a supported answer, a question with missing evidence, and one failure you can explain. Compare your assistant with the original baseline on the same questions.

**Three-month internship (12 milestones).** Continue with a small model adaptation study. Show one before-and-after comparison on held-out examples and rerun it from a clean notebook session using saved settings. Try fine-tuning FLAN-T5-small on CPU in the second half of the LLM lab. You give it examples of desired answers and train a small adapter to change how it responds. Compare answers to fresh questions before and after training.

Plan roughly one milestone per week and adjust the pace as needed. Every milestone has a CPU option.

**What to keep.** Keep your notebook, one measured result and a short explanation for each experiment. Sharing code or a journal is optional.

[All 12 milestones with starting code](ASSIGNMENTS.md) · [CPU and Colab setup](COMPUTE_GUIDE.md) · [Optional journal for results and intuition](students/README.md)
