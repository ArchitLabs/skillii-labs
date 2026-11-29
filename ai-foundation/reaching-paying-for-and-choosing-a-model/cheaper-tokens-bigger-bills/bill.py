# One task, three ways, at one price per token: the bill follows the tokens per task.
import anthropic
from prices import HAIKU, cost

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY
MODEL = "claude-haiku-5-5"
SYSTEM = "You help a tea stall owner with sums. Keep every reply to one short sentence."
FACTS = ["A tea stall sells chai at 20 rupees a cup and samosas at 15 rupees each.",
         "On Monday it sold 140 items in all and took 2,450 rupees.",
         "How many cups of chai did it sell? Reply with only the number."]
RIGHT = next(c for c in range(141) if 20 * c + 15 * (140 - c) == 2450)
OFF = dict(thinking={"type": "disabled"})
ON = dict(thinking={"type": "adaptive"}, output_config={"effort": "high"})


def call(messages, mode):
    reply = client.messages.create(model=MODEL, max_tokens=4000, system=SYSTEM,
                                   messages=messages, **mode)
    text = " ".join("".join(b.text for b in reply.content if b.type == "text").split())
    return reply.usage, text


def show(label, usages, answer):
    tokens_in = sum(u.input_tokens for u in usages)
    tokens_out = sum(u.output_tokens for u in usages)
    dollars = cost(HAIKU, tokens_in, tokens_out)
    print(f"{label}: {tokens_in} in, {tokens_out} out, {tokens_in + tokens_out} tokens,"
          f" answer {answer[:12]}, ${dollars:.6f}")
    return dollars


print(f"price on every call: ${HAIKU['input']:.2f} in, ${HAIKU['output']:.2f} out per million tokens")
print(f"right answer (worked out by Python): {RIGHT}")

# 1. The whole task in one message
one = [{"role": "user", "content": " ".join(FACTS)}]
usage, answer = call(one, OFF)
spent = show("one call", [usage], answer)

# 2. The same task as a chat: every turn resends the whole history
history, usages = [], []
for turn, fact in enumerate(FACTS, 1):
    history.append({"role": "user", "content": fact})
    usage, answer = call(history, OFF)
    history.append({"role": "assistant", "content": answer})
    usages.append(usage)
    print(f"chat turn {turn}: {usage.input_tokens} in, {usage.output_tokens} out")
spent += show("chat, history resent", usages, answer)

# 3. The one message again, with thinking on: thinking is billed as output
usage, answer = call(one, ON)
details = usage.output_tokens_details  # how much of the output was thinking
print(f"thinking: {details.thinking_tokens if details else 0} of {usage.output_tokens} output tokens")
spent += show("one call, thinking on", [usage], answer)
print(f"cost: ${spent:.6f}")
