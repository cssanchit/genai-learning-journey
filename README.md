# GenAI Internship: Understand, Experiment, Explain

How does text become numbers? Why can a Transformer use context? How do we adapt a model, and how can we examine its mistakes? This self-paced internship explores these questions through the original training notebooks, guided readings and practical experiments.

**You do not need to build a document question-answering assistant.** The goal is to understand concepts, run experiments and explain what you observe. Some experiments use a GPU and download pretrained models or datasets; see the guide for each step.

## Learning path

0. **[ML foundations](ASSIGNMENTS.md#0--foundations-learning-from-data)** — learn training, inference and evaluation.
1. **[Tokens, embeddings and attention](ASSIGNMENTS.md#1--tokens-embeddings-and-attention)** — follow text through a Transformer and inspect a causal mask.
2. **[Language models and generation](ASSIGNMENTS.md#2--language-models-and-generation)** — train a small character model and explore pretrained generation.
3. **[BERT and classification](ASSIGNMENTS.md#3--bert-and-classification)** — understand bidirectional context, masked prediction and fine-tuning.
4. **[Fine-tuning and LoRA](ASSIGNMENTS.md#4--fine-tuning-and-lora)** — learn how adaptation changes a model and compare trainable parameters.
5. **[LLM safety and evaluation](ASSIGNMENTS.md#5--llm-safety-and-evaluation)** — define a test, examine failures and limitations of automated judging.
6. **[Explainability](ASSIGNMENTS.md#6--explainability)** — explore feature attribution and compare explanations with controlled input changes.

[**Start the step-by-step guide →**](ASSIGNMENTS.md)

## How to work

Start each section with the concept, predict an outcome, run the indicated notebook cells, and write down what happened. Open the notebook in Colab, save your own copy, and run cells in order. Keep the environment, model, data, settings and any failures with your observations. Use GPU where the notebook needs it. Some advanced workshop material requires external access or additional setup; the guide calls these out.

The provided workshop notebooks retain their original teaching flow; their saved outputs were cleared. The earlier FAQ notebooks remain in the repository as historical material and are **not part of this learning path**. Do not publish private training data, credentials or personal information. Use the [computing guide](COMPUTE_GUIDE.md) as background, and ask the maintainer for help if a required resource is unavailable.
