# Computing and setup

Open each notebook from [the learning guide](ASSIGNMENTS.md) in Colab and save a copy to Drive. Run the setup and prerequisite cells in order. Record Python and package versions, runtime type, model and settings. Internet access is needed for pretrained models, packages and some datasets.

The Transformer workshop's miniature GPT trains faster on a GPU. Its later pretrained-model cells can require substantial memory; restart the runtime and rerun prerequisites when moving between large model sections if memory is exhausted. BERT classification, LLM safety and explainability can also benefit from a GPU. Colab's availability and limits can vary; report any unavailable resources or download errors.

The original fine-tuning workshop is provided as an advanced reading reference, not a verified end-to-end exercise: its gated model, GPU-specific setup and saved errors require further repair. Cloud upload and deletion cells are disabled in the reference copy. The LoRA intuition notebook demonstrates a small trainable adapter without downloading a model; the pretrained LoRA supplement downloads a tiny public model and runs a small controlled experiment.

Do not add secrets to shared notebooks. Use data and models you have permission to use, keep private materials private, and follow their terms. The previous FAQ notebooks are retained as historical material and are not required for this course.
