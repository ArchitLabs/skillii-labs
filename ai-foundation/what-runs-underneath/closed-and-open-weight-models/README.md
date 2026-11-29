# Open-Weight vs Closed AI Models: What Changes?

Course: AI Foundation · Section: What runs underneath

The labs from the SKILLii lesson video *Open-Weight vs Closed AI Models: What Changes?*. They show the two ways of
getting a model: with open weights you receive the model's files; with a closed model you send a request to the
provider and get back an answer and a bill.

- **`weights.py`** is plain Python. It asks the Hugging Face Hub for the file list of an open-weight model,
  Qwen3-8B, at one exact version (a fixed commit), without downloading any of the files. It prints how many files the
  repository holds, how many of them are weights and how large they are, and the checksum of the first weights file.
- **`api.py`** uses the Anthropic Python SDK to ask a closed model, Claude Opus 5.5, one short question. It prints the
  host the request went to, the answer, the tokens the response reports, and what the request cost.

The price in `prices.py` is Claude Opus 5.5's, as of 29 November 2026.
[Check the pricing page](https://platform.claude.com/docs/en/about-claude/pricing) before relying on it.

| Script | What it shows | Cost to run |
|---|---|---|
| `weights.py` | An open-weight model's files: how many, the weights' size, a checksum | free: no key, nothing downloaded beyond the file list |
| `api.py` | A closed model reached through its provider's API: the answer, the tokens, the cost | well under one cent on a typical run (one short paid reply; the recorded run below prints its cost) |

## Run it

```
python weights.py

pip install anthropic
export ANTHROPIC_API_KEY=...   # your own key
python api.py
```

`weights.py` prints the same lines every time, because it reads one fixed version of the repository. The token
counts and the cost in `api.py` can change from run to run.

## Recorded run

<!-- skillii-kit:run weights -->
Recorded run of `python weights.py` (29 Nov 2026):

```text
open weights: Qwen/Qwen3-8B at revision b968826
files in the repository: 15
the weights: 5 .safetensors files, 16.4 GB
model-00001-of-00005.safetensors: sha256 31d6a825ae35
```

This lab makes no paid request.
<!-- /skillii-kit:run weights -->

<!-- skillii-kit:run api -->
Recorded run of `python api.py` (29 Nov 2026):

```text
closed weights: claude-opus-5-5, reached at api.anthropic.com
answer: 391
tokens: 25 in, 10 out
cost: $0.000300
```

One run cost $0.0003 at the prices in the code.
<!-- /skillii-kit:run api -->
