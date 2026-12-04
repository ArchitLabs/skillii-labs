# Claude Ecosystem Explained: Apps, Code, MCP and API

The lab from the SKILLii explainer *Claude Ecosystem Explained: Apps, Code, MCP and API*.

Every Claude surface (the apps, Cowork, Claude Code, the API) runs on one model family. `ecosystem.py` uses the
Anthropic Python SDK to show that family from the API side, in two steps:

1. **The family.** It asks the Models API for each current model (Claude Fable 5.2, Claude Opus 5.5, Claude Sonnet
   5.5 and Claude Haiku 5.5) and prints its id and display name. These calls are not part of the cost the script adds up.
2. **One request, four models.** It sends the same short question to each model with the same code; only the model id
   changes. For each reply it prints the model that answered, the output tokens it used and the start of its answer,
   then the total cost.

Replies can start with thinking blocks, so the script picks text by its `type`, never by position. Each reply is
priced from its own token counts and the prices in `prices.py`, and the script prints the total.

Prices in `prices.py` are as of 4 December 2026:
[check the models overview](https://platform.claude.com/docs/en/models/overview) or the
[pricing page](https://platform.claude.com/docs/en/about-claude/pricing) before relying on them.

| Script | What it shows | Cost to run |
|---|---|---|
| `ecosystem.py` | The current model family from the Models API; the same request answered by each model | well under one cent on a typical run; `max_tokens` keeps the most a run can cost under $0.10 (the recorded run below prints its cost) |

## Run it

```
pip install "anthropic>=2.0.0"
export ANTHROPIC_API_KEY=...   # your own key
python ecosystem.py
```

Each model decides how much to think, so your token counts, answers and cost will differ from run to run. Models
retire: if a model in `FAMILY` has retired by the time you run this, the
[deprecations page](https://platform.claude.com/docs/en/about-claude/model-deprecations) names its replacement.

## Recorded run

<!-- skillii-kit:run ecosystem -->
Recorded run of `python ecosystem.py` (5 Dec 2026):

```text
the family, from the Models API:
  claude-fable-5-2   Claude Fable 5.2
  claude-opus-5-5    Claude Opus 5.5
  claude-sonnet-5-5  Claude Sonnet 5.5
  claude-haiku-5-5   Claude Haiku 5.5
ask: In eight words or fewer, what does MCP let Claude do?
  claude-fable-5-2     58 tokens  Connect to external tools, data sources,
  claude-opus-5-5      60 tokens  **Connect to external tools, data source
  claude-sonnet-5-5    62 tokens  Connect to external tools and data sourc
  claude-haiku-5-5     86 tokens  Connect to external tools, data, and ser
total cost: $0.004578
```

One run cost $0.004578 at the prices in the code.
<!-- /skillii-kit:run ecosystem -->
