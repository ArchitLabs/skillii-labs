# Claude API prices, in US dollars per million tokens (input, output), as of 4 December 2026.
# Source: https://platform.claude.com/docs/en/models/overview (the Latest models table, Pricing row)
# Claude Haiku 5.5's price is for prompts up to 100,000 tokens. Prices change: check the page before relying on them.
PRICES = {
    "claude-fable-5-2": (8.00, 40.00),
    "claude-opus-5-5": (4.00, 20.00),
    "claude-sonnet-5-5": (2.00, 10.00),
    "claude-haiku-5-5": (0.10, 0.50),
}


def cost(model, usage):
    """What a request cost, in dollars, from the token counts its reply reports."""
    price_in, price_out = PRICES[model]
    return (usage.input_tokens * price_in + usage.output_tokens * price_out) / 1_000_000
