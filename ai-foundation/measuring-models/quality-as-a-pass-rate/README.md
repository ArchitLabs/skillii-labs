# How to Test an LLM: A Pass Rate, Not One Run

Course: AI Foundation · Section: Measuring models

The lab from the SKILLii lesson video *How to Test an LLM: A Pass Rate, Not One Run*. A model can give a different
answer to the same input, so one run that passed tells you little. This lab runs one test many times, checks every
reply with code, and reports the share that passed: a pass rate.

| Script | What it shows | Cost to run |
|---|---|---|
| `rate.py` | **One run or a pass rate?** With the Anthropic Python SDK, it asks Claude Haiku 4.5 to count every letter in four words (strawberry, mississippi, bookkeeper, abracadabra) and reply in JSON, five times per word: 20 requests. Python's `collections.Counter` counts the same letters exactly, and a reply passes only if every count matches. It prints each word's five results, whether the very first run passed, the pass rate over all 20 runs, and what the 20 requests cost | well under one cent |

Whatever the model answers is what the run prints: 20 passes out of 20 is a true result too. Run it again and the
rate may change; the code's counts never do.

Prices in `prices.py` are Claude Haiku 4.5's, as of 29 November 2026 —
[check the pricing page](https://platform.claude.com/docs/en/about-claude/pricing) before relying on them.

The script creates nothing and leaves nothing to tidy up.

## Run it

```
pip install anthropic
export ANTHROPIC_API_KEY=...   # your own key
python rate.py
```

## Recorded run

<!-- skillii-kit:run rate -->
Recorded run of `python rate.py` (29 Nov 2026):

```text
test: count every letter of a word, reply in JSON; code checks each reply
word         five runs                 passed
strawberry   pass pass pass pass pass  5/5
mississippi  pass pass pass pass pass  5/5
bookkeeper   fail pass pass pass pass  4/5
abracadabra  pass pass pass pass pass  5/5
just the first run: pass
pass rate: 19 of 20 runs = 95%
cost: $0.005065
```

One run cost $0.005065 at the prices in the code.
<!-- /skillii-kit:run rate -->
