# One task, three ways: sort a shop's support messages into "refund" or "delivery".
import re
import time

import anthropic
from prices import HAIKU, cost

# 12 labelled examples: the classic ML model learns from these
TRAIN = [("I want a refund for the broken kettle", "refund"),
         ("Please return my money, the shirt is torn", "refund"),
         ("The phone case arrived cracked, I want my money back", "refund"),
         ("Can I return these shoes and get paid back", "refund"),
         ("The item is faulty, please refund it", "refund"),
         ("Wrong size sent, I want to return it", "refund"),
         ("Where is my parcel, it has not arrived", "delivery"),
         ("The courier has not come yet", "delivery"),
         ("When will my order be delivered", "delivery"),
         ("Tracking says the parcel is stuck", "delivery"),
         ("My package is late by three days", "delivery"),
         ("Please send the order to my office", "delivery")]
# 12 new messages, each with its right answer, to test all three ways
TEST = [("My parcel still has not arrived", "delivery"),
        ("I would like my money returned for the torn bag", "refund"),
        ("Please refund the cracked mug", "refund"),
        ("When will the courier come", "delivery"),
        ("The lamp is faulty, I want to return it", "refund"),
        ("Where is my package", "delivery"),
        ("Send back my money, the jeans are the wrong size", "refund"),
        ("No refund needed, just tell me when my order will be delivered", "delivery"),
        ("My order is the wrong colour, take it back", "refund"),
        ("Has my order been sent yet", "delivery"),
        ("Can you deliver it to my office instead", "delivery"),
        ("I was charged twice, please pay me back", "refund")]


def words(text):
    return re.findall(r"[a-z]+", text.lower())


# Way 1, a rule: written by hand, no data, no model
def rule(text):
    keys = ("refund", "return", "money back")
    return "refund" if any(k in text.lower() for k in keys) else "delivery"


# Way 2, classic ML: learn one weight per word from the labelled examples
def train(examples):
    weight = {}
    for text, label in examples:
        for w in words(text):
            weight[w] = weight.get(w, 0) + (1 if label == "refund" else -1)
    return weight


def classic(text):
    return "refund" if sum(WEIGHT.get(w, 0) for w in words(text)) > 0 else "delivery"


# Way 3, a foundation model: no examples, only an instruction
client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY
SYSTEM = ("You sort messages sent to an online shop's support inbox. Reply refund when the customer "
          "wants their money back, a return or a replacement for a faulty, damaged or wrong item. "
          "Reply delivery when the customer asks where an order is, when it will arrive or where it "
          "should be sent. Reply with the one word only, in lower case.")
USAGE = []


def model(text):
    reply = client.messages.create(model="claude-haiku-5-5", max_tokens=10, system=SYSTEM,
                                   thinking={"type": "disabled"},
                                   messages=[{"role": "user", "content": text}])
    USAGE.append(reply.usage)
    answer = "".join(b.text for b in reply.content if b.type == "text").lower()
    return "refund" if "refund" in answer else "delivery" if "delivery" in answer else answer


def run(sort):
    start = time.perf_counter()
    answers = [sort(text) for text, _ in TEST]
    return answers, time.perf_counter() - start


def report(name, answers, seconds, dollars):
    right = sum(a == truth for a, (_, truth) in zip(answers, TEST))
    missed = [" ".join(t.split()[:3]).rstrip(",") for a, (t, truth) in zip(answers, TEST) if a != truth]
    print(f"{name}: {right} of {len(TEST)} right in {seconds:.6f} s, ${dollars:.6f}")
    print(f"  missed: {' | '.join(missed) or 'none'}")


print(f"task: sort {len(TEST)} new support messages into refund or delivery")
report("rule", *run(rule), 0.0)

start = time.perf_counter()
WEIGHT = train(TRAIN)
print(f"classic ML: learned {len(WEIGHT)} word weights from {len(TRAIN)} examples"
      f" in {time.perf_counter() - start:.6f} s")
report("classic ML", *run(classic), 0.0)

answers, seconds = run(model)
tokens_in = sum(u.input_tokens for u in USAGE)
tokens_out = sum(u.output_tokens for u in USAGE)
spent = cost(HAIKU, tokens_in, tokens_out)
report("foundation model", answers, seconds, spent)
print(f"model tokens: {tokens_in} in, {tokens_out} out, at ${HAIKU['input']:.2f} and"
      f" ${HAIKU['output']:.2f} per million")
print(f"cost: ${spent:.6f}")

# Why classic ML scored as it did: its word weights on each message the rule missed
print("classic ML word weights, on the rule's misses:")
for text, truth in TEST:
    if rule(text) != truth:
        ws = [w for w in words(text) if WEIGHT.get(w)]
        pairs = ", ".join(f"{w} {WEIGHT[w]:+d}" for w in ws)
        print(f"  {' '.join(text.split()[:3]).rstrip(',')}: {pairs}, sum {sum(WEIGHT[w] for w in ws)}")
