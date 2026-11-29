# 4 Ways to Run an AI Model: App, API, Cloud, Own GPUs

Course: AI Foundation · Section: What runs underneath

The lab from the SKILLii lesson video *4 Ways to Run an AI Model: App, API, Cloud, Own GPUs*. It sends one short
question to one provider in two request formats, and shows that both reach the same model.

- **`route.py`** asks Claude Opus 5.5 "What is 12 x 12?" twice. The first request uses the Claude API's own format
  (`/v1/messages`) through the Anthropic Python SDK. The second uses the OpenAI-style format (`/v1/chat/completions`),
  sent with plain Python's `urllib` so the path and the body are on screen. That is the path and body shape a
  self-hosted vLLM server also accepts, and Anthropic offers it as a compatibility layer that it describes as meant for testing and
  comparing models. The script prints both answers, the tokens each response reports, and what the two requests cost
  together.

The price in `prices.py` is Claude Opus 5.5's, as of 29 November 2026.
[Check the pricing page](https://platform.claude.com/docs/en/about-claude/pricing) before relying on it.
For the same OpenAI-style call made with the OpenAI SDK, see Anthropic's
[OpenAI SDK compatibility](https://platform.claude.com/docs/en/cli-sdks-libraries/libraries/openai-sdk) page; for a
vLLM server, see vLLM's [Quickstart](https://docs.vllm.ai/en/stable/getting_started/quickstart.html).

| Script | What it shows | Cost to run |
|---|---|---|
| `route.py` | One model reached in two request formats: both answers, their tokens, the cost | well under one cent on a typical run (two short paid replies; the recorded run below prints its cost) |

## Run it

```
pip install anthropic
export ANTHROPIC_API_KEY=...   # your own key
python route.py
```

The token counts and the cost can change from run to run.

## Recorded run

<!-- skillii-kit:run route -->
Recorded run of `python route.py` (29 Nov 2026):

```text
Claude API format, api.anthropic.com/v1/messages: 144
OpenAI-style format, api.anthropic.com/v1/chat/completions: 144
Claude API format tokens: 25 in, 3 out
OpenAI-style format tokens: 25 in, 3 out
cost: $0.000320
```

One run cost $0.00032 at the prices in the code.
<!-- /skillii-kit:run route -->
