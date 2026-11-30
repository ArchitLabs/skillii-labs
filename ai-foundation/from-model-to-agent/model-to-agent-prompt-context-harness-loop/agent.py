# One task, run twice: as one model call, and as a small agent with a tool and a loop that checks its work.
import time

import anthropic
from prices import cost

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY
MODEL = "claude-opus-5-5"
WORDS = 12
# 1. The prompt: what the model is told.
PROMPT = f"Summarise the notes in one sentence of exactly {WORDS} words. Reply with the sentence only."
# 2. The context: what it knows for this call.
CONTEXT = ("Notes: agents are typically LLMs using tools in a loop, based on feedback from their environment. "
           "Agentic systems often trade latency and cost for better task performance.")
# 3. The harness: what it is allowed to do. Here, one tool.
TOOLS = [{
    "name": "count_words",
    "description": "Count the words in a text. Use it to check a sentence before you reply.",
    "input_schema": {"type": "object", "properties": {"text": {"type": "string"}}, "required": ["text"]},
}]
# 4. The loop: how its work is checked, and when it stops.
MAX_REQUESTS = 6


def count_words(text):  # the tool and the check: ordinary code, run on this computer
    return len(text.split())


def run(harness, max_requests):
    start, spent, requests = time.perf_counter(), 0.0, 0
    messages = [{"role": "user", "content": CONTEXT}]
    while requests < max_requests:
        reply = client.messages.create(model=MODEL, max_tokens=1024, system=PROMPT, messages=messages, **harness)
        requests += 1
        spent += cost(reply.usage.input_tokens, reply.usage.output_tokens)
        text = " ".join("".join(b.text for b in reply.content if b.type == "text").split())
        calls = [b for b in reply.content if b.type == "tool_use"]
        if calls:  # the model asked for the tool: run it and send back what it returned
            feedback = [{"type": "tool_result", "tool_use_id": c.id, "content": str(count_words(**c.input))}
                        for c in calls]
        elif count_words(text) == WORDS:  # the check passes: stop
            break
        else:  # the check fails: say why, and go round again
            feedback = f"That sentence has {count_words(text)} words, not {WORDS}. Try again."
        messages += [{"role": "assistant", "content": reply.content}, {"role": "user", "content": feedback}]
    return text, requests, time.perf_counter() - start, spent


print(f"task: the notes in one sentence of exactly {WORDS} words")
total = 0.0
for name, harness, limit in [("one call", {}, 1), ("agent", {"tools": TOOLS}, MAX_REQUESTS)]:
    text, requests, seconds, spent = run(harness, limit)
    verdict = "pass" if count_words(text) == WORDS else "fail"
    print(f"{name}: {text}")
    print(f"{name} check: {count_words(text)} words, {verdict}; "
          f"requests {requests}, time {seconds:.1f} s, cost ${spent:.6f}")
    total += spent
print(f"total cost: ${total:.6f}")
