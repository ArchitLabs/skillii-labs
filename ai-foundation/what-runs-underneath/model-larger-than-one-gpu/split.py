# Split a model too big for one GPU over two GPUs, two ways: by layers (pipeline) or inside each layer (tensor).
# Plain Python: nothing to install, no key, no sign-in. It reads two small files and never downloads the weights.
import json, time, urllib.request

REPO, COMMIT = "Qwen/Qwen2.5-72B-Instruct", "495f39366efef23836d0cfae4fbe635880d2be31"  # one fixed version
GPU, GB = 80e9, 1e9  # one 80 GB GPU; a GB here is a billion bytes

def read(name):  # one small JSON file from the model's Hugging Face repository
    with urllib.request.urlopen(f"https://huggingface.co/{REPO}/raw/{COMMIT}/{name}", timeout=30) as r:
        return json.load(r)

def show(line):  # print one line after a short pause, so each line appears on its own
    time.sleep(0.5)
    print(line)

c = read("config.json")
layers, d, vocab = c["num_hidden_layers"], c["hidden_size"], c["vocab_size"]
weights = read("model.safetensors.index.json")["metadata"]["total_size"]  # bytes of all its weights
show(f"{REPO}: {weights / GB:.2f} GB of weights, one GPU: {GPU / GB:.0f} GB")

table = vocab * d * 2  # one token table, 2 bytes a number: the embeddings in, and the output layer out
layer = (weights - 2 * table - d * 2) // layers  # the rest, less a last norm, is the same layer 80 times
show(f"{layers} layers of {layer / GB:.2f} GB, and 2 token tables of {table / GB:.2f} GB")

# Pipeline parallelism: whole layers on each GPU, the first half on GPU 1 and the second half on GPU 2
half = layers // 2
gpu1 = table + half * layer  # the embeddings and layers 1 to 40
gpu2 = half * layer + d * 2 + table  # layers 41 to 80, the last norm and the output layer
show(f"pipeline: layers 1-{half} on GPU 1, {gpu1 / GB:.2f} GB; {half + 1}-{layers} on GPU 2, {gpu2 / GB:.2f} GB")
show("pipeline, each token: GPU 1, then GPU 2, one hand-off")

# Tensor parallelism: every layer cut in two, one half on each GPU
each = weights / 2  # the small norm weights, a few MB, are copied to both
show(f"tensor: half of every layer on each GPU, {each / GB:.2f} GB each")
show(f"tensor, each token: both GPUs on every layer, results exchanged at all {layers}")
