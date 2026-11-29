# One question to one provider, in two request formats: the Claude API's own and the OpenAI style.
import json
import os
import urllib.request

import anthropic
from prices import cost

QUESTION = "What is 12 x 12? Reply with the number only."
MODEL = "claude-opus-5-5"

# 1. The Claude API's own format, through the Anthropic Python SDK
client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY
native = client.messages.create(
    model=MODEL,
    max_tokens=1000,
    messages=[{"role": "user", "content": QUESTION}],
)
native_answer = "".join(block.text for block in native.content if block.type == "text").strip()

# 2. The OpenAI-style format: the path and body shape that a vLLM server also accepts
URL = "https://api.anthropic.com/v1/chat/completions"
body = {"model": MODEL, "max_tokens": 1000, "messages": [{"role": "user", "content": QUESTION}]}
request = urllib.request.Request(
    URL,
    data=json.dumps(body).encode(),
    headers={"x-api-key": os.environ["ANTHROPIC_API_KEY"], "content-type": "application/json"},
)
with urllib.request.urlopen(request) as response:
    reply = json.load(response)
openai_answer = reply["choices"][0]["message"]["content"].strip()

n, o = native.usage, reply["usage"]
print(f"Claude API format, {client.base_url.host}/v1/messages: {native_answer}")
print(f"OpenAI-style format, {URL.removeprefix('https://')}: {openai_answer}")
print(f"Claude API format tokens: {n.input_tokens} in, {n.output_tokens} out")
print(f"OpenAI-style format tokens: {o['prompt_tokens']} in, {o['completion_tokens']} out")
total_in = n.input_tokens + o["prompt_tokens"]
total_out = n.output_tokens + o["completion_tokens"]
print(f"cost: ${cost(total_in, total_out):.6f}")
