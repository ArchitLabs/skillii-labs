# Claude Opus 5.5 prices, in US dollars per million tokens, as of 1 December 2026.
# Source: https://platform.claude.com/docs/en/models/overview (the All models table)
# Prices change. Check the page before you rely on these numbers.
INPUT = 4.00
OUTPUT = 20.00


def cost(input_tokens, output_tokens):
    """What a request cost, in dollars, from the token counts it reports."""
    return (input_tokens * INPUT + output_tokens * OUTPUT) / 1_000_000
