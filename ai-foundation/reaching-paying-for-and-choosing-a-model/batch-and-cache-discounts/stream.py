# One request, three ways: wait for the whole answer, stream it, and stream a shorter one.
import time

import anthropic
from prices import HAIKU, cost

MODEL = "claude-haiku-5-5"
client = anthropic.Anthropic(max_retries=0)  # reads ANTHROPIC_API_KEY; never retries
ASK = dict(model=MODEL, max_tokens=2000, thinking={"type": "disabled"})  # no thinking: text first

LONG = "Write a story about a lighthouse keeper, about 900 words."
SHORT = "Write a story about a lighthouse keeper, about 100 words."

# Count a prompt first: it is free, and it opens the connection, so no timed call pays for that
client.messages.count_tokens(model=MODEL, messages=[{"role": "user", "content": SHORT}])


def whole(prompt):
    """Wait for the whole answer: there is nothing to show until all of it is here."""
    start = time.perf_counter()
    reply = client.messages.create(**ASK, messages=[{"role": "user", "content": prompt}])
    total = time.perf_counter() - start
    return reply.usage, total, total  # the first text arrives with the last


def streamed(prompt):
    """Stream the answer: each piece of text can be shown as it arrives."""
    start = time.perf_counter()
    first = None
    with client.messages.stream(**ASK, messages=[{"role": "user", "content": prompt}]) as stream:
        for _ in stream.text_stream:
            if first is None:
                first = time.perf_counter() - start
        usage = stream.get_final_message().usage
    return usage, first, time.perf_counter() - start


spent = 0.0
for label, ask, prompt in [
    ("not streamed", whole, LONG),
    ("streamed", streamed, LONG),
    ("streamed, shorter answer", streamed, SHORT),
]:
    usage, first, total = ask(prompt)
    spent += cost(HAIKU, usage.input_tokens, usage.output_tokens)
    print(f"{label}: {usage.output_tokens} out, first text {first:.2f} s, total {total:.2f} s")
print(f"cost: ${spent:.6f}")
