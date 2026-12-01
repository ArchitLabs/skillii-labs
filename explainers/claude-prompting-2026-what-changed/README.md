# Claude Prompt Engineering in 2026: What Changed

The lab from the SKILLii explainer *Claude Prompt Engineering in 2026: What Changed*.

`changes.py` uses the Anthropic Python SDK to send four kinds of request to Claude Opus 5.5:

- **(a) A prefilled last assistant turn**, the old way to force JSON. It prints the API's own error.
- **(b) A manual thinking budget** (`thinking: {"type": "enabled", "budget_tokens": ...}`). It prints the API's own
  error.
- **(c) Effort, what replaces the budget**: the same counting question at `output_config.effort` low, then high. For
  each it prints the output tokens, how many of them were thinking, and the answer beside the one Python works out.
- **(d) Structured outputs, what replaces prefill for JSON**: `output_config.format` with a JSON schema. The script
  parses the reply with `json.loads` and prints the fields.

The replies start with thinking blocks, so the script picks the text block by its `type`, never by position. It sends
no `temperature`, `top_p` or `top_k`. The requests that return an error are not charged; the others print what they
cost, from each reply's own token counts and the prices in `prices.py`.

Prices in `prices.py` are Claude Opus 5.5's, as of 1 December 2026:
[check the models overview](https://platform.claude.com/docs/en/models/overview) before relying on them. What changed
is described in Anthropic's [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
and the [Claude Opus 5.5 migration guide](https://platform.claude.com/docs/en/models/opus-5-5/migration-guide).

| Script | What it shows | Cost to run |
|---|---|---|
| `changes.py` | Prefill and a thinking budget rejected; effort low and high; JSON through structured outputs | a few cents on a typical run (three paid replies; the recorded run below prints its cost) |

## Run it

```
pip install "anthropic>=2.0.0"
export ANTHROPIC_API_KEY=...   # your own key
python changes.py
```

The model decides how much to think on each request, so your token counts and cost will differ from run to run.

## Recorded run

<!-- skillii-kit:run what-changed -->
Recorded run of `python changes.py` (1 Dec 2026):

```text
(a) prefill: 400 invalid_request_error
    This model does not support assistant message prefill. The conversation must end with a user
    message.
(b) budget_tokens: 400 invalid_request_error
    "thinking.type.enabled" is not supported for this model. Use "thinking.type.adaptive" and
    "output_config.effort" to control thinking behavior.
(c) effort low: output 39 tokens (thinking 36), answer 300 (Python: 300)
(c) effort high: output 49 tokens (thinking 46), answer 300 (Python: 300)
(d) output_config.format: name=Priya Shah, plan=Team, demo_requested=True
total cost: $0.003740
```

One run cost $0.00374 at the prices in the code.
<!-- /skillii-kit:run what-changed -->
