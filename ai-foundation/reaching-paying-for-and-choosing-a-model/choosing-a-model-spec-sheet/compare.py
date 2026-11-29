# One prompt, three models: read each model's spec, then compare right answers, time and cost.
import re
import time

import anthropic
from prices import PRICES, cost

MODELS = ["claude-haiku-5-5", "claude-sonnet-5-5", "claude-opus-5-5"]
client = anthropic.Anthropic(max_retries=0)  # reads ANTHROPIC_API_KEY; never retries

# The same prompt for every model: six support messages, each with its right answer
MESSAGES = [("Where is my parcel, it has not arrived", "delivery"),
            ("Please refund the cracked mug", "refund"),
            ("No refund needed, just tell me when my order will be delivered", "delivery"),
            ("My order is the wrong colour, take it back", "refund"),
            ("Can you deliver it to my office instead", "delivery"),
            ("I was charged twice, please pay me back", "refund")]
PROMPT = ("Sort each message sent to a shop's support inbox. Reply refund if the customer wants "
          "money back, a return or a replacement, and delivery if they ask where an order is, when "
          "it arrives or where to send it. Reply with one word per message, one per line, in order.\n\n"
          + "\n".join(f"{i}. {text}" for i, (text, _) in enumerate(MESSAGES, 1)))
RIGHT = [label for _, label in MESSAGES]

print(f"task: sort {len(MESSAGES)} support messages, the same prompt for every model")

# 1. The spec sheet: window and max output from the Models API (free), price from prices.py
for model in MODELS:
    info = client.models.retrieve(model)
    price = PRICES[model]
    print(f"spec {model}: window {info.max_input_tokens:,}, max output {info.max_tokens:,},"
          f" ${price['input']:.2f} in, ${price['output']:.2f} out per million")

# 2. The same prompt to each model, at its default settings
spent = 0.0
for model in MODELS:
    start = time.perf_counter()
    reply = client.messages.create(model=model, max_tokens=2000,
                                   messages=[{"role": "user", "content": PROMPT}])
    seconds = time.perf_counter() - start
    text = "".join(b.text for b in reply.content if b.type == "text").lower()
    answers = re.findall(r"refund|delivery", text)
    right = sum(a == r for a, r in zip(answers, RIGHT))
    call = cost(PRICES[model], reply.usage.input_tokens, reply.usage.output_tokens)
    spent += call
    print(f"{model}: {right} of {len(RIGHT)} right in {seconds:.2f} s")
    print(f"  {reply.usage.input_tokens} in, {reply.usage.output_tokens} out:"
          f" ${call:.6f} a call, ${call * 1000:.2f} per 1,000 calls")
print(f"cost: ${spent:.6f}")
