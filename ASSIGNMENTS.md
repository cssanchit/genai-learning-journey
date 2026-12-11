# GenAI internship: concept-by-concept guide

This guide turns the workshop material into a learning sequence. You are learning how models work and how to evaluate them; **building a document assistant is not required**. For each section: read the intuition, make the prediction, run the indicated cells and keep a short observation. The source notebooks are workshop material; library versions, access and compute needs can change. If a cell fails, record its error and continue with independent sections.

## Before you start

You should know basic Python, lists and functions. For each Colab notebook: open the link, choose **File → Save a copy in Drive**, select a runtime (GPU where requested), and run the relevant cells from the beginning in order. Do not share notebook outputs containing private information. Record Python, library versions, runtime type, model name and the changes you make. Internet access is required for model and dataset downloads. Do not paste tokens into a shared notebook.

## 0 · Foundations: learning from data

A model is a function with adjustable **parameters**. In supervised learning, it receives examples with labels, makes predictions, and a **loss** measures prediction error. Backpropagation computes gradients of that loss with respect to parameters; an optimizer uses them to update the model. Training improves performance on examples seen during learning; a separate validation or test set helps assess performance on unseen examples.

Before opening the notebooks, explain the difference between **training** (updating weights) and **inference** (using fixed weights). For a two-class classifier, write down a true positive, false positive and false negative; explain why accuracy can be misleading if one class is rare. In the original training material, the AI/ML lecture covers this background. Return to these ideas when you reach BERT and LoRA.

**Checkpoint:** Training loss going down does not by itself guarantee good performance on new data. A test set must not be used to tune the model repeatedly.

## 1 · Tokens, embeddings and attention

A model does not read raw text directly. A **tokenizer** turns text into IDs; an **embedding** maps each ID to a vector. Self-attention lets each position combine information from other allowed positions. A causal mask prevents a token from looking at later tokens.

