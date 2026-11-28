# Votes to a ranking, then one task check on the same three models.
# Plain Python: nothing to install, no network, no key. The output is the same on every run.
# The models, the votes and the answers are made up for this lab.
import json
import math
import time

# Side-by-side votes: (winner, loser) and how many people chose that way.
VOTES = {
    ("chatty", "terse"): 8, ("terse", "chatty"): 2,
    ("chatty", "plain"): 7, ("plain", "chatty"): 3,
    ("plain", "terse"): 7, ("terse", "plain"): 3,
}
MODELS = ["chatty", "plain", "terse"]
won = {m: sum(n for (w, l), n in VOTES.items() if w == m) for m in MODELS}

# Bradley-Terry: a strength s for each model, so that the chance
# a beats b is s[a] / (s[a] + s[b]), fitted to the votes.
s = {m: 1.0 for m in MODELS}
for _ in range(200):
    for m in MODELS:
        s[m] = won[m] / sum(n / (s[w] + s[l]) for (w, l), n in VOTES.items() if m in (w, l))

# Score on an Elo-style scale: 1000 is the middle; 400 more means 10 to 1 odds of winning.
mid = math.prod(s.values()) ** (1 / 3)
print(f"votes: {sum(VOTES.values())} side-by-side comparisons")
for rank, m in enumerate(sorted(MODELS, key=s.get, reverse=True), 1):
    score = 1000 + 400 * math.log10(s[m] / mid)
    print(f"{rank}. {m:<7} score {score:4.0f}   won {won[m]} of 20 votes")

# Your task: reply with JSON only, holding the total of 19.99 and 5.01.
ANSWERS = {
    "chatty": "Sure! Here is the total: **25.00**",
    "plain": '{"total": 25.0}',
    "terse": '{"sum": 25}',
}

def check(answer):  # passes only JSON with the right total
    try:
        return json.loads(answer).get("total") == 25
    except (ValueError, AttributeError):
        return False

print("task: JSON only, the total of 19.99 and 5.01")
for m, answer in ANSWERS.items():
    time.sleep(0.4)  # a short pause, so each answer prints on its own
    print(f"{m:<7} {'PASS' if check(answer) else 'FAIL'}  {answer}")
