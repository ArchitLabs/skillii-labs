# Will it fit? The weights first, then the KV cache, with some of each GPU's memory kept free.
# Plain Python: reads two small files from each model's Hugging Face repository. No key, nothing saved.
import time
from hub import model

def show(line):  # print one line after a short pause, so each line appears on its own
    time.sleep(0.5)
    print(line)

SHARE = 0.92   # vLLM's default share of GPU memory when it sizes the cache by estimate
CHAT = 32_768  # tokens in one full chat: Qwen3-8B's native context length
show(f"{SHARE} of each GPU for weights, activations and cache")
show(f"one full chat: {CHAT:,} tokens")

def fit(repo, gpus, gb):
    layers, kv_heads, head_dim, nbytes, weights, per_token = model(repo)
    usable = gpus * round(gb * 1e9 * SHARE)  # bytes, on all the GPUs together
    name = f"{repo.split('/')[1]}, {gpus} x {gb} GB"
    if weights > usable:
        return show(f"{name}: does not fit (weights {weights / 1e9:.2f} GB > {usable / 1e9:.2f} GB)")
    left = usable - weights       # what the weights leave free
    tokens = left // per_token    # at most this many tokens of cache
    show(f"{name}: {left / 1e9:.2f} GB left, up to {tokens:,} tokens ({tokens / CHAT:.1f} chats)")

fit("Qwen/Qwen3-8B", 1, 80)
fit("Qwen/Qwen2.5-72B-Instruct", 1, 80)
fit("Qwen/Qwen2.5-72B-Instruct", 2, 80)
fit("Qwen/Qwen2.5-72B-Instruct", 4, 80)
fit("Qwen/Qwen2.5-72B-Instruct", 1, 180)
