# Building a Secure and Robust GenAI FAQ Assistant

Build a Python notebook where a student can ask a question about a fictional course. Your assistant retrieves a course rule and passes it with the question to FLAN-T5-small. This small language model writes an answer, and your program displays the source document ID. Your goal is for the assistant to acknowledge missing information. Test when it guesses instead.

<a id="your-first-session"></a>

## Start with Exercise 1

How many pieces does a computer see in “Lab-2 opens.”? Try two ways of splitting the same sentence, then explain why they give different results. [Open Exercise 1 in Colab](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/exercise-01.ipynb)

## What should it do?

Suppose document D01 says “Lab A opens at 09:00 on weekdays.” These are two checks you can run on your assistant.

| Student asks | Expected answer |
|---|---|
| What time does Lab A open on Monday? | 09:00, according to D01. |
| What time does Lab A close on Monday? | The course policies do not specify a closing time. |

## What should I build and test?

1. **Milestone 1 — Learn the basics.** Explore tokenization, attention and BERT. Change a word around a blank and see whether BERT predicts a different answer.
2. **Milestone 2 — Build the assistant.** Write at least ten short policy documents and give each one an ID. Prepare 15 practice questions, including at least three the policies leave unanswered. Open the [small LLM lab in Colab](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/faq-llm.ipynb). Compare the model’s answer with simply quoting the same rule. Check each answer against the evidence.
3. **Milestone 3 — Test and improve it.** Try to produce an unsupported answer (**red teaming**). Compare manual testing, PAIR and GCG conceptually. Add one safeguard and repeat the same questions (**blue teaming**). Then test on fresh questions. Count how often the assistant cites supporting evidence, guesses an answer or declines a question it could answer. Explain one failure.

**Two-month internship.** Complete milestones 1–3. Finish with a notebook you can demonstrate on fresh questions. Show a supported answer, a question with missing evidence, and one failure you can explain. Compare your assistant with the original baseline on the same questions.

**Three-month internship.** Add milestone 4. Continue with a small model adaptation study. Show one before-and-after comparison on held-out examples and rerun it from a clean notebook session using saved settings. Try fine-tuning FLAN-T5-small on CPU in the second half of the LLM lab. You give it examples of desired answers and train a small adapter to change how it responds. Compare answers to fresh questions before and after training.

Plan roughly 2–3 weeks per milestone and adjust the pace as needed. Every milestone has a CPU option.

**What to keep.** Keep your notebook, one measured result and a short explanation for each experiment. Sharing code or a journal is optional.

[Four milestones and their exercises](ASSIGNMENTS.md) · [CPU and Colab setup](COMPUTE_GUIDE.md) · [Optional journal for results and intuition](students/README.md)
