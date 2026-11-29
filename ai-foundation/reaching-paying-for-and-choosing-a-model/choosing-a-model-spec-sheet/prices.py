# Prices in US dollars per million tokens, as of 30 November 2026.
# Source: https://platform.claude.com/docs/en/about-claude/pricing
# Prices change. Check the page before you rely on these numbers.
PRICES = {
    "claude-haiku-5-5": {"input": 0.10, "output": 0.50},  # Claude Haiku 5.5, prompts up to 100,000 tokens
    "claude-sonnet-5-5": {"input": 2.00, "output": 10.00},  # Claude Sonnet 5.5
    "claude-opus-5-5": {"input": 4.00, "output": 20.00},  # Claude Opus 5.5
}


def cost(price, input_tokens=0, output_tokens=0):
    """What a request cost, in dollars, from the token counts it reports."""
    return (input_tokens * price["input"] + output_tokens * price["output"]) / 1_000_000
