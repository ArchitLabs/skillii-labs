# Claude Haiku 5.5's price in US dollars per million tokens (input, output), as of 29 November 2026.
# Source: https://platform.claude.com/docs/en/about-claude/pricing
# These are its prices for prompts up to 100,000 tokens. Prices change: check the page first.
PRICE_IN, PRICE_OUT = 0.10, 0.50


def cost(input_tokens, output_tokens):
    """What one request costs, in dollars, from the token counts it reports."""
    if input_tokens > 100_000:
        raise ValueError("over 100,000 input tokens: a higher price applies")
    return (input_tokens * PRICE_IN + output_tokens * PRICE_OUT) / 1_000_000
