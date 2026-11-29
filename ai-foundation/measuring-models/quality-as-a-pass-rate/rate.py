# Run one test 20 times: four words, five runs each. Code checks every reply.
import json
from collections import Counter

import anthropic
from prices import cost

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY
words = ["strawberry", "mississippi", "bookkeeper", "abracadabra"]
runs = 5
prompt = 'Count how many times each letter appears in the word "{}". Reply with JSON only, like {{"a": 1}}.'
replies, results = [], []


def ask(word):
    reply = client.messages.create(model="claude-haiku-4-5", max_tokens=200,
                                   messages=[{"role": "user", "content": prompt.format(word)}])
    replies.append(reply)
    text = next((b.text for b in reply.content if b.type == "text"), "")
    try:
        return json.loads(text[text.find("{"):text.rfind("}") + 1])
    except ValueError:
        return {}


def passes(word):
    model, code = ask(word), Counter(word)
    return {c: n for c, n in model.items() if n} == dict(code)


print("test: count every letter of a word, reply in JSON; code checks each reply")
print(f"{'word':<13}{'five runs':<26}passed")
for word in words:
    row = [passes(word) for _ in range(runs)]
    results += row
    marks = " ".join("pass" if ok else "fail" for ok in row)
    print(f"{word:<13}{marks:<26}{sum(row)}/{runs}", flush=True)

print(f"just the first run: {'pass' if results[0] else 'fail'}")
print(f"pass rate: {sum(results)} of {len(results)} runs = {sum(results) / len(results):.0%}")
spent = sum(cost(r.usage.input_tokens, r.usage.output_tokens) for r in replies)
print(f"cost: ${spent:.6f}")
