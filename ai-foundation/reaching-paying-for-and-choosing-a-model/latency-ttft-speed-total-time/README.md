# LLM Latency: 3 Numbers to Watch, From TTFT Up

Course: AI Foundation · Section: Reaching, paying for and choosing a model

The lab from the SKILLii lesson video *LLM Latency: 3 Numbers to Watch, From TTFT Up*. It streams three answers from
one model and times each one: the seconds to the first token, the speed once the answer has started, and the seconds
in total.

- **`clock.py`** first opens the connection with a free token count, so no timed call carries the connection set-up.
  Then it streams three requests to Claude Haiku 5.5:
  1. a long answer (counting from 1 to 400) with thinking off. It prints the time to the first token, the output
     tokens and the total time, then two speeds: tokens per second after the first token, and tokens per second over
     the whole request (the way Artificial Analysis measures output speed);
  2. a shorter answer (counting from 1 to 150). It works out first token + tokens / speed from the first answer's
     numbers and this answer's token count, then prints the measured times beside it;
  3. a multiplication question with thinking on. The first token that arrives is a thinking token, so it prints the
     time to the first token, the time to the first answer token and the total time.

  Last, it prints what the three requests cost together.

The times are measured from this machine, so they include the network and any wait at the provider as well as the
model's own work. They change from run to run. With thinking on, the model decides for itself how much to think, so
your thinking time will differ from the recorded run.

The price in `prices.py` is Claude Haiku 5.5's, for prompts up to 100,000 tokens, as of 29 November 2026.
[Check the pricing page](https://platform.claude.com/docs/en/about-claude/pricing) before relying on it.

| Script | What it shows | Cost to run |
|---|---|---|
| `clock.py` | Time to the first token, output speed and total time, and how they fit together | under a tenth of a cent (the recorded run below prints its cost) |

## Run it

```
pip install anthropic
export ANTHROPIC_API_KEY=...   # your own key
python clock.py
```

## Recorded run

<!-- skillii-kit:run clock -->
Recorded run of `python clock.py` (29 Nov 2026):

```text
long answer: first token 1.02 s, 801 tokens, total 3.02 s
speed after the first token: 399 tokens/s
speed over the whole request: 265 tokens/s
first token + tokens / speed: 1.02 s + 301 / 399 tokens/s = 1.77 s
short answer: first token 0.61 s, 301 tokens, total 1.37 s
thinking on: first token 1.35 s, first answer token 2.33 s, total 2.33 s
cost: $0.000695
```

One run cost $0.000695 at the prices in the code.
<!-- /skillii-kit:run clock -->
