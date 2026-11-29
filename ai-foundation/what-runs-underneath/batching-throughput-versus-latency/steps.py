# Continuous batching, step by step: a request that is done leaves, and a waiting one takes its slot.
# A counting model, not a timing: each step makes one token for every request in the batch.
# Plain Python: nothing to install, no network, no key. The output is the same on every run.
import time

def show(line):  # print one line after a short pause, so each line appears on its own
    time.sleep(0.5)
    print(line)

# eight requests waiting, and how many tokens each one writes
lengths = {"A": 3, "B": 8, "C": 2, "D": 5, "E": 4, "F": 7, "G": 1, "H": 6}
slots = 4  # how many requests one step can hold
waiting, running = list(lengths), {}

def fill():  # waiting requests take any free slot
    joined = []
    while waiting and len(running) < slots:
        n = waiting.pop(0)
        running[n] = lengths[n]
        joined.append(n)
    return joined

first = fill()
show(f"start: {' '.join(first)} in, {' '.join(waiting)} waiting")

step = 0
while running:
    step += 1
    finished = []
    for n in list(running):
        running[n] -= 1  # one more token for every request in the batch
        if running[n] == 0:
            del running[n]
            finished.append(n)
    if finished:  # the finished leave at once, and waiting ones join for the next step
        line = f"after step {step}: {' and '.join(finished)} done"
        joined = fill()
        if joined:
            line += f", {' '.join(joined)} joins"
        show(line)
