# Cut LLM Latency and Cost: Streaming, Batch and Caching

Course: AI Foundation · Section: Reaching, paying for and choosing a model

The labs from the SKILLii lesson video *Cut LLM Latency and Cost: Streaming, Batch and Caching*. Each one talks to
Claude with the Anthropic Python SDK, reads the token counts the response reports in `usage`, and prices them.

Prices in `prices.py` are Claude Haiku 5.5's and Claude Opus 5.5's, as of 29 November 2026 —
[check the pricing page](https://platform.claude.com/docs/en/about-claude/pricing) before relying on them.

| Script | What it shows | Cost to run |
|---|---|---|
| `stream.py` | One request three ways, on Claude Haiku 5.5: wait for the whole answer, stream it, and stream a shorter answer. Each line shows when the first text arrived and when the answer was complete | about $0.002 |
| `cache.py` | The same long instructions (`team-style-guide.md`) sent twice to Claude Opus 5.5 with prompt caching: the first request writes the cache, the second reads it. Then the guide's tokens priced as plain input, as a cache write and as a cache read | about $0.02 |

Each script prints what its own run cost on its last line.

## Run it

```
pip install anthropic
export ANTHROPIC_API_KEY=...   # your own key
python stream.py
python cache.py
```

Your times will differ from run to run: they are measured on your machine, so they include the network. `cache.py`
puts the time on the guide's first line, so every run starts with an empty cache.

## Recorded run

<!-- skillii-kit:run stream -->
Recorded run of `python stream.py` (29 Nov 2026):

```text
not streamed: 1401 out, first text 10.18 s, total 10.18 s
streamed: 1443 out, first text 0.71 s, total 11.20 s
streamed, shorter answer: 208 out, first text 1.44 s, total 3.47 s
cost: $0.001534
```

One run cost $0.001534 at the prices in the code.
<!-- /skillii-kit:run stream -->

<!-- skillii-kit:run cache -->
Recorded run of `python cache.py` (29 Nov 2026):

```text
request 1: cache write 3091, cache read    0, input 18, $0.016547
request 2: cache write    0, cache read 3091, input 18, $0.001670
3091 tokens as plain input: $0.012364
3091 tokens written to cache: $0.015455
3091 tokens read from cache: $0.000618
cost: $0.018217
```

One run cost $0.018217 at the prices in the code.
<!-- /skillii-kit:run cache -->
