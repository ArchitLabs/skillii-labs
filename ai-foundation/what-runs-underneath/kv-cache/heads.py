# Why models share keys and values: one conversation's KV cache with fewer key-value heads.
# Plain Python: nothing to install, no network, no key. The output is the same on every run.
import time

def show(line):  # print one line after a short pause, so each line appears on its own
    time.sleep(0.5)
    print(line)

# Qwen3-8B, from its config.json on Hugging Face
layers, head_dim, bytes_per_number = 36, 128, 2  # "num_hidden_layers", "head_dim", bfloat16
query_heads, kv_heads = 32, 8                      # "num_attention_heads", "num_key_value_heads"
tokens = 32_768                                    # its native context length: one full conversation

def cache_gb(kv):  # one conversation's whole cache, in billions of bytes
    return 2 * tokens * layers * kv * head_dim * bytes_per_number / 1e9

show(f"{query_heads} query heads, {kv_heads} key-value heads: {query_heads // kv_heads} query heads share each one")

for kv, name in [(32, "multi-head"), (8, "grouped-query, Qwen3-8B"), (1, "multi-query")]:
    show(f"{kv} key-value head{'s' if kv > 1 else ''} ({name}): {cache_gb(kv):.2f} GB")

show(f"grouped-query: {cache_gb(32) / cache_gb(8):.0f}x smaller; multi-query: {cache_gb(32) / cache_gb(1):.0f}x smaller")
