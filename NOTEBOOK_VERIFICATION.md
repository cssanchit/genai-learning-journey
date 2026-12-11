# Notebook verification record

These notes describe the checks performed on the local Mac CPU, not a guarantee about a future Colab runtime. Package versions and external model/dataset access can change. Original workshop source cells were executed in order in a Python process with the dependencies installed beforehand; Colab `%pip`/shell cells were not executed as notebook cells, and figures used a non-interactive backend. This is not a Colab UI test.

- **Transformer workshop:** all Python cells completed, including mini GPT training, pretrained inference and the optional RAG demonstration. The package-install cell was handled separately; model downloads and outputs depend on external services.
- **Pretrained LoRA supplement:** all Python cells completed on CPU using `sshleifer/tiny-gpt2`; 32 adapter parameters were trainable, frozen parameters stayed unchanged, and the one-example held-out loss changed from 10.8479 to 10.8469. This is not a generalisation benchmark.
- **SHAP/LIME/BERT workshop:** all Python code cells completed, including SHAP, LIME and integrated gradients. The package-install cells were run separately as environment setup. Example results vary by environment and random seed.
- **Safety evaluation supplement:** all cells completed; the toy keyword rule disagreed with two of four manually assigned labels. This is a teaching example, not an attack success rate.
- **LoRA intuition supplement:** all Python code cells completed; 16 frozen base parameters and 8 trainable rank-one parameters were counted; the constructed-data loss fell and the base weights stayed unchanged.
- **BERT workshop:** construction and forward-pass cells through the example completed on CPU. The post dataset was downloaded; the comments/download and full fine-tuning were not verified end to end. The local runner skipped a mixed shell/Python cell, so its subsequent missing-comments error is not evidence of an original Colab bug. The notebook setup was expanded to include the `datasets` and `scikit-learn` imports it already uses.
- **Safety workshop:** external evaluation datasets may require access; the original notebook includes fallbacks. Later cells use large models and GPU-dependent advanced methods; see the learning guide.
- **Original fine-tuning and safety workshop:** the supplied notebook had saved errors and requires a compatible GPU, gated model access, and repair of environment-specific paths and trainer APIs. Its upload and deletion cells are disabled in the reference copy. It is not a verified end-to-end exercise.

The checked-in notebooks have saved outputs removed, so students produce and record their own results. The mini LoRA supplement is not the original workshop sheet and does not claim an experiment on a pretrained LLM.
