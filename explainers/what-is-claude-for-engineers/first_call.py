# Your first Claude API call, with the Anthropic Python SDK (pip install anthropic).
import os

import anthropic
from prices import cost

client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
MODEL = "claude-opus-5-5"
reply = client.messages.create(
    model=MODEL,
    max_tokens=1000,
    messages=[{"role": "user", "content": "Hello, Claude. Reply in one short sentence."}],
)

text = "".join(block.text for block in reply.content if block.type == "text").strip()
print(f"model: {reply.model}")
print(f"usage: {reply.usage.input_tokens} input tokens, {reply.usage.output_tokens} output tokens")
print(f"cost: ${cost(MODEL, reply.usage):.6f}")
print(f"reply: {text}")
