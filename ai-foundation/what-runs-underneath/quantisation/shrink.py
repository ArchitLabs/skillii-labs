# Store the same 4,096 weights at 16, 8 and 4 bits, then measure the bytes each takes and the rounding error.
# Plain Python: nothing to install, no network, no key. The weights are made up, and the same on every run.
import random, struct, time

def show(line):  # print one line after a short pause, so each line appears on its own
    time.sleep(0.5)
    print(line)

# 4,096 made-up weights, most of them near zero, as trained weights are
rng = random.Random(63)
weights = [rng.gauss(0, 0.02) for _ in range(4096)]
size = sum(abs(w) for w in weights) / len(weights)
show(f"{len(weights):,} weights, average size {size:.4f}")

# 16-bit: each weight as a half-precision float, 2 bytes
half = struct.pack(f"<{len(weights)}e", *weights)
back16 = struct.unpack(f"<{len(weights)}e", half)

def quantise(ws, bits):  # a scale and a zero point stretch the integer range over the weights
    qmin, qmax = -2 ** (bits - 1), 2 ** (bits - 1) - 1
    scale = (max(ws) - min(ws)) / (qmax - qmin)
    zero = qmin - round(min(ws) / scale)
    qs = [min(qmax, max(qmin, round(w / scale + zero))) for w in ws]
    return qs, [scale * (q - zero) for q in qs]

# 8-bit: one byte a weight
q8, back8 = quantise(weights, 8)
int8 = struct.pack(f"<{len(q8)}b", *q8)

# 4-bit: two weights packed into each byte
q4, back4 = quantise(weights, 4)
int4 = bytes((a + 8) | ((b + 8) << 4) for a, b in zip(q4[0::2], q4[1::2]))

show(f"weight 1: {weights[0]:.4f} -> 16-bit {back16[0]:.4f}, 8-bit {back8[0]:.4f}, 4-bit {back4[0]:.4f}")

def error(back):  # the average gap between a weight and what comes back, as a share of the average size
    return sum(abs(w - b) for w, b in zip(weights, back)) / len(weights) / size * 100

for name, stored, back in [("16-bit", half, back16), ("8-bit", int8, back8), ("4-bit", int4, back4)]:
    show(f"{name}: {len(stored):,} bytes of weights, average error {error(back):.2f}%")

params = 8.2e9  # Qwen3-8B: "Number of Parameters: 8.2B" on its model card
gb = [params * bytes_each / 1e9 for bytes_each in (2, 1, 0.5)]  # 2 bytes, 1 byte, half a byte a weight
show(f"8.2B weights: {gb[0]:.1f} GB at 16-bit, {gb[1]:.1f} GB at 8-bit, {gb[2]:.1f} GB at 4-bit")
