# Count Mixtral 8x7B's weights from its published settings: all of them, and the ones each token uses.
# Plain Python: nothing to install, no key, no sign-in. It reads two small files and never downloads the weights.
import json, time, urllib.request

REPO, COMMIT = "mistralai/Mixtral-8x7B-v0.1", "fc7ac94680e38d7348cfa806e51218e6273104b0"  # one fixed version

def read(name):  # one small JSON file from the model's Hugging Face repository
    with urllib.request.urlopen(f"https://huggingface.co/{REPO}/raw/{COMMIT}/{name}", timeout=30) as r:
        return json.load(r)

def show(line):  # print one line after a short pause, so each line appears on its own
    time.sleep(0.5)
    print(line)

c = read("config.json")
d, ffn, layers, vocab = c["hidden_size"], c["intermediate_size"], c["num_hidden_layers"], c["vocab_size"]
experts, per_token = c["num_local_experts"], c["num_experts_per_tok"]
kv = c["num_key_value_heads"] * d // c["num_attention_heads"]  # the width of the keys and the values
show(f"{REPO}: {layers} layers, {experts} experts in each, {per_token} used per token")

# Every layer has attention, two norms and a router, which every token goes through, and then its experts
attention = d * d + d * kv + d * kv + d * d  # query, key, value and output weights
router = d * experts  # it scores every expert for each token
shared = layers * (attention + 2 * d + router) + 2 * vocab * d + d  # + embeddings, output and a last norm
expert = 3 * d * ffn  # one expert: three weight matrices
show(f"one expert: 3 x {d:,} x {ffn:,} = {expert:,} weights a layer")

total = shared + layers * experts * expert  # every expert in every layer: all of it sits in memory
active = shared + layers * per_token * expert  # the shared part and 2 experts a layer
show(f"total: {total:,} weights ({total / 1e9:.1f}B), all in memory")
show(f"active: {active:,} weights ({active / 1e9:.1f}B) per token, {active / total:.0%} of the total")

path = shared + layers * expert  # the shared part with one expert a layer: the "7B" in the name
show(f"one expert a layer: {path / 1e9:.1f}B; eight such models: {experts * path / 1e9:.1f}B")

size = read("model.safetensors.index.json")["metadata"]["total_size"]  # bytes of all its weight files
show(f"weight files: {size:,} bytes, {size / total:g} bytes a weight")
