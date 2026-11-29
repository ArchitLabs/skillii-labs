# When an LLM Doesn't Fit on One GPU: Model Parallelism

Course: AI Foundation · Section: What runs underneath

The lab from the SKILLii lesson video *When an LLM Doesn't Fit on One GPU: Model Parallelism*. When a model's
weights need more memory than one GPU has, the model is split across several GPUs. As
[Hugging Face's guide](https://huggingface.co/docs/transformers/llm_tutorial_optimization) puts it, most of the
largest models "require more than 80GB just to be loaded" and so need tensor parallelism and/or pipeline
parallelism. Pipeline parallelism gives each GPU a run of whole layers; tensor parallelism cuts every layer into
slices, one slice on each GPU.

| Script | What it shows | Cost to run |
|---|---|---|
| `split.py` | [Qwen2.5-72B-Instruct](https://huggingface.co/Qwen/Qwen2.5-72B-Instruct)'s weights against one 80 GB GPU, then the same weights split over two GPUs two ways: by layers (pipeline) and inside every layer (tensor), with what each GPU holds and what each token has to cross | free |

`split.py` reads two small files from the model's Hugging Face repository at one fixed commit: `config.json` (its
layers, width and vocabulary) and `model.safetensors.index.json` (the total size of its weight files in bytes). It
never downloads the weights.

The script uses only Python itself: nothing to install, no key, no sign-in. It saves nothing and leaves nothing to
tidy up, and it needs no GPU. The sizes are worked out from the files, not measured on a GPU, and a GB here is a
billion bytes. They count the weights only: the KV cache and the working memory come on top, on every GPU. The
script pauses half a second before each line, so you can read the output one line at a time.

## Run it

```bash
python split.py
```

The script reads a fixed version of the repository, so it prints the same lines every time.

## Recorded run

<!-- skillii-kit:run split -->
Recorded run of `python split.py` (29 Nov 2026):

```text
Qwen/Qwen2.5-72B-Instruct: 145.41 GB of weights, one GPU: 80 GB
80 layers of 1.76 GB, and 2 token tables of 2.49 GB
pipeline: layers 1-40 on GPU 1, 72.71 GB; 41-80 on GPU 2, 72.71 GB
pipeline, each token: GPU 1, then GPU 2, one hand-off
tensor: half of every layer on each GPU, 72.71 GB each
tensor, each token: both GPUs on every layer, results exchanged at all 80
```

This lab makes no paid request.
<!-- /skillii-kit:run split -->
