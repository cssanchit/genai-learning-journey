# Build and evaluate a training FAQ assistant

Can an assistant answer “When is the lab open?”, point to the policy that supports its answer, and recognize when the policy says nothing? Build a small system around fictional training policies and investigate where it succeeds and fails. You choose the implementation. The [experiment briefs](ASSIGNMENTS.md) give the questions, comparisons and compute limits.

**Who this is for.** You should be comfortable with Python, basic linear algebra, training a model and interpreting a validation score. Use a Python notebook locally or in Colab. Both paths below work on CPU. The suggested pace is one milestone per week, with room to pause or revisit a result. [CPU and Colab setup](COMPUTE_GUIDE.md)

**Start today.** Open a blank notebook. Write ten short sentences, including “Re-register for Lab-2.” Predict how splitting on whitespace and separating punctuation will treat that sentence. Run both tokenizers on the same ten inputs. Keep one side-by-side example and your explanation of any difference. That is the start of milestone 1. You can begin with Python’s built-in string methods and regular expressions.

| Milestone | What to try | What you should be able to explain afterward |
|---|---|---|
| 1. Tokens | Compare two tokenizers on identical inputs | Which text changes increase sequence length and why token counts alone tell you little about meaning |
| 2. Attention | Mask future positions in a small attention matrix | Which information a position can use during next-token prediction |
| 3. Language modeling | Change one setting in a tiny character model | How the change affected held-out loss and the text it produced |
| 4. Classification | Compare a text classifier with a majority baseline | Which class benefits and which errors accuracy hides |
| 5. Retrieval | Rank fictional FAQ documents for labeled questions | Whether a failure begins with finding the evidence |
| 6. Answering | Cite a retrieved passage or abstain | How an evidence threshold changes unsupported answers and coverage |
| 7. Robustness | Change one safeguard and replay the same cases | Which ordinary questions the safeguard now handles poorly |
| 8. Core capstone | Freeze your system and evaluate fresh questions | Where retrieval, answer selection or abstention caused a failure |
| 9. Adaptation baseline | Prepare a base model and a new domain with held-out examples | How the original model behaves before adaptation |
| 10. Low-rank adaptation | Freeze the base and learn a small update | What changed in the model and whether it helped on the new domain |
| 11. Regression | Test original and adapted models on paired cases | Which behaviors improved or regressed |
| 12. Reproduction | Reload your saved setup and rerun the evaluation | Which findings you can reproduce and what remains uncertain |

**Choose your path.** Milestones 1–4 are short investigations. In 5–8 you build one assistant, carrying forward the same documents, question labels and baseline. Stop at 8 for the two-month path. For the three-month path, 9–11 form a separate adaptation study and 12 brings both studies together. Save small datasets, splits and model settings between sessions so you can compare like with like.

**How to tell you are progressing.** Before a comparison, write one prediction. Afterward, keep a measured result, one example that helps explain it, and one limitation. A surprising or negative result is worth recording. The [intuition questions](INTUITION.md) can help you decide what to investigate next.

**Optional sharing.** Keep private notes or save a result in your own copy of the repository. Code submission is optional. The [journal guide](SUBMISSIONS.md) explains the result format and local progress checker. All experiments can be started from the briefs without access to the instructor’s notebooks.
