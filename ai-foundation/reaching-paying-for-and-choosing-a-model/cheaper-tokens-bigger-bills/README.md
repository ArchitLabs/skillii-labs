# Why Your AI Bill Grows as Tokens Get Cheaper

Course: AI Foundation · Section: Reaching, paying for and choosing a model

The lab from the SKILLii lesson video *Why Your AI Bill Grows as Tokens Get Cheaper*.

A feature's bill is tokens per task times price per token. `bill.py` holds the price per token still and changes only
the tokens per task. It uses the Anthropic Python SDK to give Claude Haiku 5.5 one small task (how many cups of chai
a tea stall sold, from its prices and its takings) three ways:

- **One call**: the whole task in one message, thinking off.
- **A chat that resends its history**: the same facts sent as three turns. Each request carries every earlier turn,
  so the input grows from turn to turn.
- **One call with thinking on** (high effort): the same message as the first. The thinking tokens are billed as output.

For each way it prints the input and output tokens from the response's `usage`, the answer the model gave, and what
the task cost at the same dated price. Python works out the right answer itself, so you can check each reply.

Prices in `prices.py` are Claude Haiku 5.5's, as of 29 November 2026:
[check the pricing page](https://platform.claude.com/docs/en/about-claude/pricing) before relying on them.

| Script | What it shows | Cost to run |
|---|---|---|
| `bill.py` | One task as one call, as a three-turn chat that resends its history, and as one call with thinking on, all at one price per token | well under one cent (five paid requests; the recorded run below prints its cost) |

The script prints what its own run cost on its last line.

## Run it

```
pip install anthropic
export ANTHROPIC_API_KEY=...   # your own key
python bill.py
```

The model's replies and its thinking vary from run to run, so your token counts and cost will differ.

## Recorded run

<!-- skillii-kit:run bill -->
Recorded run of `python bill.py` (29 Nov 2026):

```text
price on every call: $0.10 in, $0.50 out per million tokens
right answer (worked out by Python): 70
one call: 110 in, 85 out, 195 tokens, answer Let c be cup, $0.000053
chat turn 1: 66 in, 40 out
chat turn 2: 134 in, 69 out
chat turn 3: 227 in, 203 out
chat, history resent: 427 in, 312 out, 739 tokens, answer Let me check, $0.000199
thinking: 239 of 252 output tokens
one call, thinking on: 111 in, 252 out, 363 tokens, answer 70 cups of c, $0.000137
cost: $0.000389
```

One run cost $0.000389 at the prices in the code.
<!-- /skillii-kit:run bill -->
