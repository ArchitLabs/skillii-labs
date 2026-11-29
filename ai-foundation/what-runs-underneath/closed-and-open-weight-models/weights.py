# Open weights: list the files of an open-weight model on Hugging Face, without downloading any of them.
# Plain Python: nothing to install, no key, no sign-in, nothing saved. Qwen3-8B's weights are public.
import json, time, urllib.request

REPO = "Qwen/Qwen3-8B"
REV = "b968826d9c46dd6066d109eabc6255188de91218"  # one exact version: this commit never changes

def show(line):  # print one line after a short pause, so each line appears on its own
    time.sleep(0.5)
    print(line)

# ask the Hub for the list of every file in the repository, at that version
url = f"https://huggingface.co/api/models/{REPO}/tree/{REV}"
with urllib.request.urlopen(url, timeout=30) as r:
    files = json.load(r)
weights = sorted((f for f in files if f["path"].endswith(".safetensors")), key=lambda f: f["path"])

show(f"open weights: {REPO} at revision {REV[:7]}")
show(f"files in the repository: {len(files)}")
show(f"the weights: {len(weights)} .safetensors files, {sum(f['size'] for f in weights) / 1e9:.1f} GB")

# each weights file has a checksum, so you can check that you hold exactly this version
first = weights[0]
show(f"{first['path']}: sha256 {first['lfs']['oid'][:12]}")
