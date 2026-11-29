# Why AI Runs on GPUs, Not CPUs

Course: AI Foundation · Section: What runs underneath

The lab from the SKILLii lesson video *Why AI Runs on GPUs, Not CPUs*. One layer of a model is a matrix multiply:
every output is its inputs times their weights, all added up, and no output waits for another. As the
[Stanford CS231n notes](https://cs231n.github.io/neural-networks-1/) put it, "The forward pass of a fully-connected
layer corresponds to one matrix multiplication followed by a bias offset", and
[Dive into Deep Learning](https://d2l.ai/chapter_computational-performance/hardware.html) says "A GPU dedicates its die
area to thousands of arithmetic units".

| Script | What it shows | Cost to run |
|---|---|---|
| `layer.py` | A tiny layer, 3 inputs and 2 outputs, worked out in both orders to show the outputs do not depend on each other; its multiply-adds counted; the multiply-adds in one real-sized layer, 4096 inputs by 4096 outputs, for one token; and how many rounds that work takes one at a time, and 16,384 at a time (the fp32 units of an RTX 4090, each doing one fused multiply-add per cycle, from Dive into Deep Learning's Hardware chapter) | free |

The script uses only Python itself: nothing to install, no network, no key. It creates nothing and leaves nothing to
tidy up. It measures nothing on your machine and needs no GPU: the rounds are a count, where each worker does one
multiply-add per round. A real GPU also spends time moving data, so treat the rounds as the shape of the work, not a
timing. It pauses half a second before each line, so you can read the output one line at a time.

## Run it

```bash
python layer.py
```

Nothing in the script changes between runs, so the numbers are the same every time.

## Recorded run

<!-- skillii-kit:run layer -->
Recorded run of `python layer.py` (29 Nov 2026):

```text
outputs: [8.0, 18.5]
second output first: [8.0, 18.5], same answer: True
multiply-adds: 2 outputs x 3 inputs = 6
layer 4096 -> 4096: 16,777,216 multiply-adds for one token
1 at a time: 16,777,216 rounds
16,384 at a time: 1,024 rounds
```

This lab makes no paid request.
<!-- /skillii-kit:run layer -->
