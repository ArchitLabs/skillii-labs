# LLM Leaderboards: Votes Aren't Your Use Case

Course: AI Foundation · Section: Measuring models

The lab from the SKILLii lesson video *LLM Leaderboards: Votes Aren't Your Use Case*. Arena ranks models from
side-by-side votes: people compare two anonymous answers and pick the one they prefer. Its team turns those votes into
scores with the [Bradley-Terry model](https://lmsys.org/blog/2023-12-07-leaderboard/). This lab does a small version of
that by hand, then runs the same three models on one check from a task of your own.

| Script | What it shows | Cost to run |
|---|---|---|
| `votes.py` | Turns 30 made-up side-by-side votes between three models into Bradley-Terry strengths and Elo-style scores, then checks each model's answer to one task: reply with JSON only, holding a total. The model ranked first by votes fails the check | free |

The script uses only Python itself: nothing to install, no network, no key. It creates nothing and leaves nothing to
tidy up. The models, the votes and the answers are made up for the lab. It pauses briefly before each answer's line, so
you can read the results one at a time.

## Run it

```bash
python votes.py
```

Nothing in it changes, so the output is the same on every run.

## Recorded run

<!-- skillii-kit:run votes -->
Recorded run of `python votes.py` (29 Nov 2026):

```text
votes: 30 side-by-side comparisons
1. chatty  score 1131   won 15 of 20 votes
2. plain   score 1000   won 10 of 20 votes
3. terse   score  869   won 5 of 20 votes
task: JSON only, the total of 19.99 and 5.01
chatty  FAIL  Sure! Here is the total: **25.00**
plain   PASS  {"total": 25.0}
terse   FAIL  {"sum": 25}
```

This lab makes no paid request.
<!-- /skillii-kit:run votes -->
