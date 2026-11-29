# What leaves your machine when you call a model: each request carries the whole conversation.
import json

import anthropic
from prices import cost

MODEL = "claude-opus-5-5"
NOTE = "Our Q3 launch is code-named Project Falcon. Keep it internal. Reply OK."
QUESTION = "Suggest a name for a team lunch. One line."
MARK = b"Project Falcon"

# Keep every HTTP request the SDK sends, as it leaves this machine
sent = []
http_client = anthropic.DefaultHttpxClient(event_hooks={"request": [sent.append]})
client = anthropic.Anthropic(http_client=http_client)  # reads ANTHROPIC_API_KEY


def send(n, messages):
    reply = client.messages.create(model=MODEL, max_tokens=200, messages=messages)
    request = sent[-1]
    data = request.read()
    roles = ", ".join(m["role"] for m in json.loads(data)["messages"])
    print(f"request {n}: {request.method} {request.url.host}{request.url.path}")
    print(f"request {n} body: {len(data)} bytes, roles: {roles}, carries Project Falcon: {MARK in data}")
    return reply


# Turn 1: the internal note goes out
history = [{"role": "user", "content": NOTE}]
first = send(1, history)
answer = "".join(block.text for block in first.content if block.type == "text")

# Turn 2: an unrelated question, sent with the whole history
history.append({"role": "assistant", "content": answer})
history.append({"role": "user", "content": QUESTION})
second = send(2, history)

print(f"input tokens: {first.usage.input_tokens} then {second.usage.input_tokens}")
total_in = first.usage.input_tokens + second.usage.input_tokens
total_out = first.usage.output_tokens + second.usage.output_tokens
print(f"cost: ${cost(total_in, total_out):.6f}")
