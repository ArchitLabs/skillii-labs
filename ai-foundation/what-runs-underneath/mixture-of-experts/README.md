# Mixture of Experts Explained: Total vs Active Parameters

Course: AI Foundation · Section: What runs underneath

The labs from the SKILLii lesson video *Mixture of Experts Explained: Total vs Active Parameters*. A
mixture-of-experts model sends each token to a few of its expert sub-networks, so it holds many more weights than
any one token uses. As [Mistral's announcement](https://mistral.ai/news/mixtral-of-experts) puts it, "Mixtral has
46.7B total parameters but only uses 12.9B parameters per token." Two numbers, two costs: the total sets the memory,
the active part sets the compute for each token.

| Script | What it shows | Cost to run |
|---|---|---|
| `count.py` | Counts [Mixtral 8x7B](https://huggingface.co/mistralai/Mixtral-8x7B-v0.1)'s weights from its `config.json`: one expert, all of them (total) and the ones each token goes through (active), then checks the count against the size of its weight files | free |
| `route.py` | A toy mixture-of-experts layer with made-up numbers: a router scores 8 experts for each of four tokens and sends each token to the best 2, then counts the weights held against the weights one token uses | free |

`count.py` reads two small JSON files from the model's Hugging Face repository at one fixed commit, `config.json`
(its sizes, number of experts and experts per token) and `model.safetensors.index.json` (the total size of its
weight files in bytes). It never downloads the weights. `route.py` needs no network at all.

The scripts use only Python itself: nothing to install, no key, no sign-in. They save nothing and leave nothing to
tidy up, and they need no GPU. The counts are worked out from the published settings, not measured on a GPU. Each
script pauses half a second before each line, so you can read the output one line at a time.

## Run it

```bash
python count.py
python route.py
```

Both scripts print the same lines every time: `count.py` reads a fixed version of the repository, and `route.py`
draws its made-up numbers from a fixed seed.

## Recorded run

<!-- skillii-kit:run count -->
Recorded run of `python count.py` (29 Nov 2026):

```text
mistralai/Mixtral-8x7B-v0.1: 32 layers, 8 experts in each, 2 used per token
one expert: 3 x 4,096 x 14,336 = 176,160,768 weights a layer
total: 46,702,792,704 weights (46.7B), all in memory
active: 12,879,925,248 weights (12.9B) per token, 28% of the total
one expert a layer: 7.2B; eight such models: 57.9B
weight files: 93,405,585,408 bytes, 2 bytes a weight
```

This lab makes no paid request.
<!-- /skillii-kit:run count -->

<!-- skillii-kit:run route -->
Recorded run of `python route.py` (29 Nov 2026):

```text
token 1: expert 1 (83%) + expert 3 (17%)
token 2: expert 4 (86%) + expert 7 (14%)
token 3: expert 2 (97%) + expert 6 (3%)
token 4: expert 5 (86%) + expert 0 (14%)
weights held: 2,176 (8 experts x 256 + router 128)
weights used per token: 640 (2 experts x 256 + router 128)
```

This lab makes no paid request.
<!-- /skillii-kit:run route -->
