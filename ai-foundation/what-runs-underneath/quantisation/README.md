# LLM Quantization Explained: 16-Bit to 4-Bit

Course: AI Foundation · Section: What runs underneath

The labs from the SKILLii lesson video *LLM Quantization Explained: 16-Bit to 4-Bit*. Quantisation stores a model's
weights in fewer bits, so the model needs less memory, at the cost of some rounding error. As
[Hugging Face's overview](https://huggingface.co/docs/transformers/quantization/overview) puts it, "Fewer bits cost
some accuracy".

Both scripts store the same 4,096 made-up weights, drawn from a bell curve so that most of them sit near zero, and
map them to 8-bit and 4-bit integers with a scale and a zero point, the mapping in Hugging Face's
[Quantization concepts](https://huggingface.co/docs/transformers/quantization/concept_guide) guide.

| Script | What it shows | Cost to run |
|---|---|---|
| `shrink.py` | The bytes the weights take at 16, 8 and 4 bits (two 4-bit weights packed into each byte), what one weight comes back as, the average rounding error at each, and what 2 bytes, 1 byte and half a byte a weight come to for a model of 8.2 billion weights (Qwen3-8B, from its [model card](https://huggingface.co/Qwen/Qwen3-8B)) | free |
| `groups.py` | The same weights with one outlier: at 4 bits, one scale for all of them against one scale for each group of 128, and what the extra scales cost in bits a weight | free |

The scripts use only Python itself: nothing to install, no network, no key. They create nothing and leave nothing to
tidy up, and need no GPU. The 16-bit format here is half precision (float16), 2 bytes a number like the bfloat16 most
models load in. The byte counts are the weights alone: each 8-bit and 4-bit set also keeps its scale and zero point.
The rounding error is the average gap between each weight and what comes back, as a share of the weights' average
size. A GB here is a billion bytes. Each script pauses half a second before each line, so you can read the output one
line at a time.

## Run it

```bash
python shrink.py
python groups.py
```

The weights come from a fixed seed, so the numbers are the same every time.

## Recorded run

<!-- skillii-kit:run shrink -->
Recorded run of `python shrink.py` (29 Nov 2026):

```text
4,096 weights, average size 0.0161
weight 1: -0.0157 -> 16-bit -0.0157, 8-bit -0.0159, 4-bit -0.0180
16-bit: 8,192 bytes of weights, average error 0.02%
8-bit: 4,096 bytes of weights, average error 0.84%
4-bit: 2,048 bytes of weights, average error 14.00%
8.2B weights: 16.4 GB at 16-bit, 8.2 GB at 8-bit, 4.1 GB at 4-bit
```

This lab makes no paid request.
<!-- /skillii-kit:run shrink -->

<!-- skillii-kit:run groups -->
Recorded run of `python groups.py` (29 Nov 2026):

```text
4,096 weights, one of them 0.5, average size 0.0162
4-bit, one scale for all: average error 58.18%
4-bit, one scale per 128: average error 12.09%
32 groups: 128 more bytes, 4.25 bits a weight
```

This lab makes no paid request.
<!-- /skillii-kit:run groups -->

<!-- skillii-kit:run shrink-hook -->
Recorded run of `python shrink.py` (29 Nov 2026):

```text
4,096 weights, average size 0.0161
weight 1: -0.0157 -> 16-bit -0.0157, 8-bit -0.0159, 4-bit -0.0180
16-bit: 8,192 bytes of weights, average error 0.02%
8-bit: 4,096 bytes of weights, average error 0.84%
4-bit: 2,048 bytes of weights, average error 14.00%
8.2B weights: 16.4 GB at 16-bit, 8.2 GB at 8-bit, 4.1 GB at 4-bit
```

This lab makes no paid request.
<!-- /skillii-kit:run shrink-hook -->
