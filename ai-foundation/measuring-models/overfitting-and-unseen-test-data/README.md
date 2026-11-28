# Overfitting Explained: Why You Test on Unseen Data

Course: AI Foundation · Section: Measuring models

The lab from the SKILLii lesson video *Overfitting Explained: Why You Test on Unseen Data*. A model that fits its
training data too closely can score perfectly on that data and still do badly on data it never saw. As the
[scikit-learn user guide](https://scikit-learn.org/stable/modules/learning_curve.html) puts it: "If the training score
is high and the validation score is low, the estimator is overfitting".

| Script | What it shows | Cost to run |
|---|---|---|
| `fit.py` | Three models fitted to the same seven made-up training points, which lie on a rough line: a flat guess (the average, too simple), a straight line, and a curve that passes through every training point exactly (too complex). For each model it prints the mean squared error on the training points and on six test points that were kept out of training, then names the model with the lowest error on each | free |

The script uses only Python itself: nothing to install, no network, no key. It creates nothing and leaves nothing to
tidy up. The points are made up: each one sits 1 above or below the line y = 2x. It pauses half a second before each
model's line, so you can read the results one at a time.

## Run it

```bash
python fit.py
```

The data never changes, so the numbers are the same on every run.

## Recorded run

<!-- skillii-kit:run fit -->
Recorded run of `python fit.py` (29 Nov 2026):

```text
model   train error   test error
flat          16.98        14.69
line           0.98         1.02
curve          0.00         6.35
lowest train error: curve
lowest test error: line
```

This lab makes no paid request.
<!-- /skillii-kit:run fit -->
