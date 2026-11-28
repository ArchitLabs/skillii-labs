# Overfitting: a model can score perfectly on the data it trained on, and still do badly on data it never saw.
# Plain Python: nothing to install, no network, no key. The data is made up, and the output is the same on every run.
import time

# training data: seven points on a rough line, y = 2x, each one off by 1
train_x = [0, 1, 2, 3, 4, 5, 6]
train_y = [1, 1, 5, 5, 9, 9, 13]
# test data: six new points from the same rough line, kept out of training
test_x = [0.5, 1.5, 2.5, 3.5, 4.5, 5.5]
test_y = [0, 4, 4, 8, 8, 12]

def flat(x):  # too simple: always guess the average y
    return sum(train_y) / len(train_y)

mx, my = sum(train_x) / len(train_x), sum(train_y) / len(train_y)
slope = sum((x - mx) * (y - my) for x, y in zip(train_x, train_y)) / sum((x - mx) ** 2 for x in train_x)
def line(x):  # the straight line closest to the training points
    return my + slope * (x - mx)

def curve(x):  # too complex: a curve through every training point exactly
    total = 0
    for i, (xi, yi) in enumerate(zip(train_x, train_y)):
        weight = 1
        for j, xj in enumerate(train_x):
            if j != i:
                weight *= (x - xj) / (xi - xj)
        total += yi * weight
    return total

def error(model, xs, ys):  # mean squared error: the average of the squared misses
    return sum((model(x) - y) ** 2 for x, y in zip(xs, ys)) / len(xs)

models = [("flat", flat), ("line", line), ("curve", curve)]
print("model   train error   test error")
for name, model in models:
    time.sleep(0.5)  # a short pause, so each model prints on its own
    print(f"{name:<5} {error(model, train_x, train_y):13.2f} {error(model, test_x, test_y):12.2f}")
time.sleep(0.5)
print("lowest train error:", min(models, key=lambda m: error(m[1], train_x, train_y))[0])
print("lowest test error:", min(models, key=lambda m: error(m[1], test_x, test_y))[0])
