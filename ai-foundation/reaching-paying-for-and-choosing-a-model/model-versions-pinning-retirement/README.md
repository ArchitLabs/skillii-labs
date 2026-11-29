# Same Model Name, Different Behavior: Pin Your Version

Course: AI Foundation · Section: Reaching, paying for and choosing a model

The lab from the SKILLii lesson video *Same Model Name, Different Behavior: Pin Your Version*.

`pin.py` asks the Anthropic API three things a platform engineer checks about the model names an application sends.

- **Which model a name reaches**: it looks up `claude-opus-4-5`, an alias, and `claude-opus-5-5`, a dateless model ID,
  with the Models API, and prints the model ID each one resolves to.
- **Where each pinned ID is in its life**: for `claude-opus-5-5` and `claude-opus-4-5-20251101` it prints the
  `lifecycle` stage (active, deprecated or retired) and the scheduled `retires_at` date the Models API reports.
- **What happens after retirement**: it sends one message to `claude-opus-4-1-20250805`, a retired model, and prints
  the status code and error type the API returns.

It uses the Anthropic Python SDK, calls only `api.anthropic.com`, and creates nothing. It sends no request that
generates tokens: two Models API lookups per part, and one message request that the API refuses.

| Script | What it shows | Cost to run |
|---|---|---|
| `pin.py` | An alias and a pinned ID resolved, two models' lifecycle and retirement, a retired model's error | nothing (no tokens generated) |

## Run it

```
pip install anthropic
export ANTHROPIC_API_KEY=...   # your own key
python pin.py
```

Lifecycle stages and retirement dates change over time, so a later run can print different values. The current
schedule is on the [model deprecations page](https://platform.claude.com/docs/en/about-claude/model-deprecations).

## Recorded run

<!-- skillii-kit:run pin -->
Recorded run of `python pin.py` (30 Nov 2026):

```text
asked claude-opus-4-5: got claude-opus-4-5-20251101
asked claude-opus-5-5: got claude-opus-5-5
claude-opus-5-5: active, retires_at None
claude-opus-4-5-20251101: deprecated, retires_at 2027-01-22
claude-opus-4-1-20250805: 404 not_found_error
```

This lab makes no paid request.
<!-- /skillii-kit:run pin -->
