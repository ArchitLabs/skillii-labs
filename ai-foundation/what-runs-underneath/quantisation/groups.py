# One big weight spoils 4-bit for all the others, unless each group of 128 weights gets its own scale.
# Plain Python: nothing to install, no network, no key. The weights are made up, and the same on every run.
import random, time

def show(line):  # print one line after a short pause, so each line appears on its own
    time.sleep(0.5)
    print(line)

# the same 4,096 made-up weights as shrink.py, then one outlier far bigger than the rest
rng = random.Random(63)
weights = [rng.gauss(0, 0.02) for _ in range(4096)]
weights[100] = 0.5
size = sum(abs(w) for w in weights) / len(weights)
show(f"{len(weights):,} weights, one of them {weights[100]}, average size {size:.4f}")

def quantise(ws, bits=4):  # the same mapping as shrink.py, giving back what each weight becomes
    qmin, qmax = -2 ** (bits - 1), 2 ** (bits - 1) - 1
    scale = (max(ws) - min(ws)) / (qmax - qmin)
    zero = qmin - round(min(ws) / scale)
    return [scale * (min(qmax, max(qmin, round(w / scale + zero))) - zero) for w in ws]

def error(back):  # the average gap between a weight and what comes back, as a share of the average size
    return sum(abs(w - b) for w, b in zip(weights, back)) / len(weights) / size * 100

# one scale for all 4,096 weights: the outlier stretches the range for every weight
show(f"4-bit, one scale for all: average error {error(quantise(weights)):.2f}%")

# one scale for each group of 128 weights: only the outlier's own group is stretched
groups = [weights[i:i + 128] for i in range(0, len(weights), 128)]
grouped = [b for g in groups for b in quantise(g)]
show(f"4-bit, one scale per 128: average error {error(grouped):.2f}%")

# the price: each group keeps its own scale and zero point, 2 bytes each
extra = len(groups) * 4
show(f"{len(groups)} groups: {extra} more bytes, {(len(weights) * 4 + extra * 8) / len(weights):.2f} bits a weight")
