# Prefill vs Decode: How LLM Inference Works

Course: AI Foundation · Section: What runs underneath

The lab from the SKILLii lesson video *Prefill vs Decode: How LLM Inference Works*. It times three streamed calls to
one model and prints, for each, how long the first token took and how long the whole answer took.

- **`timing.py`** first counts the tokens in a long prompt (about 5,000 copies of one sentence). Then it streams three
  requests to Claude Haiku 5.5, with thinking turned off so the first token is the answer's:
  1. a short prompt that asks for a one-word answer;
  2. the long prompt, asking for the same one-word answer;
  3. a short prompt that asks for a long answer (counting from 1 to 400).

  For each it prints the tokens in and out, the seconds to the first token and the seconds in total, then what the
  three requests cost together. Compare 1 with 2 to see what a longer prompt changes, and 1 with 3 to see what a
  longer answer changes.

The times are measured from this machine, so they include the network and any wait at the provider as well as the
model's own work. They change from run to run.

The price in `prices.py` is Claude Haiku 5.5's, for prompts up to 100,000 tokens, as of 29 November 2026.
[Check the pricing page](https://platform.claude.com/docs/en/about-claude/pricing) before relying on it.

| Script | What it shows | Cost to run |
|---|---|---|
| `timing.py` | Time to the first token and total time for a short prompt, a long prompt and a long answer | about one cent or less (the long prompt is most of it; the recorded run below prints its cost) |

## Run it

```
pip install anthropic
export ANTHROPIC_API_KEY=...   # your own key
python timing.py
```

## Recorded run

<!-- skillii-kit:run timing -->
Recorded run of `python timing.py` (29 Nov 2026):

```text
long prompt: 90018 tokens
short prompt, short answer: 16 in, 4 out, first token 0.71 s, total 0.71 s
long prompt, short answer: 90016 in, 4 out, first token 1.60 s, total 1.60 s
short prompt, long answer: 33 in, 801 out, first token 1.54 s, total 3.58 s
cost: $0.009411
```

One run cost $0.009411 at the prices in the code.
<!-- /skillii-kit:run timing -->
