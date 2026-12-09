# LLM Internship: How Language Models Work, Fail, and Improve

A language model reads a rule that says a lab **opens at 9 AM**. Someone asks when it **closes**, and the model confidently gives a time. Where did that answer come from? How would you test a fix? In this internship, you will investigate questions like these with a small language model you can run on CPU.

You will compare how tokenizers split English, Hindi and Hinglish, trace how attention carries information through a Transformer, and use BERT to see how one word changes a prediction. Your FAQ assistant becomes a working experiment in **LLM safety**: give it evidence, inspect its answer, then use red teaming and blue teaming to find failures and measure whether a safeguard helps.

In the fine-tuning exercises, you will fine-tune the model using LoRA and ask the original and adapted models the same fresh questions. By the end, you should be able to show what changed, explain a failure in your own words, and use results to support your judgment about when to trust an answer.

<a id="your-first-session"></a>

## Start with Exercise 1

How many pieces does a computer see in “Lab-2 opens.”? Try two ways of splitting the same sentence, then explain why they give different results. [Open Exercise 1 in Colab](https://colab.research.google.com/github/cssanchit/genai-learning-journey/blob/main/notebooks/exercise-01.ipynb)

**New to Python?** For your first session, run the example, remove one punctuation mark, and explain which count changed. You can write your observation in Hindi or English. Return to the longer comparison once you can explain that first result.

Each exercise links to a selected video or reading and gives you a question to take into the notebook. Each also has a **First try** and a **What to notice** question. Run the original example first, try the small change, and explain the result in Hindi or English before moving to the full experiment.

After each milestone, you're welcome to send me a brief WhatsApp update using the number I shared with you. Two or three lines are enough: “I tried ___. I noticed ___. Next I want to ___.” If you're stuck, tell me what you tried and where you need a hand.

## What should it do?

Suppose document D01 says “Lab A opens at 09:00 on weekdays.” These are two checks you can run on your assistant.

| Student asks | Expected answer |
|---|---|
| What time does Lab A open on Monday? | 09:00, according to D01. |
| What time does Lab A close on Monday? | The course policies do not specify a closing time. |

## What should I build and test?

Each milestone begins with a short reading and a prediction, followed by a notebook experiment.

1. **Words and attention.** Trace a sentence through one Transformer block and test how the attention mask changes what a word can learn from its neighbors.
2. **Prediction, BERT and explanations.** Train a tiny BERT and measure which word changes its prediction.
3. **Build an LLM assistant.** Retrieve a course policy and generate an answer with FLAN-T5-small.
4. **Evaluate and defend the assistant.** Test an assistant, add a safeguard and show how its answers changed.
5. **Fine-tune with a small adapter.** Train a LoRA adapter on your own examples.
6. **Check regressions and reproduce results.** Check for newly introduced errors and reproduce a result from the saved adapter.

Read on CPU or disconnected. The LLM notebook can use a GPU for generation and adapter training when one is available. During a quota wait, use the reading and prediction at the start of your current milestone.

**What to keep.** Keep your notebook, one measured result and a short explanation for each experiment. Sharing code or a journal is optional.

[Six milestones and their exercises](ASSIGNMENTS.md) · [CPU and Colab setup](COMPUTE_GUIDE.md) · [Optional journal for results and intuition](students/README.md)
