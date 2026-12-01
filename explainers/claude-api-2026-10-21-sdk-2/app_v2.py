# The same app, upgraded to Anthropic Python SDK 2.x, which sends API version 2026-10-21.
import os

import anthropic
from anthropic.types import MessageParam
from prices import cost

client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
MODEL = "claude-opus-5-5"
QUESTION = "Name one prime number between 10 and 20. Reply with the number only."
print(f"anthropic SDK {anthropic.__version__}")
spent, sent = 0.0, None


def step(label, work):
    try:
        print(f"{label}: {work()}")
    except Exception as err:  # print the real error, then go on to the next step
        print(f"{label}: {type(err).__name__}: {err}")


def build():  # 1. fixed: write the message as a dict; MessageParam stays as its annotation
    message: MessageParam = {"role": "user", "content": QUESTION}
    return f"ok, role={message['role']}"


def ask():  # 2. unchanged: the same request, now sent as 2026-10-21
    global spent, sent
    raw = client.messages.with_raw_response.create(
        model=MODEL,
        max_tokens=1000,
        messages=[{"role": "user", "content": QUESTION}],
    )
    reply, sent = raw.parse(), raw.http_response.request.headers
    spent += cost(reply.usage.input_tokens, reply.usage.output_tokens)
    return "reply " + "".join(b.text for b in reply.content if b.type == "text").strip()


def headers():  # 3. what the SDK sent: the API version, and which header carried the key
    if sent is None:
        return "no request was sent"
    where = [name for name in ("x-api-key", "authorization") if name in sent]
    return f"anthropic-version {sent['anthropic-version']}, key sent in {', '.join(where)}"


step("1 message", build)
step("2 request", ask)
step("3 headers", headers)
print(f"total cost: ${spent:.6f}")
