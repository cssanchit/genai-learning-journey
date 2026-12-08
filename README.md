# Building a Secure and Robust GenAI FAQ Assistant

Build a Python notebook where a student can ask a question about a fictional course. Your assistant searches the course policies, answers from the relevant passage and gives its document ID. If the policies leave the question unanswered, the assistant says what information is missing.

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
2. **Build the assistant (milestones 5–6).** Write at least ten short policy documents and give each one an ID. Prepare 15 practice questions, including at least three the policies leave unanswered. For each question, compare the assistant’s answer and source with what you expected.
3. **Test and improve it (milestones 7–8).** Try to produce an unsupported answer (**red teaming**). Add one safeguard and repeat the same questions (**blue teaming**). Then test on fresh questions. Count how often the assistant cites supporting evidence, guesses an answer or declines a question it could answer. Explain one failure.

**Two-month internship (8 milestones).** Finish with a notebook you can demonstrate on fresh questions. Show a supported answer, a question with missing evidence, and one failure you can explain. Compare your assistant with the original baseline on the same questions.

**Three-month internship (12 milestones).** Continue with a small model adaptation study. Show one before-and-after comparison on held-out examples and rerun it from a clean notebook session using saved settings. On CPU you can use a small classifier. Language-model fine-tuning is an optional GPU extension.

Plan roughly one milestone per week and adjust the pace as needed. Every milestone has a CPU option.

**What to keep.** Keep your notebook, one measured result and a short explanation for each experiment. Sharing code or a journal is optional.

[Step-by-step assignments](ASSIGNMENTS.md) · [CPU and Colab setup](COMPUTE_GUIDE.md) · [Optional journal for results and intuition](students/README.md)
