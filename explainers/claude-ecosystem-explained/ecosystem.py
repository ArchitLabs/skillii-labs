# One family, one API: the current Claude models from the Models API, then the same request to each.
# It prints two short blocks, each when its calls are done: the family, then every model's reply and the cost.
import time

import anthropic
from prices import cost

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY
FAMILY = ["claude-fable-5-2", "claude-opus-5-5", "claude-sonnet-5-5", "claude-haiku-5-5"]
ASK = "In eight words or fewer, what does MCP let Claude do?"
spent = 0.0

# 1. The family: each model as the Models API describes it. Reading a model's details costs nothing.
rows = ["the family, from the Models API:"]
for model_id in FAMILY:
    info = client.models.retrieve(model_id)
    rows.append(f"  {info.id:19}{info.display_name}")
print("\n".join(rows), flush=True)
time.sleep(3)  # hold the family on screen before the replies

# 2. The same request to every model: only the model id changes.
rows = [f"ask: {ASK}"]
for model_id in FAMILY:
    reply = client.messages.create(
        model=model_id,
        max_tokens=1000,
        messages=[{"role": "user", "content": ASK}],
    )
    text = " ".join(b.text for b in reply.content if b.type == "text")  # by type, never by position
    spent += cost(model_id, reply.usage)
    rows.append(f"  {reply.model:19}{reply.usage.output_tokens:>4} tokens  {' '.join(text.split())[:40]}")
rows.append(f"total cost: ${spent:.6f}")
print("\n".join(rows), flush=True)
