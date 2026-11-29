# A toy mixture-of-experts layer: a router scores 8 experts for each token, and only the best 2 do the work.
# Plain Python: nothing to install, no network, no key. The numbers are made up, and the same on every run.
import math, random, time

def show(line):  # print one line after a short pause, so each line appears on its own
    time.sleep(0.5)
    print(line)

EXPERTS, TOP_K, WIDTH = 8, 2, 16  # 8 experts, 2 per token, 16 numbers in each token
rng = random.Random(66)
def matrix(rows, cols):  # made-up weights
    return [[rng.gauss(0, 1) for _ in range(cols)] for _ in range(rows)]
experts = [matrix(WIDTH, WIDTH) for _ in range(EXPERTS)]  # every expert is held in memory
router = matrix(EXPERTS, WIDTH)  # one row of scores for each expert

def apply(m, x):  # multiply a matrix by a token's numbers
    return [sum(w * v for w, v in zip(row, x)) for row in m]

def layer(x):  # score all 8 experts, run the best 2, mix their outputs by their shares
    scores = apply(router, x)
    best = sorted(range(EXPERTS), key=lambda e: scores[e], reverse=True)[:TOP_K]
    exps = [math.exp(scores[e]) for e in best]
    shares = [s / sum(exps) for s in exps]
    outs = [apply(experts[e], x) for e in best]  # only these 2 experts compute
    return best, shares, [sum(s * o[i] for s, o in zip(shares, outs)) for i in range(WIDTH)]

for t in range(1, 5):  # four made-up tokens
    best, shares, out = layer([rng.gauss(0, 1) for _ in range(WIDTH)])
    show(f"token {t}: expert {best[0]} ({shares[0]:.0%}) + expert {best[1]} ({shares[1]:.0%})")

held = EXPERTS * WIDTH * WIDTH + EXPERTS * WIDTH  # all 8 experts and the router
used = TOP_K * WIDTH * WIDTH + EXPERTS * WIDTH  # the router and 2 experts
show(f"weights held: {held:,} ({EXPERTS} experts x {WIDTH * WIDTH} + router {EXPERTS * WIDTH})")
show(f"weights used per token: {used:,} ({TOP_K} experts x {WIDTH * WIDTH} + router {EXPERTS * WIDTH})")
