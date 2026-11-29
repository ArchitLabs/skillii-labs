# The same five requests to a small and a large model: what each costs, and what routing saves.
import re
from datetime import date

import anthropic
from prices import PRICES, cost

SMALL, LARGE = "claude-haiku-5-5", "claude-opus-5-5"
client = anthropic.Anthropic(max_retries=0)  # reads ANTHROPIC_API_KEY; never retries

# Three simple requests and two hard ones, each with its right answer worked out by Python
REQUESTS = [
    ("simple", "sum", "17 + 26 = ?", str(17 + 26)),
    ("simple", "sort", "Refund or delivery? 'Please refund the cracked mug'", "refund"),
    ("simple", "capital", "What is the capital of Japan?", "tokyo"),
    ("hard", "days", "How many days are there from 3 March 2026 to 19 November 2026?",
     str((date(2026, 11, 19) - date(2026, 3, 3)).days)),
    ("hard", "count", "How many whole numbers from 1 to 200 are divisible by 3 or 5, but not by 15?",
     str(sum(1 for n in range(1, 201) if (n % 3 == 0 or n % 5 == 0) and n % 15 != 0))),
]
ASK = "Reply with only the answer: one word or one number.\n\n"


def route(kind):
    """The router: simple requests go to the small model, hard ones to the large model."""
    return SMALL if kind == "simple" else LARGE


def send(model, question, right):
    reply = client.messages.create(model=model, max_tokens=4000,
                                   messages=[{"role": "user", "content": ASK + question}])
    text = "".join(b.text for b in reply.content if b.type == "text").lower().replace(",", "")
    usage = reply.usage
    return {"right": re.search(rf"\b{re.escape(right)}\b", text) is not None,
            "usd": cost(PRICES[model], usage.input_tokens, usage.output_tokens),
            "tokens": usage.input_tokens + usage.output_tokens}


small, large = PRICES[SMALL], PRICES[LARGE]
print(f"per million tokens: haiku ${small['input']:.2f} in, ${small['output']:.2f} out;"
      f" opus ${large['input']:.2f} in, ${large['output']:.2f} out")

# 1. Every request to both models
calls = []
for kind, name, question, right in REQUESTS:
    call = {model: send(model, question, right) for model in (SMALL, LARGE)}
    calls.append(call)
    h, o = call[SMALL], call[LARGE]
    print(f"{kind} {name}: haiku {'right' if h['right'] else 'wrong'} ${h['usd']:.6f},"
          f" opus {'right' if o['right'] else 'wrong'} ${o['usd']:.6f}")

# 2. The same calls, grouped three ways
plans = {"all on opus": [LARGE] * len(REQUESTS), "all on haiku": [SMALL] * len(REQUESTS),
         "routed": [route(kind) for kind, *_ in REQUESTS]}
for plan, picks in plans.items():
    chosen = [call[model] for call, model in zip(calls, picks)]
    print(f"{plan}: {sum(c['right'] for c in chosen)} of {len(chosen)} right,"
          f" ${sum(c['usd'] for c in chosen):.6f}")
routed = [call[model] for call, model in zip(calls, plans["routed"])]
cheap = [c for c, model in zip(routed, plans["routed"]) if model == SMALL]
print(f"  routed: {len(cheap)} of {len(routed)} requests, {sum(c['tokens'] for c in cheap):,}"
      f" of {sum(c['tokens'] for c in routed):,} tokens at the lower rate")
print(f"cost: ${sum(c['usd'] for call in calls for c in call.values()):.6f}")
