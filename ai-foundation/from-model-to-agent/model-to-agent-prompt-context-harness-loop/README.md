# From LLM to AI Agent: What You Control Next

Course: AI Foundation · Section: From model to agent

The lab from the SKILLii lesson video *From LLM to AI Agent: What You Control Next*.

`agent.py` uses the Anthropic Python SDK to run one small task twice on Claude Opus 5.5: summarise two notes in one
sentence of exactly 12 words. Around the same model, it names the four things an engineer controls:

1. **The prompt**: what the model is told (the `system` prompt, `PROMPT`).
2. **The context**: what it knows for this call (the notes it is sent, `CONTEXT`).
3. **The harness**: what it is allowed to do (one tool, `count_words`, run by this script).
4. **The loop**: how its work is checked, and when it stops (the word-count check and `MAX_REQUESTS`).

The first run is **one call**: the prompt and the context, one request, no tool and no loop. The second run is a
small **agent**: the same prompt and context, plus the tool and a loop. When the model asks for `count_words`, the
script runs it and sends the count back; when the model replies with a sentence, the script counts its words, and
if the count is wrong it says so and goes round again, up to six requests.

For each run the script prints the sentence, whether it passed the check, how many requests it made, how long it
took and what it cost, from each response's own token counts and the prices in `prices.py` (Claude Opus 5.5, as of
30 November 2026: [check the pricing page](https://platform.claude.com/docs/en/about-claude/pricing) before relying
on them). The idea comes from Anthropic's [Building effective agents](https://www.anthropic.com/research/building-effective-agents):
agents are typically LLMs using tools in a loop, based on feedback from their environment, and they often trade
latency and cost for better task performance.

| Script | What it shows | Cost to run |
|---|---|---|
| `agent.py` | One task as one model call, then as an agent with a tool and a checking loop | under a cent on a typical run (two to seven paid requests; the recorded run below prints its cost) |

## Run it

```
pip install anthropic
export ANTHROPIC_API_KEY=...   # your own key
python agent.py
```

The sentences, the counts, the times and the cost will differ on your run.

## Recorded run

<!-- skillii-kit:run agent -->
Recorded run of `python agent.py` (30 Nov 2026):

```text
task: the notes in one sentence of exactly 12 words
one call: Agents are LLMs looping with tools, trading latency and cost for performance.
one call check: 12 words, pass; requests 1, time 2.0 s, cost $0.003704
agent: Agents are LLMs looping with tools, trading latency and cost for performance.
agent check: 12 words, pass; requests 2, time 2.9 s, cost $0.008420
total cost: $0.012124
```

One run cost $0.012124 at the prices in the code.
<!-- /skillii-kit:run agent -->
