# Stream answers and time them: the first token, the speed after it, and the total.
import time

import anthropic
from prices import cost

MODEL = "claude-haiku-5-5"
client = anthropic.Anthropic(max_retries=0)  # reads ANTHROPIC_API_KEY; never retries

COUNT = "Count from 1 to {n}, separated by spaces. Reply with the numbers only."
MATH = "What is 73,846 times 59,217? Reply with only the number."


def timed(prompt, thinking):
    """Stream one answer. Return its usage and three times: first token, first answer token, total."""
    start = time.perf_counter()
    first = first_answer = None
    with client.messages.stream(
        model=MODEL,
        max_tokens=4000,
        thinking=thinking,
        messages=[{"role": "user", "content": prompt}],
    ) as stream:
        for event in stream:
            if event.type in ("thinking", "text") and first is None:
                first = time.perf_counter() - start
            if event.type == "text" and first_answer is None:
                first_answer = time.perf_counter() - start
        usage = stream.get_final_message().usage
    return usage, first, first_answer, time.perf_counter() - start


# Open the connection first (counting tokens is free), so no timed call carries its set-up
client.messages.count_tokens(model=MODEL, messages=[{"role": "user", "content": MATH}])
spent = 0.0

# 1. A long answer, thinking off: the three numbers
OFF = {"type": "disabled"}
usage, first, _, total = timed(COUNT.format(n=400), OFF)
spent += cost(usage.input_tokens, usage.output_tokens)
tokens = usage.output_tokens
print(f"long answer: first token {first:.2f} s, {tokens} tokens, total {total:.2f} s")
speed = round(tokens / (total - first))  # tokens per second once the answer has started
print(f"speed after the first token: {speed} tokens/s")
print(f"speed over the whole request: {tokens / total:.0f} tokens/s")

# 2. A shorter answer: does first token + tokens / speed give its total?
usage, first2, _, total2 = timed(COUNT.format(n=150), OFF)
spent += cost(usage.input_tokens, usage.output_tokens)
guess = round(first, 2) + usage.output_tokens / speed
print(f"first token + tokens / speed: {first:.2f} s + {usage.output_tokens} / {speed} tokens/s = {guess:.2f} s")
print(f"short answer: first token {first2:.2f} s, {usage.output_tokens} tokens, total {total2:.2f} s")

# 3. Thinking on: the first token is a thinking token, and the answer comes later
usage, first3, answer3, total3 = timed(MATH, {"type": "adaptive", "display": "summarized"})
spent += cost(usage.input_tokens, usage.output_tokens)
print(f"thinking on: first token {first3:.2f} s, first answer token {answer3:.2f} s, total {total3:.2f} s")
print(f"cost: ${spent:.6f}")
