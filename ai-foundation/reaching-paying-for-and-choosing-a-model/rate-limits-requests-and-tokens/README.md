# LLM Rate Limits: Requests vs Tokens per Minute

Course: AI Foundation · Section: Reaching, paying for and choosing a model

The lab from the SKILLii lesson video *LLM Rate Limits: Requests vs Tokens per Minute*. It sends two real requests to
one model and prints, for each, the rate-limit meters the API returns in the response headers: how many requests are
left of the limit, and how many input tokens and output tokens are left of theirs.

- **`meters.py`** sends a short request and then a long one (one sentence repeated 600 times) to Claude Haiku 5.5,
  with thinking off and at most 10 output tokens. It reads each response through the SDK's `with_raw_response`, so
  it can print the token counts from the response's own usage and the `anthropic-ratelimit-requests-*`,
  `anthropic-ratelimit-input-tokens-*` and `anthropic-ratelimit-output-tokens-*` headers: what is left, and the limit.
  Last, it prints what the two requests cost together. The client never retries (`max_retries=0`).

The limits you see depend on your own organization, so your numbers will differ from the recorded run.

The price in `prices.py` is Claude Haiku 5.5's, for prompts up to 100,000 tokens, as of 29 November 2026.
[Check the pricing page](https://platform.claude.com/docs/en/about-claude/pricing) before relying on it.

| Script | What it shows | Cost to run |
|---|---|---|
| `meters.py` | Two rate-limit meters on one call: requests, and tokens (input and output) | under a tenth of a cent (the recorded run below prints its cost) |

## Run it

```
pip install anthropic
export ANTHROPIC_API_KEY=...   # your own key
python meters.py
```

## Recorded run

<!-- skillii-kit:run meters -->
Recorded run of `python meters.py` (29 Nov 2026):

```text
short request: 15 input tokens, 4 output tokens
requests left: 12999 of 13000
input tokens left: 10000000 of 10000000
output tokens left: 2000000 of 2000000
long request: 7815 input tokens, 4 output tokens
requests left: 12999 of 13000
input tokens left: 9997000 of 10000000
output tokens left: 2000000 of 2000000
cost: $0.000787
```

One run cost $0.000787 at the prices in the code.
<!-- /skillii-kit:run meters -->