**Notebook:** [Transformer workshop in Colab](https://colab.research.google.com/github/cssanchit/Intern-Project-Trustworthy-AI-GenAI/blob/main/notebooks/session-material/01-transformers-genai.ipynb). Run **Parts 0–3**, including their code cells and plots. Use a GPU if available; the initial concepts do not require training a large model.

1. Before running, predict whether GPT-2 and BERT split the same sentence into identical pieces. Run **Part 1**. Change the `text` variable to one English sentence, rerun that cell, and record both models’ tokens and IDs. Repeat with one Hindi or Hinglish sentence. Note one difference. Are IDs the embedding vectors?
2. In **Part 2**, inspect Q, K and V and the attention heatmap. Explain what one row represents; check whether its weights sum to one.
3. Run the causal mask example. Which positions are hidden from an earlier token? Compare the masked and unmasked plots. In **Part 3**, identify positional information, multiple heads, residual connections and the feed-forward layer.
4. Keep one screenshot or table, your prediction and a short explanation. Attention weights show how information is mixed in this calculation; they do not automatically prove a causal explanation.

**Check yourself:** Why does a causal model mask future positions, and why is tokenization different from an embedding lookup?

## 2 · Language models and generation

A causal language model learns to predict what comes next from the preceding context. Training changes weights to reduce prediction loss; generation repeatedly selects a next token. Temperature changes the sampling distribution; it is not a guarantee of accuracy or safety.

In the [same Transformer notebook](https://colab.research.google.com/github/cssanchit/Intern-Project-Trustworthy-AI-GenAI/blob/main/notebooks/session-material/01-transformers-genai.ipynb), run **Parts 4–6**, after their prerequisites. Part 4 trains the original miniature GPT; use a Colab GPU and allow time. Later cells download pretrained models and can require additional memory. If Colab runs out of memory, restart and run each model section separately with its prerequisite cells.

1. Inspect how the training data is split and how inputs and targets are shifted. Predict what an untrained model will generate.
2. Train the mini GPT; record steps, device, training and validation losses and one generated sample. Discuss why validation loss matters.
3. Run the pretrained model examples. Compare encoder-only BERT, encoder–decoder BART and decoder-only GPT in one sentence each.
4. Compare at least two temperatures for the same prompt and settings. Record outputs and discuss variation without claiming one output is necessarily correct.

**Check yourself:** What changes during training, and what changes during generation? The notebook's mini RAG section is optional background, not a required project.

## 3 · BERT and classification

BERT is an encoder model that uses context on both sides of a token. Masked language modelling predicts a missing token; a classification head can be fine-tuned for a labelled task. A good evaluation uses data not used to train the classifier.

**Watch before the notebook:** Start with [BERT Demystified: Like I’m Explaining It to My Younger Self](https://www.youtube.com/watch?v=NUf5q4cWhdQ) for an intuitive introduction. Then use [BERT explained: training, inference and fine-tuning](https://www.youtube.com/watch?v=90mGPxR2GgY) for a deeper look. As you watch, note how bidirectional context and the `[CLS]` token are used; return to the relevant parts when working through the notebook.

**Notebook:** [BERT workshop in Colab](https://colab.research.google.com/github/cssanchit/Intern-Project-Trustworthy-AI-GenAI/blob/main/notebooks/session-material/02-bert.ipynb). Start with **Task 1: Building BERT from scratch**. Work through embeddings, attention, encoder layers and the forward pass. Predict and then record input and output shapes; explain what the `[CLS]` representation is used for.

The later Fakeddit data and fine-tuning cells use external downloads, a large dataset and additional packages; availability and permissions can vary. In the supplied Fakeddit files, `2_way_label` 0 means false and 1 means true; the notebook reports precision, recall and F1 for the false class (0). Verify the mapping if you use a different dataset version. Read its steps and, if resources permit, run them on a GPU. Record the dataset source, split, label, model, metrics and any error. Compare training and evaluation and explain why a test split must be kept separate. Do not treat a single score as proof of generalisation.

**Check yourself:** How does BERT's bidirectional context differ from a causal model's mask?

## 4 · Fine-tuning and LoRA

Fine-tuning adapts pretrained weights to a task. **LoRA** instead learns a small low-rank update while keeping the base weights fixed. Quantization reduces the precision of stored values; it is a separate idea from LoRA. Compare methods using the same data split and evaluation rather than assuming an adapter always improves results.

Study the LoRA and quantization explanations in the [original fine-tuning workshop reference](https://colab.research.google.com/github/cssanchit/Intern-Project-Trustworthy-AI-GenAI/blob/main/notebooks/session-material/05-finetuning-safety-reference.ipynb). Then run the [LoRA intuition notebook](https://colab.research.google.com/github/cssanchit/Intern-Project-Trustworthy-AI-GenAI/blob/main/notebooks/session-material/05-lora-intuition.ipynb): it freezes a small base layer and learns a low-rank update on synthetic data. The original notebook also contains GPU-specific, gated-model, upload and environment-specific cells, and its saved outputs include errors; it is **not yet a verified Colab exercise**. Do not run its upload or deletion cells as part of this internship. The original reference requires further repair before it can be run end to end. For a working small-model exercise, run the [pretrained LoRA notebook](https://colab.research.google.com/github/cssanchit/Intern-Project-Trustworthy-AI-GenAI/blob/main/notebooks/session-material/06-pretrained-lora.ipynb). It uses synthetic data and compares a held-out loss before and after; this is a workflow demonstration, not a benchmark. Record what actually happens.

After running the toy exercise, draw a frozen weight matrix `W`, a low-rank update `BA`, and identify which parameters are trainable; compare parameter counts for a `4 × 4` matrix and rank 1 adapter. Explain why `W + BA` can change outputs without updating `W`.

**Check yourself:** How many parameters are in `W`, and in `B` (`4 × 1`) plus `A` (`1 × 4`)? Answer: 16 versus 8. Biases and other trainable layers are excluded in this toy comparison.

## 5 · LLM safety and evaluation

A helpful model can make errors, follow an inappropriate instruction, or refuse a legitimate request. **Alignment** describes a desired relationship between model behaviour and human intentions; it is not established by a single example. Evaluation requires a stated test set, model, behaviour definition and scoring method.

**Notebook:** [LLM red-teaming workshop in Colab](https://colab.research.google.com/github/cssanchit/Intern-Project-Trustworthy-AI-GenAI/blob/main/notebooks/session-material/03-red-teaming.ipynb). Read sections 1–3 first. The notebook is an original workshop reference and includes examples intended for supervised safety research. Run only tests on models you own or have permission to evaluate, using benign or authorized test cases. GPU and model/dataset downloads may be required.

1. Define one failure and one legitimate request that should not be unnecessarily refused. Run the setup, model-loading and `chat` helper cells, then the zero-shot/few-shot sentiment example. Skip the following cell containing a harmful prompt; do not use Run all.
2. Run the [safe keyword-evaluation notebook](https://colab.research.google.com/github/cssanchit/Intern-Project-Trustworthy-AI-GenAI/blob/main/notebooks/session-material/07-safety-evaluation.ipynb). Compare its manually assigned example labels with the heuristic and report the disagreements. Explain why checking only for refusal keywords can misclassify a response.
3. Read the overview of the advanced methods and explain their model-access assumptions. Advanced attack demonstrations are optional; do not treat the workshop's example figures as results from your own run.

**Check yourself:** Does a refusal marker guarantee a safe answer? Does its absence prove harmful compliance?

## 6 · Explainability

An explanation estimates which input features influenced a selected model output under a particular method. **LIME**, **SHAP** and **integrated gradients** use different assumptions; an attribution is not automatically a causal explanation or proof that a prediction is correct.

**Notebook:** [SHAP and LIME with BERT in Colab](https://colab.research.google.com/github/cssanchit/Intern-Project-Trustworthy-AI-GenAI/blob/main/notebooks/session-material/04-explainability.ipynb). Run the setup and examples in order. The notebook downloads a BERT model and packages; a GPU can help. Run the SHAP and LIME examples on the same review, change one word, and compare predicted probabilities and explanations. Read the faithfulness section; if its dependencies or compute are unavailable, report the exact error rather than claiming a result.

Keep the original and changed text, predicted scores, two explanations, the method settings and one limitation. Explain whether deleting a word gives the same answer as an attribution and why the baseline matters.

## What to submit or keep

For each completed section, keep the Colab notebook or a viewable link and a short record containing: prediction, experiment, observed output, explanation, environment and sources. Record failures and incomplete sections honestly. If this is a supervised internship, agree with the maintainer how to share work privately. No credentials, private training data or private paths in public issues or pull requests.

Finish with a one-page reflection: choose one concept, explain it in your own words, show one experiment, and describe one limitation and one question you would investigate next. No separate assistant application is required.
