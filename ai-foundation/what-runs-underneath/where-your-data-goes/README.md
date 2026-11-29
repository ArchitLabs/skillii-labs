# Where Does Your Data Go When You Call an AI API?

Course: AI Foundation · Section: What runs underneath

The lab from the SKILLii lesson video *Where Does Your Data Go When You Call an AI API?*. It shows what actually
leaves your machine when you call a hosted model: every request carries the whole conversation, including an
internal detail you mentioned turns ago.

- **`leave.py`** has a two-turn conversation with Claude Opus 5.5 through the Anthropic Python SDK. Turn 1 sends a
  made-up internal note ("Project Falcon"); turn 2 asks an unrelated question. An `httpx` request hook keeps each HTTP
  request as the SDK sends it, and the script prints where it went (method, host and path), the size of its body, the
  roles of the messages in it, and whether the note is in its bytes. It prints no headers, so your key is never shown.
  It then prints the input tokens each response reports and what the two requests cost together.

The price in `prices.py` is Claude Opus 5.5's, as of 29 November 2026.
[Check the pricing page](https://platform.claude.com/docs/en/about-claude/pricing) before relying on it.
What happens to the data once it arrives is set by the provider's policy: for the Claude API, see Anthropic's
[API and data retention](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention) page, and read
the equivalent page of any other provider before you send company data.

| Script | What it shows | Cost to run |
|---|---|---|
| `leave.py` | Two requests: where each went, its size, its messages, and that the turn-1 note rides along in turn 2 | well under one cent on a typical run (two short paid replies; the recorded run below prints its cost) |

## Run it

```
pip install anthropic
export ANTHROPIC_API_KEY=...   # your own key
python leave.py
```

The byte counts, the token counts and the cost can change from run to run.

## Recorded run

<!-- skillii-kit:run leave -->
Recorded run of `python leave.py` (29 Nov 2026):

```text
request 1: POST api.anthropic.com/v1/messages
request 1 body: 157 bytes, roles: user, carries Project Falcon: True
request 2: POST api.anthropic.com/v1/messages
request 2 body: 264 bytes, roles: user, assistant, user, carries Project Falcon: True
input tokens: 40 then 62
cost: $0.002988
```

One run cost $0.002988 at the prices in the code.
<!-- /skillii-kit:run leave -->
