# What a model needs in GPU memory: its weights, and a KV cache for every token it keeps.
# Plain Python: reads two small files from each model's Hugging Face repository. No key, nothing saved.
import time
from hub import model

def show(line):  # print one line after a short pause, so each line appears on its own
    time.sleep(0.5)
    print(line)

PARAMS = {"Qwen/Qwen3-8B": 8.2, "Qwen/Qwen2.5-72B-Instruct": 72.7}  # billions, from each model card

for repo, billions in PARAMS.items():
    layers, kv_heads, head_dim, nbytes, weights, per_token = model(repo)
    show(f"{repo}: {layers} layers, {kv_heads} key-value heads of {head_dim}")
    # the rule of thumb: 2 bytes a parameter in bfloat16, so about 2 GB a billion parameters
    show(f"weights: {weights / 1e9:.2f} GB; rule of thumb: {billions} x 2 = {billions * 2:.1f} GB")
    show(f"KV cache: 2 x {layers} x {kv_heads} x {head_dim} x {nbytes} = {per_token:,} bytes a token")
