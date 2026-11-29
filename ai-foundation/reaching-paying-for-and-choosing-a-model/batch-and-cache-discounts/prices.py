# Prices in US dollars per million tokens, as of 29 November 2026.
# Source: https://platform.claude.com/docs/en/about-claude/pricing
# Prices change. Check the page before you rely on these numbers.
HAIKU = {"input": 0.10, "output": 0.50,      # Claude Haiku 5.5, prompts up to 100,000 tokens
         "cache_write": 0.125, "cache_read": 0.01}
OPUS = {"input": 4.00, "output": 20.00,      # Claude Opus 5.5
        "cache_write": 5.00,                 # writing to the 5-minute cache
        "cache_read": 0.20}                  # a cache hit


def cost(price, input_tokens=0, output_tokens=0, cache_write=0, cache_read=0):
    """What a request cost, in dollars, from the token counts it reports."""
    dollars = (input_tokens * price["input"] + output_tokens * price["output"]
               + cache_write * price["cache_write"] + cache_read * price["cache_read"])
    return dollars / 1_000_000
