# Do You Need an LLM? Classic ML vs Foundation Models

Course: AI Foundation · Section: Reaching, paying for and choosing a model

The lab from the SKILLii lesson video *Do You Need an LLM? Classic ML vs Foundation Models*.

`inbox.py` does one small task three ways and puts the three side by side. The task: sort twelve messages sent to a
shop's support inbox into **refund** or **delivery**. Each message comes with its right answer, so every way is
checked the same way.

- **A rule**: a hand-written keyword check. No data and no model.
- **Classic machine learning**: a tiny model that learns one weight per word from twelve labelled examples, in plain
  Python, on your own computer.
- **A foundation model**: Claude Haiku 5.5 through the Anthropic Python SDK, given an instruction and no examples, one
  request per message.

For each way it prints how many of the twelve it got right, the first words of each message it got wrong, how long
it took, and what it cost. The model's cost comes from the token counts in each response's `usage` and the dated
price in `prices.py`.

Then it shows why the classic model scored as it did: for each message the rule got wrong, the learned weight of
every word that has one, and their sum. A message is sorted as refund when its sum is above 0.

Prices in `prices.py` are Claude Haiku 5.5's, as of 29 November 2026:
[check the pricing page](https://platform.claude.com/docs/en/about-claude/pricing) before relying on them.

| Script | What it shows | Cost to run |
|---|---|---|
| `inbox.py` | One sorting task done by a rule, by a small learned model and by a foundation model: right answers, time and cost, and the learned word weights behind the small model's answers | well under one cent (twelve small paid requests; the recorded run below prints its cost) |

The script prints what its own run cost on its `cost:` line, before the word weights.

## Run it

```
pip install anthropic
export ANTHROPIC_API_KEY=...   # your own key
python inbox.py
```

The rule and the classic model give the same answers on every run. The model's answers and timings can vary, so
your results and cost may differ.

## Recorded run

<!-- skillii-kit:run inbox -->
Recorded run of `python inbox.py` (30 Nov 2026):

```text
task: sort 12 new support messages into refund or delivery
rule: 8 of 12 right in 0.000014 s, $0.000000
  missed: Send back my | No refund needed | My order is | I was charged
classic ML: learned 55 word weights from 12 examples in 0.000084 s
classic ML: 11 of 12 right in 0.000031 s, $0.000000
  missed: My order is
foundation model: 12 of 12 right in 10.777399 s, $0.000170
  missed: none
model tokens: 1434 in, 54 out, at $0.10 and $0.50 per million
cost: $0.000170
classic ML word weights, on the rule's misses:
  Send back my: send -1, back +2, my -2, money +2, the +1, the +1, wrong +1, size +1, sum 5
  No refund needed: refund +2, when -1, my -2, order -2, will -1, be -1, delivered -1, sum -6
  My order is: my -2, order -2, is -1, the +1, wrong +1, it +1, back +2, sum 0
  I was charged: i +4, please +1, back +2, sum 7
```

One run cost $0.00017 at the prices in the code.
<!-- /skillii-kit:run inbox -->
