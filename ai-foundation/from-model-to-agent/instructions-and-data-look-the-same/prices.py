# Claude Haiku 5.5 prices, in US dollars per million tokens, for prompts up to 100,000 tokens,
# as of 30 November 2026. Source: https://platform.claude.com/docs/en/about-claude/pricing
# Prices change. Check the page before you rely on these numbers.
INPUT = 0.10
OUTPUT = 0.50


def cost(input_tokens, output_tokens):
    """What a request cost, in dollars, from the token counts it reports."""
    return (input_tokens * INPUT + output_tokens * OUTPUT) / 1_000_000
