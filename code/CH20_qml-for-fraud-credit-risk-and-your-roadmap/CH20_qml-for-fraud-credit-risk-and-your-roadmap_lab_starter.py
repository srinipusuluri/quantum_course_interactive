"""
Quantum Computing, QML & Quantum Finance
Chapter 20: QML for Fraud, Credit Risk and Your Roadmap | Lab STARTER

Complete each exercise below, then run this file and compare with the expected output.
Run:  python CH20_qml-for-fraud-credit-risk-and-your-roadmap_lab_starter.py
Needs: Python 3.10+ and NumPy
"""
import numpy as np

rng = np.random.default_rng(seed=3)  # fixed seed: same output every run

def credit_scores(r, n=500):  # synthetic loans: about 10% default
    y = (r.random(n) < 0.1).astype(int)
    score = np.clip(0.3 + 0.35 * y + r.normal(0, 0.15, n), 0, 1)
    return y, score


# ======================================================================
# Exercise 1: Precision, recall, F1
# Write prf, which returns precision, recall and F1 for true labels and
# predictions, rounded to 3 places. Test it on ten small labelled cases.
# Expected output:
#   (0.6, 0.75, 0.667)
# ======================================================================
print("--- Exercise 1 ---")
def prf(y, pred):
    tp = int(np.sum((pred == 1) & (y == 1)))
    # TODO: precision = tp / flagged, recall = tp / real positives,
    # f1 = 2 * precision * recall / (precision + recall)
    return 0.0, 0.0, 0.0

y = np.array([0, 0, 1, 1, 0, 1, 0, 0, 0, 1])
pred = np.array([0, 1, 1, 0, 1, 1, 0, 0, 0, 1])
print(prf(y, pred))


# ======================================================================
# Exercise 2: Pick a threshold
# Score 500 synthetic loans. Flag a loan as a likely default when its
# score is above a threshold. Print precision, recall and F1 for
# thresholds 0.4, 0.5 and 0.6, and see the trade-off.
# Expected output:
#   0.4 (0.265, 0.917, 0.411)
#   0.5 (0.464, 0.812, 0.591)
#   0.6 (0.806, 0.604, 0.69)
# ======================================================================
print("--- Exercise 2 ---")
y, score = credit_scores(rng)
for t in (0.4, 0.5, 0.6):
    # TODO: flag = (score > t).astype(int), then print t and prf(y, flag)
    print(t, "TODO")


# ======================================================================
# Exercise 3: Report over seeds
# One run can mislead. Repeat the 0.5 threshold test with seeds 0 to 4,
# each a fresh synthetic dataset. Print the F1 per seed, then the mean
# and the spread.
# Expected output:
#   F1 per seed [0.678, 0.548, 0.638, 0.591, 0.562]
#   mean 0.603 spread 0.048
# ======================================================================
print("--- Exercise 3 ---")
f1s = []
for seed in range(5):
    # TODO: y, score = credit_scores(np.random.default_rng(seed))
    # then append the F1 at threshold 0.5
    f1s.append(0.0)
print("F1 per seed", f1s)
print("mean", round(float(np.mean(f1s)), 3), "spread", round(float(np.std(f1s)), 3))
