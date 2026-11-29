# One GPU, many requests: one at a time, a static batch, and a continuous batch, counted step by step.
# A counting model, not a timing: each step makes one token for every request in the batch.
# Plain Python: nothing to install, no network, no key. The output is the same on every run.
import time

def show(line):  # print one line after a short pause, so each line appears on its own
    time.sleep(0.5)
    print(line)

# the same eight requests, and how many tokens each one writes
lengths = {"A": 3, "B": 8, "C": 2, "D": 5, "E": 4, "F": 7, "G": 1, "H": 6}
slots = 4  # how many requests one step can hold

def static(size):  # a fixed group runs until its longest request is done
    names, done, step = list(lengths), {}, 0
    for i in range(0, len(names), size):
        group = names[i:i + size]
        step += max(lengths[n] for n in group)
        for n in group:
            done[n] = step  # the whole group comes back together
    return step, done

def continuous(size):  # at every step, finished requests leave and waiting ones join
    waiting, running, done, step = list(lengths), {}, {}, 0
    while waiting or running:
        while waiting and len(running) < size:
            n = waiting.pop(0)
            running[n] = lengths[n]
        step += 1
        for n in list(running):
            running[n] -= 1  # one more token for every request in the batch
            if running[n] == 0:
                done[n] = step
                del running[n]
    return step, done

total = sum(lengths.values())
show(f"{len(lengths)} requests, {total} tokens to write, {slots} slots")
runs = [("one at a time", 1, static(1)),
        (f"static batch of {slots}", slots, static(slots)),
        (f"continuous batch of {slots}", slots, continuous(slots))]
for label, size, (steps, done) in runs:
    busy = total / (steps * size)  # tokens written out of all the places: steps x slots
    show(f"{label}: {steps} steps, {total / steps:.1f} tokens a step, slots busy {busy:.0%}")

for label, (steps, done) in [("static", static(slots)), ("continuous", continuous(slots))]:
    finish = " ".join(f"{n}{done[n]}" for n in lengths)
    show(f"{label}, done at step: {finish} (average {sum(done.values()) / len(done):.1f})")
