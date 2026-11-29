# Batching in LLM Serving: One GPU, Many Users

Course: AI Foundation · Section: What runs underneath

The labs from the SKILLii lesson video *Batching in LLM Serving: One GPU, Many Users*. A server that writes for many
users at once puts their requests in one batch, so each step of the model makes a token for every request in it. A
fixed batch runs until its longest request is done. As
[Hugging Face's continuous-batching post](https://huggingface.co/blog/continuous_batching) puts it, "we remove
finished prompts from the batch as soon as they are done, and replace them with new chunked prompts that correspond to
incoming requests."

Both scripts take the same eight requests (A to H, writing 3, 8, 2, 5, 4, 7, 1 and 6 tokens, 36 in all) and a batch
that holds 4 at a time, and count the steps.

| Script | What it shows | Cost to run |
|---|---|---|
| `steps.py` | Continuous batching step by step: after each step where a request is done, which ones leave and which waiting ones join | free |
| `compare.py` | The steps, the tokens a step and the share of slots kept busy (tokens over steps x slots) one at a time, in a static batch of 4 and in a continuous batch of 4, then the step at which each request is done in the two batches | free |

The scripts use only Python itself: nothing to install, no network, no key. They create nothing and leave nothing to
tidy up. They are a counting model, not a timing: every step makes one token for every request in the batch, and the
scripts measure nothing on your machine and need no GPU. A real step takes time, and how long depends on what is in
the batch: as the [Sarathi-Serve paper](https://arxiv.org/abs/2403.02310) puts it, batching multiple requests "makes
it challenging to achieve both high throughput and low latency." Each script
pauses half a second before each line, so you can read the output one line at a time.

## Run it

```bash
python steps.py
python compare.py
```

Nothing in the scripts changes between runs, so the numbers are the same every time. Change `lengths` or `slots` to
try other requests and other batch sizes.

## Recorded run

<!-- skillii-kit:run steps -->
Recorded run of `python steps.py` (29 Nov 2026):

```text
start: A B C D in, E F G H waiting
after step 2: C done, E joins
after step 3: A done, F joins
after step 5: D done, G joins
after step 6: E and G done, H joins
after step 8: B done
after step 10: F done
after step 12: H done
```

This lab makes no paid request.
<!-- /skillii-kit:run steps -->

<!-- skillii-kit:run compare -->
Recorded run of `python compare.py` (29 Nov 2026):

```text
8 requests, 36 tokens to write, 4 slots
one at a time: 36 steps, 1.0 tokens a step, slots busy 100%
static batch of 4: 15 steps, 2.4 tokens a step, slots busy 60%
continuous batch of 4: 12 steps, 3.0 tokens a step, slots busy 75%
static, done at step: A8 B8 C8 D8 E15 F15 G15 H15 (average 11.5)
continuous, done at step: A3 B8 C2 D5 E6 F10 G6 H12 (average 6.5)
```

This lab makes no paid request.
<!-- /skillii-kit:run compare -->
