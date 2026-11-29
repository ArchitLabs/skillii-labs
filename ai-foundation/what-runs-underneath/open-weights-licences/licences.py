# Read the licence of four open-weight models from the Hugging Face Hub, and check each one against the SPDX list.
# Plain Python: nothing to install, no key, no sign-in, nothing saved. A model's details on the Hub are public.
import json, time, urllib.request

MODELS = ["Qwen/Qwen3-8B", "deepseek-ai/DeepSeek-R1",
          "meta-llama/Llama-3.1-8B-Instruct", "google/gemma-3-1b-it"]

def get(url):  # fetch one public JSON document
    ask = urllib.request.Request(url, headers={"User-Agent": "skillii-labs"})
    with urllib.request.urlopen(ask, timeout=30) as r:
        return json.load(r)

def show(line):  # print one line after a short pause, so each line appears on its own
    time.sleep(0.5)
    print(line)

# the SPDX list of standard licences, each marked with whether the Open Source Initiative approves it
spdx = get("https://spdx.org/licenses/licenses.json")
known = {lic["licenseId"].lower(): lic for lic in spdx["licenses"]}
show(f"SPDX licence list {spdx['licenseListVersion']}: {len(known)} licences")

# each model card names its licence; look it up in the list
for repo in MODELS:
    tag = get(f"https://huggingface.co/api/models/{repo}")["cardData"]["license"]
    lic = known.get(tag)
    if lic is None:
        verdict = "not on the SPDX list: read its own terms"
    elif lic["isOsiApproved"]:
        verdict = f"OSI approved ({lic['name']})"
    else:
        verdict = f"on the SPDX list, not OSI approved ({lic['name']})"
    show(f"{repo}: {tag} -> {verdict}")
