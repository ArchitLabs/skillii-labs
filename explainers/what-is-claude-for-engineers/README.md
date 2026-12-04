# What Is Claude? Chat, Claude Code and API for Engineers

The lab from the SKILLii explainer *What Is Claude? Chat, Claude Code and API for Engineers*.

`first_call.py` is the smallest program that uses Claude through the API. With the Anthropic Python SDK it sends one
message to Claude Opus 5.5 and prints:

- the model that answered;
- the token counts the reply reports (`usage.input_tokens` and `usage.output_tokens`);
- what the request cost, worked out from those counts and the prices in `prices.py`;
- the reply's text.

Claude Opus 5.5 can start a reply with thinking blocks, so the script joins only the blocks whose `type` is `text`.
The script makes one request and creates nothing else.

Prices in `prices.py` are Claude Opus 5.5's, as of 4 December 2026:
check the [pricing page](https://platform.claude.com/docs/en/about-claude/pricing) (Model pricing) before relying
on them.

| Script | What it shows | Cost to run |
|---|---|---|
| `first_call.py` | One message to Claude Opus 5.5: the reply, its token counts and its cost | one short reply; the recorded run prints its cost |

## Run it

```
pip install anthropic
export ANTHROPIC_API_KEY=...   # your own key, from the Claude Console
python first_call.py
```

It needs Python 3.10 or later. The model decides how much to think, so your token counts and cost will differ from
run to run.

## Recorded run

<!-- skillii-kit:run first-call -->
Recorded run of `python first_call.py` (4 Dec 2026):

```text
model: claude-opus-5-5
usage: 26 input tokens, 13 output tokens
cost: $0.000364
reply: Hello, how can I help you today?
```

One run cost $0.000364 at the prices in the code.
<!-- /skillii-kit:run first-call -->
