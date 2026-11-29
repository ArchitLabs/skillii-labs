# Prices in US dollars per million tokens, as of 29 November 2026.
# Source: https://platform.claude.com/docs/en/about-claude/pricing
# Prices change. Check the page before you rely on these numbers.
HAIKU = {"input": 0.10, "output": 0.50}  # Claude Haiku 5.5, prompts up to 100,000 tokens


def cost(price, input_tokens=0, output_tokens=0):
    """What a request cost, in dollars, from the token counts it reports."""
    return (input_tokens * price["input"] + output_tokens * price["output"]) / 1_000_000
