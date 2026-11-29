# How big the KV cache gets: a key and a value in every layer, for every key-value head, for every token kept.
# Plain Python: nothing to install, no network, no key. The output is the same on every run.
import time

def show(line):  # print one line after a short pause, so each line appears on its own
    time.sleep(0.5)
    print(line)

# Qwen3-8B, from its config.json on Hugging Face
layers = 36            # "num_hidden_layers"
kv_heads = 8           # "num_key_value_heads"
head_dim = 128         # "head_dim": the numbers in one key, and in one value
bytes_per_number = 2   # "torch_dtype": "bfloat16", 2 bytes a number

# one token: a key and a value (the 2), in every layer, for every key-value head
per_token = 2 * layers * kv_heads * head_dim * bytes_per_number
show(f"one token: 2 x {layers} x {kv_heads} x {head_dim} x {bytes_per_number} = {per_token:,} bytes")

def gb(n):  # in billions of bytes
    return f"{n / 1e9:.2f} GB"

for tokens in [1_000, 2_000, 32_768]:  # 32,768: Qwen3-8B's native context length
    show(f"{tokens:,} tokens: {tokens * per_token:,} bytes ({gb(tokens * per_token)})")

users = 10  # ten conversations at the same time, each with its own cache
show(f"{users} users x 32,768 tokens: {gb(users * 32_768 * per_token)}")
