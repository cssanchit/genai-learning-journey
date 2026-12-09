# Colab and low-compute guide

The learning milestones are designed for a standard CPU runtime. The FLAN-T5-small lab supports CPU for both generation and a four-example LoRA training run. Allow several hundred MB for the initial public checkpoint download and start with one question at a time. Colab hardware and usage limits change, and access is not guaranteed; there is no fixed quota or guaranteed reset time. See the [official Colab FAQ](https://research.google.com/colaboratory/faq.html).

## Keep your work

When you open a course notebook from GitHub, sign in to Colab and choose **File → Save a copy in Drive**. Edit the copy that opens and return to it from Drive in later sessions. For a copy on your computer, choose **File → Download → Download .ipynb**.

The notebook saves your cells and notes. Files your code creates in the temporary runtime, such as results CSVs and the trained LoRA adapter folder, need their own copy in Drive or a download before the session ends. [Colab FAQ](https://research.google.com/colaboratory/faq.html)

## Choose a runtime

1. Open a notebook in [Google Colab](https://colab.research.google.com/) and connect. Start with **Runtime → Change runtime type → Hardware accelerator → None**.
2. When you are ready for a GPU experiment, use **Runtime → Change runtime type → Hardware accelerator → GPU**, save and reconnect. Menu labels and hardware choices can change. Changing runtime can discard unsaved files and in-memory state; save your notebook and results first.
3. Run the check below. A selected GPU does not guarantee that PyTorch can use it. If it prints `cpu`, use the CPU option in the exercise instructions and record that choice.

```python
import torch
print('PyTorch:', torch.__version__)
print('CUDA available:', torch.cuda.is_available())
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
print('Device:', device)
if device.type == 'cuda':
    print('GPU:', torch.cuda.get_device_name(0))
    print('GPU memory (GiB):', round(torch.cuda.get_device_properties(0).total_memory / 2**30, 1))
```

Use `model.to(device)` and send input tensors to the same device, for example `batch = batch.to(device)`. Merely selecting GPU in Colab does not automatically move PyTorch models or tensors. If your chosen library handles placement, check its own instructions. When finished, save observations and switch Hardware accelerator back to **None**; disconnect the runtime when done.

## Before a long run

- Prepare and inspect data on CPU first. Start with a 1–2 batch smoke test, then one short timed run; do not start a large training job just to check setup.
- Suggested starting caps, not performance guarantees: at most 1,000 training examples, sequence length 128, batch size 1–4, and one epoch; use less when needed. Tiny experiments demonstrate concepts, not production-quality performance.
- Compare runs with the same held-out split and budget. Log model name/version, device, data sizes, batch size, steps/epochs, elapsed time, and outcomes. Reduce evaluation samples or generation length if it takes too long; report the actual counts.
- Save reports and small checkpoints to persistent storage during work; the runtime filesystem is temporary. Never put tokens or private data in public repositories. Keep weights out of Git.
- For out-of-memory errors, restart the runtime if needed; retry with a smaller model, shorter inputs and smaller batch. Gradient accumulation can simulate a larger effective batch but still costs time. Quantization is optional and may not work on all hardware or package versions. Do not assume a particular GPU, memory size or quantization support.
- If GPU access is exhausted, switch to CPU and use the suggested CPU route in [ASSIGNMENTS.md](ASSIGNMENTS.md). Record the route and results you actually tried. If you get stuck, note the issue and ask for help when useful.

For the LLM workshop, prepare the questions and read the milestone introduction before requesting a GPU. After changing runtime, rerun the installation and model-loading cells. Look for the printed LLM device (`cuda` or `cpu`). Save your answers and adapter outside the temporary runtime before disconnecting. If quota runs out, reopen your saved copy on CPU or work through the next reading offline. Colab assigns resources dynamically.
