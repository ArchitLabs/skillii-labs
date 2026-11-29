# Closed weights: reach a model only through its provider's API, and pay for each request.
import anthropic
from prices import cost

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY
MODEL = "claude-opus-5-5"

reply = client.messages.create(
    model=MODEL,
    max_tokens=1000,
    messages=[{"role": "user", "content": "What is 17 x 23? Reply with the number only."}],
)
answer = "".join(b.text for b in reply.content if b.type == "text").strip()
usage = reply.usage

print(f"closed weights: {MODEL}, reached at {client.base_url.host}")
print(f"answer: {answer}")
print(f"tokens: {usage.input_tokens} in, {usage.output_tokens} out")
print(f"cost: ${cost(usage.input_tokens, usage.output_tokens):.6f}")
