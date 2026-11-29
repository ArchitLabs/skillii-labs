# Two real calls to one model, and the rate-limit meters the API reports on each response.
import anthropic
from prices import cost

MODEL = "claude-haiku-5-5"
client = anthropic.Anthropic(max_retries=0)  # reads ANTHROPIC_API_KEY; never retries

SHORT = "Reply with the word ok."
LONG = "The meter counts tokens, not requests. " * 600 + SHORT

METERS = ["requests", "input-tokens", "output-tokens"]


def call(name, prompt):
    """Send one request. Print its tokens, then what each meter has left of its limit."""
    raw = client.messages.with_raw_response.create(
        model=MODEL,
        max_tokens=10,
        thinking={"type": "disabled"},
        messages=[{"role": "user", "content": prompt}],
    )
    usage = raw.parse().usage
    print(f"{name}: {usage.input_tokens} input tokens, {usage.output_tokens} output tokens")
    for meter in METERS:
        left = raw.headers.get(f"anthropic-ratelimit-{meter}-remaining")
        limit = raw.headers.get(f"anthropic-ratelimit-{meter}-limit")
        print(f"{meter.replace('-', ' ')} left: {left} of {limit}")
    return cost(usage.input_tokens, usage.output_tokens)


spent = call("short request", SHORT)
spent += call("long request", LONG)
print(f"cost: ${spent:.6f}")
