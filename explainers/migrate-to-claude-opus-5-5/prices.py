# Claude prices, in US dollars per million tokens (input, output), as of 1 December 2026.
# Source: https://platform.claude.com/docs/en/about-claude/pricing (the Model pricing table)
# Prices change. Check the page before you rely on these numbers.
PRICES = {
    "claude-opus-4-6": (5.00, 25.00),
    "claude-opus-5": (5.00, 25.00),
    "claude-opus-5-5": (4.00, 20.00),
}


def cost(model, usage):
    """What a request cost, in dollars, from the token counts its reply reports."""
    price_in, price_out = PRICES[model]
    return (usage.input_tokens * price_in + usage.output_tokens * price_out) / 1_000_000
