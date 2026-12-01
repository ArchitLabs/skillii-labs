# Migrate to Claude Opus 5.5: What Breaks and How

The lab from the SKILLii explainer *Migrate to Claude Opus 5.5: What Breaks and How*.

`migrate.py` uses the Anthropic Python SDK in three steps:

1. **Old habits, three models.** It sends the same small request to Claude Opus 4.6, Claude Opus 5 and Claude Opus
   5.5, each time with one setting that older code often carries: `thinking: {"type": "disabled"}`, a manual thinking
   budget (`budget_tokens`), forced tool use (`tool_choice` of type `tool`), a prefilled last assistant turn, and
   `temperature`. It prints a table of what each model returns (`ok` or the HTTP status), then the error message
   Claude Opus 5.5 gives for each request it rejects.
2. **The fixes, on Claude Opus 5.5.** Effort in place of a thinking setting (no `thinking` field, no `temperature`);
   `tool_choice` `auto` with a strict tool and a prompt that says when the tool applies; structured outputs
   (`output_config.format`) in place of a prefill, parsed with `json.loads`.
3. **Re-run your evals.** Five questions whose answers Python works out, each asked at effort `low`, `medium` and
   `high`. For each level it prints how many answers match and how many output tokens the five replies used.

Replies from Claude Opus 5.5 can start with thinking blocks, so the script picks text and tool calls by their `type`,
never by position. Requests that return an error are not charged; the others are priced from each reply's own token
counts and the prices in `prices.py`, and the script prints the total. The script prints its report in four short
blocks (the table, Claude Opus 5.5's messages cut to their first sentence, the fixes, the eval), each when its calls
are done. It hides the SDK's warning
that `budget_tokens` is deprecated on Claude Opus 4.6; the table shows what that request returns.

Prices in `prices.py` are as of 1 December 2026:
[check the pricing page](https://platform.claude.com/docs/en/about-claude/pricing) before relying on them. The changes
are described in Anthropic's
[What's new in Claude Opus 5.5](https://platform.claude.com/docs/en/models/opus-5-5/whats-new-opus-5-5) and
[Claude Opus 5.5 migration guide](https://platform.claude.com/docs/en/models/opus-5-5/migration-guide); which models
are active and when older ones retire is on [Model deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations).

| Script | What it shows | Cost to run |
|---|---|---|
| `migrate.py` | Five old request settings on three models; the fixes on Claude Opus 5.5; a five-question eval at three effort levels | a few cents on a typical run; `max_tokens` keeps the most a run can cost under $1 (the recorded run below prints its cost) |

## Run it

```
pip install "anthropic>=2.0.0"
export ANTHROPIC_API_KEY=...   # your own key
python migrate.py
```

The model decides how much to think on each request, so your token counts, eval scores and cost will differ from run
to run. Models retire: if a model in `MODELS` has retired by the time you run this, the
[deprecations page](https://platform.claude.com/docs/en/about-claude/model-deprecations) names its replacement.

## Recorded run

<!-- skillii-kit:run migrate -->
Recorded run of `python migrate.py` (1 Dec 2026):

```text
request                 claude-opus-4-6  claude-opus-5    claude-opus-5-5
thinking disabled       ok               ok               400
thinking budget_tokens  ok               400              400
tool_choice tool        ok               ok               400
prefill                 400              400              400
temperature             400              400              400
what claude-opus-5-5 says:
thinking disabled       "thinking.type.disabled" is not supported for this model.
thinking budget_tokens  "thinking.type.enabled" is not supported for this model.
tool_choice tool        tool_choice: type "tool" and "any" are not supported for this model.
prefill                 This model does not support assistant message prefill.
temperature             temperature: Extra inputs are not permitted
fix thinking: effort low, answer Paris, output 5 tokens
fix tool_choice: stop_reason tool_use, tool call get_weather {"city": "Paris"}
fix prefill: output_config.format, country=France, capital=Paris
eval effort low: 5/5 correct, 302 output tokens
eval effort medium: 5/5 correct, 372 output tokens
eval effort high: 5/5 correct, 367 output tokens
total cost: $0.035628
```

One run cost $0.035628 at the prices in the code.
<!-- /skillii-kit:run migrate -->
