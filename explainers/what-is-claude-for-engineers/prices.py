# Claude Opus 5.5's price, in US dollars per million tokens (input, output), as of 4 December 2026.
# Source: https://platform.claude.com/docs/en/about-claude/pricing (Model pricing)
# Prices change. Check the page before you rely on these numbers.
PRICES = {
    "claude-opus-5-5": (4.00, 20.00),
}


def cost(model, usage):
    """What a request cost, in dollars, from the token counts its reply reports."""
    price_in, price_out = PRICES[model]
    return (usage.input_tokens * price_in + usage.output_tokens * price_out) / 1_000_000
