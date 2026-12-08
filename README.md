# Building a Secure and Robust GenAI FAQ Assistant

Build a Python notebook where a student can ask a question about a fictional course. Your assistant searches the course policies, answers from the relevant passage and gives its document ID. If the policies leave the question unanswered, the assistant says what information is missing.

Start with the [guided notebook in Colab](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/faq-starter.ipynb). Run three short CPU examples, then change the inputs and compare your results.

For runnable starting code for every milestone, open the [CPU baseline notebook for milestones 1–12](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/cpu-baselines.ipynb). Run it once, then expand the examples for your chosen track.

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

These eight milestones form the **two-month project**. For the optional **third month**, adapt a small model and test whether it improves on new examples or loses a skill it had before (milestones 9–12). Work at your own pace. Every milestone has a CPU option.

[Step-by-step assignments](ASSIGNMENTS.md) · [CPU and Colab setup](COMPUTE_GUIDE.md) · [Optional journal for results and intuition](students/README.md)
