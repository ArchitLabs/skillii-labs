# Migrate to Claude Opus 5.5: the same requests on older models and on Opus 5.5, the fixes, and an effort sweep.
import json
import textwrap
from datetime import date

import anthropic
from prices import cost

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY
MODELS = ["claude-opus-4-6", "claude-opus-5", "claude-opus-5-5"]
NEW = "claude-opus-5-5"
ASK = [{"role": "user", "content": "What is the capital of France? Reply with one word."}]
WEATHER = {
    "name": "get_weather",
    "description": "Get the current weather in a city",
    "input_schema": {"type": "object", "properties": {"city": {"type": "string"}},
                     "required": ["city"], "additionalProperties": False},
}
PARIS = [{"role": "user", "content": "What is the weather in Paris?"}]
spent = 0.0

# 1. Old habits. Each one is a single change to the same small request.
HABITS = {
    "thinking disabled": {"thinking": {"type": "disabled"}},
    "thinking budget_tokens": {"max_tokens": 1200, "thinking": {"type": "enabled", "budget_tokens": 1024}},
    "tool_choice tool": {"tools": [WEATHER], "messages": PARIS,
                         "tool_choice": {"type": "tool", "name": "get_weather"}},
    "prefill": {"messages": ASK + [{"role": "assistant", "content": "The capital is"}]},
    "temperature": {"extra_body": {"temperature": 0.2}},  # the SDK's create() has no temperature argument
}


def send(model, change):
    """Send the small request with one change: ("ok", None, cost) or (status code, error, 0)."""
    try:
        reply = client.messages.create(**{"model": model, "max_tokens": 200, "messages": ASK, **change})
    except anthropic.BadRequestError as err:
        return str(err.status_code), err, 0.0
    return "ok", None, cost(model, reply.usage)


errors = {}
print((f"{'request':24}" + "".join(f"{m:17}" for m in MODELS)).rstrip())
for habit, change in HABITS.items():
    cells = []
    for model in MODELS:
        status, err, usd = send(model, change)
        spent += usd
        cells.append(status)
        if err and model == NEW:
            errors[habit] = err
    print((f"{habit:24}" + "".join(f"{c:17}" for c in cells)).rstrip())

for habit, err in errors.items():  # what Claude Opus 5.5 says about each one
    body = err.body if isinstance(err.body, dict) else {}
    print(f"{NEW}, {habit}:")
    for line in textwrap.wrap(body.get("error", {}).get("message", ""), 100):
        print("   ", line)

# 2. The fixes, on Claude Opus 5.5.
# Thinking and temperature: send neither; effort sets how much the model thinks.
reply = client.messages.create(model=NEW, max_tokens=1000, output_config={"effort": "low"}, messages=ASK)
text = "".join(b.text for b in reply.content if b.type == "text").strip()  # by type: thinking blocks come first
print(f"fix thinking: effort low, answer {text[:20]}, output {reply.usage.output_tokens} tokens")
spent += cost(NEW, reply.usage)

# Forced tool use: tool_choice auto, a strict tool, and the prompt says when the tool applies.
reply = client.messages.create(
    model=NEW,
    max_tokens=2000,
    tools=[{**WEATHER, "strict": True}],
    tool_choice={"type": "auto"},
    messages=[{"role": "user", "content": "What is the weather in Paris? Use the get_weather tool."}],
)
call = next((b for b in reply.content if b.type == "tool_use"), None)
print(f"fix tool_choice: stop_reason {reply.stop_reason}, tool call {call.name if call else None}"
      f" {json.dumps(call.input) if call else ''}".rstrip())
spent += cost(NEW, reply.usage)

# Prefill: structured outputs return JSON that matches a schema.
SCHEMA = {"type": "object", "properties": {"country": {"type": "string"}, "capital": {"type": "string"}},
          "required": ["country", "capital"], "additionalProperties": False}
reply = client.messages.create(
    model=NEW,
    max_tokens=2000,
    output_config={"format": {"type": "json_schema", "schema": SCHEMA}},
    messages=[{"role": "user", "content": "Give the capital of France."}],
)
data = json.loads(next(b.text for b in reply.content if b.type == "text"))
print(f"fix prefill: output_config.format, country={data['country']}, capital={data['capital']}")
spent += cost(NEW, reply.usage)

# 3. Re-run your evals: five questions with checkable answers, at three effort levels.
PRIMES = [n for n in range(2, 50) if all(n % d for d in range(2, n))]
FRUIT = ["pear", "apple", "fig", "kiwi", "banana"]
CASES = [  # (question, the answer Python works out)
    ("How many times does the letter r appear in 'strawberry raspberry'?", "strawberry raspberry".count("r")),
    ("What is 37 * 43?", 37 * 43),
    ("How many days after 1 March 2026 is 1 December 2026?", (date(2026, 12, 1) - date(2026, 3, 1)).days),
    ("What is the sum of the prime numbers below 50?", sum(PRIMES)),
    ("Sort pear, apple, fig, kiwi, banana alphabetically. Which word is third?", sorted(FRUIT)[2]),
]
for effort in ["low", "medium", "high"]:
    right = tokens = 0
    for question, answer in CASES:
        reply = client.messages.create(
            model=NEW,
            max_tokens=2000,
            output_config={"effort": effort},
            messages=[{"role": "user", "content": question + " Reply with only the answer."}],
        )
        text = "".join(b.text for b in reply.content if b.type == "text")
        right += text.strip().strip(".").replace(",", "").lower() == str(answer)
        tokens += reply.usage.output_tokens
        spent += cost(NEW, reply.usage)
    print(f"eval effort {effort}: {right}/{len(CASES)} correct, {tokens} output tokens")

print(f"total cost: ${spent:.6f}")
