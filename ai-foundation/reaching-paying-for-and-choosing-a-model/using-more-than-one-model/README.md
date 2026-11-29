# Why Companies Use More Than One AI Model

Course: AI Foundation · Section: Reaching, paying for and choosing a model

The lab from the SKILLii lesson video *Why Companies Use More Than One AI Model*.

`route.py` sends the same five requests to a small model, Claude Haiku 5.5, and to a large one, Claude Opus 5.5.
Three requests are simple (a sum, sorting one support message, a capital city) and two are hard (counting the days
between two dates, and a counting puzzle). Python works out every right answer itself, so each reply is checked the
same way.

- **Every request to both models**: for each request it prints whether each model's reply holds the right answer, and
  what that call cost, from the input and output tokens in the response's own `usage` and the dated prices in
  `prices.py`.
- **The same calls, grouped three ways**: everything on the large model, everything on the small model, and
  **routed**, where a one-line rule sends the simple requests to the small model and the hard ones to the large model.
  For each it prints how many answers were right and what those calls cost together. The routed line also says how
  many requests, and how many tokens, were billed at the small model's lower rate.

No request is sent twice: the three groupings are the same calls, added up differently.

It uses the Anthropic Python SDK, calls only `api.anthropic.com`, and creates nothing.

Prices in `prices.py` are as of 30 November 2026:
[check the pricing page](https://platform.claude.com/docs/en/about-claude/pricing) before relying on them.

| Script | What it shows | Cost to run |
|---|---|---|
| `route.py` | Five requests on a small and a large model, then the cost and right answers of all-large, all-small and routed | a few cents at most (ten small paid requests; the recorded run below prints its cost) |

The script prints what its own run cost on its last line.

## Run it

```
pip install anthropic
export ANTHROPIC_API_KEY=...   # your own key
python route.py
```

The models' replies and token counts vary from run to run, so your results and cost may differ.

## Recorded run

<!-- skillii-kit:run route -->
Recorded run of `python route.py` (30 Nov 2026):

```text
per million tokens: haiku $0.10 in, $0.50 out; opus $4.00 in, $20.00 out
simple sum: haiku right $0.000005, opus right $0.000192
simple sort: haiku right $0.000007, opus right $0.001860
simple capital: haiku right $0.000007, opus right $0.000276
hard days: haiku right $0.000081, opus right $0.002028
hard count: haiku right $0.000097, opus right $0.001328
all on opus: 5 of 5 right, $0.005684
all on haiku: 5 of 5 right, $0.000197
routed: 5 of 5 right, $0.003375
  routed: 3 of 5 requests, 127 of 378 tokens at the lower rate
cost: $0.005881
```

One run cost $0.005881 at the prices in the code.
<!-- /skillii-kit:run route -->
