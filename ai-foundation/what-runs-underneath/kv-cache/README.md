# KV Cache Explained: Why LLM Memory Grows Per Token

Course: AI Foundation · Section: What runs underneath

The labs from the SKILLii lesson video *KV Cache Explained: Why LLM Memory Grows Per Token*. While a model writes, it
keeps a key and a value for every earlier token, in every layer, so it does not work them out again at each step.
That store is the KV cache. As
[Hugging Face's guide](https://huggingface.co/docs/transformers/llm_tutorial_optimization) puts it, "The length of the
key-value cache on the other hand is increased by one at every decoding step."

Both scripts work out the cache's size from one open-weight model's published settings: Qwen3-8B's
[config.json](https://huggingface.co/Qwen/Qwen3-8B/blob/main/config.json) (36 layers, 32 query heads, 8 key-value
heads, 128 numbers in each key and each value, stored in bfloat16 at 2 bytes a number) and its native context length
of 32,768 tokens, from its [model card](https://huggingface.co/Qwen/Qwen3-8B).

| Script | What it shows | Cost to run |
|---|---|---|
| `grow.py` | The cache for one token, then for 1,000, 2,000 and 32,768 tokens, and for 10 conversations at once: it grows in a straight line with tokens and with users | free |
| `heads.py` | One full conversation's cache if every query head kept its own keys and values (multi-head), with Qwen3-8B's 8 shared key-value heads (grouped-query), and with a single shared one (multi-query) | free |

The scripts use only Python itself: nothing to install, no network, no key. They create nothing and leave nothing to
tidy up. They measure nothing on your machine and need no GPU: every number is worked out from the settings above.
A GB here is a billion bytes, and the sizes are the cache alone, not the model's weights. Each script pauses half a second before each line, so you can read the output one line at a time.

## Run it

```bash
python grow.py
python heads.py
```

Nothing in the scripts changes between runs, so the numbers are the same every time.

## Recorded run

<!-- skillii-kit:run grow -->
Recorded run of `python grow.py` (29 Nov 2026):

```text
one token: 2 x 36 x 8 x 128 x 2 = 147,456 bytes
1,000 tokens: 147,456,000 bytes (0.15 GB)
2,000 tokens: 294,912,000 bytes (0.29 GB)
32,768 tokens: 4,831,838,208 bytes (4.83 GB)
10 users x 32,768 tokens: 48.32 GB
```

This lab makes no paid request.
<!-- /skillii-kit:run grow -->

<!-- skillii-kit:run heads -->
Recorded run of `python heads.py` (29 Nov 2026):

```text
32 query heads, 8 key-value heads: 4 query heads share each one
32 key-value heads (multi-head): 19.33 GB
8 key-value heads (grouped-query, Qwen3-8B): 4.83 GB
1 key-value head (multi-query): 0.60 GB
grouped-query: 4x smaller; multi-query: 32x smaller
```

This lab makes no paid request.
<!-- /skillii-kit:run heads -->
