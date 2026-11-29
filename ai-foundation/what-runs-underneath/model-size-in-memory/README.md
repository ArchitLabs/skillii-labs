# How to Size a GPU for an LLM: Weights, Cache, Headroom

Course: AI Foundation · Section: What runs underneath

The labs from the SKILLii lesson video *How to Size a GPU for an LLM: Weights, Cache, Headroom*. To check whether a
model fits on a GPU, start with its weights. Then add a KV cache for every token it keeps, and leave some memory
free. As
[Hugging Face's guide](https://huggingface.co/docs/transformers/llm_tutorial_optimization) puts it, loading a model
of X billion parameters "requires roughly 2 * X GB of VRAM in bfloat16/float16 precision".

Both scripts read two small files from each of two open-weight models' Hugging Face repositories, at one fixed
commit each: `config.json` (layers, key-value heads, numbers per head, number format) and
`model.safetensors.index.json` (the total size of the weights in bytes). They never download the weights. The models
are [Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B) and
[Qwen2.5-72B-Instruct](https://huggingface.co/Qwen/Qwen2.5-72B-Instruct).

| Script | What it shows | Cost to run |
|---|---|---|
| `read.py` | Each model's weights in bytes, beside the rule of thumb (2 bytes a parameter), and its KV cache for one token | free |
| `fit.py` | Whether each model fits on one or more 80 GB GPUs or one 180 GB GPU, keeping 0.92 of each GPU's memory for weights, activations and cache, and how many tokens of cache the rest would hold | free |

`hub.py` holds the part both scripts share: it reads the two files and works out the cache for one token.

The scripts use only Python itself: nothing to install, no key, no sign-in. They save nothing and leave nothing to
tidy up. They measure nothing on your machine and need no GPU. The sizes are worked out from the files, not measured
on a GPU. A GB here is a billion bytes. The 0.92 is vLLM's default share of GPU memory when it sizes the cache by
estimate ([vLLM docs](https://docs.vllm.ai/en/stable/configuration/optimization.html)). Activations come out of the
same memory, so the token counts are upper limits. Each script pauses half a second before each line, so you can
read the output one line at a time.

## Run it

```bash
python read.py
python fit.py
```

The scripts read fixed versions of the two repositories, so the numbers are the same every time.

## Recorded run

<!-- skillii-kit:run read -->
Recorded run of `python read.py` (29 Nov 2026):

```text
Qwen/Qwen3-8B: 36 layers, 8 key-value heads of 128
weights: 16.38 GB; rule of thumb: 8.2 x 2 = 16.4 GB
KV cache: 2 x 36 x 8 x 128 x 2 = 147,456 bytes a token
Qwen/Qwen2.5-72B-Instruct: 80 layers, 8 key-value heads of 128
weights: 145.41 GB; rule of thumb: 72.7 x 2 = 145.4 GB
KV cache: 2 x 80 x 8 x 128 x 2 = 327,680 bytes a token
```

This lab makes no paid request.
<!-- /skillii-kit:run read -->

<!-- skillii-kit:run fit -->
Recorded run of `python fit.py` (29 Nov 2026):

```text
0.92 of each GPU for weights, activations and cache
one full chat: 32,768 tokens
Qwen3-8B, 1 x 80 GB: 57.22 GB left, up to 388,037 tokens (11.8 chats)
Qwen2.5-72B-Instruct, 1 x 80 GB: does not fit (weights 145.41 GB > 73.60 GB)
Qwen2.5-72B-Instruct, 2 x 80 GB: 1.79 GB left, up to 5,455 tokens (0.2 chats)
Qwen2.5-72B-Instruct, 4 x 80 GB: 148.99 GB left, up to 454,674 tokens (13.9 chats)
Qwen2.5-72B-Instruct, 1 x 180 GB: 20.19 GB left, up to 61,607 tokens (1.9 chats)
```

This lab makes no paid request.
<!-- /skillii-kit:run fit -->
