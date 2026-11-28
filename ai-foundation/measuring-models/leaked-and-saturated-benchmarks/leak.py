# A leak check: how many 8-word runs of a test question also appear in a page of text?
# Plain Python: nothing to install, no network, no key. The output is the same on every run.
# The test question and the three pages are made up for this lab.
import re
import time

N = 8  # the length of one run, in words

TEST = "Which gas do plants take in from the air to make their food?"

PAGES = {
    "copy": "Quiz answers: which gas do plants take in from the air to make their food? Carbon dioxide.",
    "partial": "A science quiz asks which gas do plants take in from the soil.",
    "reworded": "Plants take in carbon dioxide from the air and use it to make food.",
}

def runs(text):  # every run of N words in a row, in lower case, without punctuation
    words = re.findall(r"[a-z0-9']+", text.lower())
    return [" ".join(words[i:i + N]) for i in range(len(words) - N + 1)]

test_runs = runs(TEST)
print("test:", TEST)
print(f"{N}-word runs in the test: {len(test_runs)}")
for name, page in PAGES.items():
    time.sleep(0.4)  # a short pause, so each page prints on its own
    found = sum(run in runs(page) for run in test_runs)
    print(f"{name:<9} {found} of {len(test_runs)} runs found = {found / len(test_runs):.0%}")
