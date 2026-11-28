# AI Benchmarks Explained: What a Score Measures

Course: AI Foundation · Section: Measuring models

The lab from the SKILLii lesson video *AI Benchmarks Explained: What a Score Measures*. A benchmark score is a pass
rate on one fixed set of tasks. As the [SWE-bench paper](https://arxiv.org/abs/2310.06770) puts it: "The metric for
our benchmark is the percentage of task instances that are resolved."

| Script | What it shows | Cost to run |
|---|---|---|
| `bench.py` | A tiny benchmark of five fixed tasks, each checked by two tests, and two hand-written submissions, A and B, with one small function per task. A task counts as passed only when every one of its tests passes. It prints pass or fail for each task and submission, then each submission's score: tasks passed, out of five | free |

The script uses only Python itself: nothing to install, no network, no key. It creates nothing and leaves nothing to
tidy up. The tasks and both submissions are made up for the lab; neither submission was written by an AI model. It
pauses briefly before each task's line, so you can read the results one at a time.

## Run it

```bash
python bench.py
```

Nothing in it changes, so the output is the same on every run.

## Recorded run

<!-- skillii-kit:run bench -->
Recorded run of `python bench.py` (29 Nov 2026):

```text
task      A     B
add       pass  pass
largest   pass  fail
reverse   fail  pass
is_even   pass  fail
count_a   fail  pass
score A: 3 of 5 tasks passed = 60%
score B: 3 of 5 tasks passed = 60%
```

This lab makes no paid request.
<!-- /skillii-kit:run bench -->
