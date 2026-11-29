# Read a model's settings and the size of its weights from Hugging Face, without downloading the weights.
# Plain Python: nothing to install, no key, no sign-in, nothing saved.
import json, urllib.request
from functools import cache

VERSIONS = {  # one exact version of each repository: a commit never changes
    "Qwen/Qwen3-8B": "b968826d9c46dd6066d109eabc6255188de91218",
    "Qwen/Qwen2.5-72B-Instruct": "495f39366efef23836d0cfae4fbe635880d2be31",
}

def read(repo, name):  # one small JSON file from the repository
    url = f"https://huggingface.co/{repo}/raw/{VERSIONS[repo]}/{name}"
    with urllib.request.urlopen(url, timeout=30) as r:
        return json.load(r)

@cache
def model(repo):
    c = read(repo, "config.json")
    layers, kv_heads = c["num_hidden_layers"], c["num_key_value_heads"]
    head_dim = c.get("head_dim", c["hidden_size"] // c["num_attention_heads"])  # numbers in one key
    nbytes = {"bfloat16": 2}[c["torch_dtype"]]  # bytes a number
    weights = read(repo, "model.safetensors.index.json")["metadata"]["total_size"]  # bytes, all weights
    # one token of KV cache: a key and a value (the 2), in every layer, for every key-value head
    per_token = 2 * layers * kv_heads * head_dim * nbytes
    return layers, kv_heads, head_dim, nbytes, weights, per_token
