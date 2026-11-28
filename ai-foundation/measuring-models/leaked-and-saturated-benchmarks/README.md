# Why AI Benchmark Scores Mislead: Leaks and Saturation

Course: AI Foundation · Section: Measuring models

The lab from the SKILLii lesson video *Why AI Benchmark Scores Mislead: Leaks and Saturation*. A test question has
leaked when its text sits in the data a model learned from. One way to look for a leak, as Deng and colleagues did with
their [retrieval-based system](https://arxiv.org/abs/2311.09783), is to search for overlap between the benchmark and
the text a model was trained on. This lab does a small version of that by hand.

| Script | What it shows | Cost to run |
|---|---|---|
| `leak.py` | Splits one test question into runs of 8 words in a row, then counts how many of those runs appear in each of three pages: one that copies the question, one that shares only its start, and one that teaches the same answer in other words. A copy is found; a reworded page is not | free |

The script uses only Python itself: nothing to install, no network, no key. It creates nothing and leaves nothing to
tidy up. The question and the three pages are made up for the lab. It pauses briefly before each page's line, so you
can read the results one at a time.

## Run it

```bash
python leak.py
```

Nothing in it changes, so the output is the same on every run.

## Recorded run

<!-- skillii-kit:run leak -->
Recorded run of `python leak.py` (29 Nov 2026):

```text
test: Which gas do plants take in from the air to make their food?
8-word runs in the test: 6
copy      6 of 6 runs found = 100%
partial   1 of 6 runs found = 17%
reworded  0 of 6 runs found = 0%
```

This lab makes no paid request.
<!-- /skillii-kit:run leak -->
