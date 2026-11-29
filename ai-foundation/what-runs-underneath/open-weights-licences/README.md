# Open Weights vs Open Source AI: Read the License

Course: AI Foundation · Section: What runs underneath

The lab from the SKILLii lesson video *Open Weights vs Open Source AI: Read the License*. It shows that open weights
come with very different licences, and how to check which kind a model has before you build on it.

- **`licences.py`** is plain Python. It downloads the SPDX License List, the standard list of software licences in
  which each licence is marked as approved by the Open Source Initiative or not. Then it asks the Hugging Face Hub for
  the model card details of four open-weight models (Qwen3-8B, DeepSeek-R1, Llama 3.1 8B Instruct and Gemma 3 1B
  instruct) and prints the licence each card names. A licence on the SPDX list and approved by the OSI is a standard
  open-source licence. A licence that is not on the list is the model's own, and you need to read its terms.

| Script | What it shows | Cost to run |
|---|---|---|
| `licences.py` | Each model's licence tag, and whether it is a standard OSI-approved licence | free: no key, two public JSON sources, nothing downloaded beyond them |

## Run it

```
python licences.py
```

The script reads the Hub's current model details, so a model's licence tag can change if its publisher changes the
card, and the SPDX list grows with each new version.

## Recorded run

<!-- skillii-kit:run licences -->
Recorded run of `python licences.py` (29 Nov 2026):

```text
SPDX licence list 3.29.0: 740 licences
Qwen/Qwen3-8B: apache-2.0 -> OSI approved (Apache License 2.0)
deepseek-ai/DeepSeek-R1: mit -> OSI approved (MIT License)
meta-llama/Llama-3.1-8B-Instruct: llama3.1 -> not on the SPDX list: read its own terms
google/gemma-3-1b-it: gemma -> not on the SPDX list: read its own terms
```

This lab makes no paid request.
<!-- /skillii-kit:run licences -->
