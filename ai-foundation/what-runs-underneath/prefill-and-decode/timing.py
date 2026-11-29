# Time three calls to one model: a short prompt, a long prompt, and a long answer.
import time

import anthropic
from prices import cost

MODEL = "claude-haiku-5-5"
client = anthropic.Anthropic(max_retries=0)  # reads ANTHROPIC_API_KEY; never retries

SHORT = "Reply with the word OK only."
LONG = "The quick brown fox jumps over the lazy dog. " * 5000 + SHORT
COUNT = "Count from 1 to 400, separated by spaces. Reply with the numbers only."

# How big the long prompt is, counted before it is sent
size = client.messages.count_tokens(model=MODEL, messages=[{"role": "user", "content": LONG}])
print(f"long prompt: {size.input_tokens} tokens")


def timed(prompt):
    """Stream one answer: its usage, the seconds to its first token, and the seconds in total."""
    start = time.perf_counter()
    first = None
    with client.messages.stream(
        model=MODEL,
        max_tokens=2000,
        thinking={"type": "disabled"},  # so the first token is the answer's
        messages=[{"role": "user", "content": prompt}],
    ) as stream:
        for _ in stream.text_stream:
            if first is None:
                first = time.perf_counter() - start
        usage = stream.get_final_message().usage
    return usage, first, time.perf_counter() - start


total = 0.0
for label, prompt in [
    ("short prompt, short answer", SHORT),
    ("long prompt, short answer", LONG),
    ("short prompt, long answer", COUNT),
]:
    usage, first, whole = timed(prompt)
    total += cost(usage.input_tokens, usage.output_tokens)
    print(f"{label}: {usage.input_tokens} in, {usage.output_tokens} out, "
          f"first token {first:.2f} s, total {whole:.2f} s")
print(f"cost: ${total:.6f}")
