# Claude Opus 5.5's price in US dollars per million tokens (input, output), as of 29 November 2026.
# Source: https://platform.claude.com/docs/en/about-claude/pricing
# Prices change: check the page first.
PRICE_IN, PRICE_OUT = 4.00, 20.00


def cost(input_tokens, output_tokens):
    """What the requests cost, in dollars, from the token counts they report."""
    return (input_tokens * PRICE_IN + output_tokens * PRICE_OUT) / 1_000_000
