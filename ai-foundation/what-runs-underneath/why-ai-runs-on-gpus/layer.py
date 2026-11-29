# One layer of a model is one matrix multiply: many multiply-adds, and none of them waits for another.
# Plain Python: nothing to install, no network, no key. The output is the same on every run.
import time

def show(line):  # print one line after a short pause, so each line appears on its own
    time.sleep(0.5)
    print(line)

# a tiny layer: 3 inputs -> 2 outputs, one weight per input for each output
weights = [[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]]
x = [1.0, 0.5, 2.0]

def output(w, x):  # one output: each input times its weight, all added up
    return sum(wi * xi for wi, xi in zip(w, x))

y = [output(w, x) for w in weights]  # the first output, then the second
y_back = [output(w, x) for w in reversed(weights)][::-1]  # the second output first
show(f"outputs: {y}")
show(f"second output first: {y_back}, same answer: {y == y_back}")
show(f"multiply-adds: {len(weights)} outputs x {len(x)} inputs = {len(weights) * len(x)}")

# a real-sized layer: 4096 inputs -> 4096 outputs (Llama 3 8B's model dimension)
n_in, n_out = 4096, 4096
work = n_in * n_out  # every output needs one multiply-add per input
show(f"layer {n_in} -> {n_out}: {work:,} multiply-adds for one token")

def rounds(work, workers):  # each worker does one multiply-add per round, all at the same time
    return -(-work // workers)  # rounded up

for workers in [1, 16384]:  # one at a time, then an RTX 4090's 16,384 fp32 units at once
    show(f"{workers:,} at a time: {rounds(work, workers):,} rounds")
