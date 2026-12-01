# What changed on Claude Opus 5.5: two old habits return a 400, and what replaces each.
import json
import textwrap

import anthropic
from prices import cost

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY
MODEL = "claude-opus-5-5"


def show_error(label, err):
    error = err.body.get("error", {}) if isinstance(err.body, dict) else {}
    print(f"{label}: {err.status_code} {error.get('type', 'error')}")
    for line in textwrap.wrap(error.get("message", str(err)), 100):
        print("   ", line)


# (a) Old habit: prefill the last assistant turn to force JSON.
try:
    client.messages.create(
        model=MODEL,
        max_tokens=200,
        messages=[
            {"role": "user", "content": "List three primary colours as a JSON array."},
            {"role": "assistant", "content": "["},  # the prefill
        ],
    )
    print("(a) prefill: accepted")
except anthropic.BadRequestError as err:
    show_error("(a) prefill", err)

# (b) Old habit: a manual thinking budget.
try:
    client.messages.create(
        model=MODEL,
        max_tokens=4000,
        thinking={"type": "enabled", "budget_tokens": 2000},
        messages=[{"role": "user", "content": "What is 17 * 23?"}],
    )
    print("(b) budget_tokens: accepted")
except anthropic.BadRequestError as err:
    show_error("(b) budget_tokens", err)

# (c) What replaces it: effort. The same question at low, then high.
QUESTION = "How often does the digit 7 appear in the numbers 1 to 1000? Reply with only the number."
RIGHT = sum(str(n).count("7") for n in range(1, 1001))


def ask(effort):
    reply = client.messages.create(
        model=MODEL,
        max_tokens=4000,
        output_config={"effort": effort},
        messages=[{"role": "user", "content": QUESTION}],
    )
    text = "".join(b.text for b in reply.content if b.type == "text").strip()  # by type
    details = reply.usage.output_tokens_details
    thinking = details.thinking_tokens if details else 0
    print(f"(c) effort {effort}: output {reply.usage.output_tokens} tokens (thinking {thinking}),"
          f" answer {text[:12]} (Python: {RIGHT})")
    return cost(reply.usage.input_tokens, reply.usage.output_tokens)


spent = ask("low") + ask("high")

# (d) What replaces prefill for JSON: structured outputs, parsed by the script.
SCHEMA = {
    "type": "object",
    "properties": {
        "name": {"type": "string"},
        "plan": {"type": "string"},
        "demo_requested": {"type": "boolean"},
    },
    "required": ["name", "plan", "demo_requested"],
    "additionalProperties": False,
}
reply = client.messages.create(
    model=MODEL,
    max_tokens=1000,  # no effort set: medium, the default on Claude Opus 5.5
    output_config={"format": {"type": "json_schema", "schema": SCHEMA}},
    messages=[{"role": "user", "content": "Extract: Priya Shah wants the Team plan and a demo."}],
)
data = json.loads(next(b.text for b in reply.content if b.type == "text"))
print(f"(d) output_config.format: name={data['name']}, plan={data['plan']},"
      f" demo_requested={data['demo_requested']}")
spent += cost(reply.usage.input_tokens, reply.usage.output_tokens)
print(f"total cost: ${spent:.6f}")
