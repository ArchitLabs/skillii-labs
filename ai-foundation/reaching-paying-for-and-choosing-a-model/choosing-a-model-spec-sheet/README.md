# How to Choose an LLM: Read the Spec Sheet

Course: AI Foundation · Section: Reaching, paying for and choosing a model

The lab from the SKILLii lesson video *How to Choose an LLM: Read the Spec Sheet*.

`compare.py` puts three candidate models side by side, first on paper and then on one real task.

- **The spec sheet**: for Claude Haiku 5.5, Claude Sonnet 5.5 and Claude Opus 5.5 it reads each model's context
  window (`max_input_tokens`) and maximum output (`max_tokens`) from the Models API, which is free, and prints them
  beside the dated price per million input and output tokens in `prices.py`.
- **The same prompt**: it sends every model one identical request, at the model's default settings, asking it to sort
  six messages sent to a shop's support inbox into **refund** or **delivery**. Each message comes with its right
  answer, so every model is checked the same way.

For each model it prints how many of the six it got right, how long the request took, the input and output tokens
from the response's own `usage`, what that one call cost, and what 1,000 such calls would cost at the same prices.

It uses the Anthropic Python SDK, calls only `api.anthropic.com`, and creates nothing.

Prices in `prices.py` are as of 30 November 2026:
[check the pricing page](https://platform.claude.com/docs/en/about-claude/pricing) before relying on them.

| Script | What it shows | Cost to run |
|---|---|---|
| `compare.py` | Three models' spec sheets, then the same task on each: right answers, time, tokens and cost | a few cents at most (three small paid requests; the recorded run below prints its cost) |

The script prints what its own run cost on its last line.

## Run it

```
pip install anthropic
export ANTHROPIC_API_KEY=...   # your own key
python compare.py
```

The models' answers, token counts and timings can vary from run to run, so your results and cost may differ.

## Recorded run

<!-- skillii-kit:run compare -->
Recorded run of `python compare.py` (30 Nov 2026):

```text
task: sort 6 support messages, the same prompt for every model
spec claude-haiku-5-5: window 1,000,000, max output 128,000, $0.10 in, $0.50 out per million
spec claude-sonnet-5-5: window 1,000,000, max output 128,000, $2.00 in, $10.00 out per million
spec claude-opus-5-5: window 1,000,000, max output 128,000, $4.00 in, $20.00 out per million
claude-haiku-5-5: 6 of 6 right in 1.47 s
  184 in, 201 out: $0.000119 a call, $0.12 per 1,000 calls
claude-sonnet-5-5: 6 of 6 right in 0.70 s
  184 in, 22 out: $0.000588 a call, $0.59 per 1,000 calls
claude-opus-5-5: 6 of 6 right in 1.42 s
  184 in, 72 out: $0.002176 a call, $2.18 per 1,000 calls
cost: $0.002883
```

One run cost $0.002883 at the prices in the code.
<!-- /skillii-kit:run compare -->
