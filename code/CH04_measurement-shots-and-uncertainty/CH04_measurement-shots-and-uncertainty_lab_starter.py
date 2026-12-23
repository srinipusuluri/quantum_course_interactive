"""
Quantum Computing, QML & Quantum Finance
Chapter 4: Measurement, Shots and Uncertainty | Lab STARTER

Complete each exercise below, then run this file and compare with the expected output.
Run:  python CH04_measurement-shots-and-uncertainty_lab_starter.py
Needs: Python 3.10+ and NumPy
"""
import math
import numpy as np

rng = np.random.default_rng(seed=40)  # fixed seed: same output every run


# ======================================================================
# Exercise 1: Counts to estimates
# Write estimate, which takes a counts dictionary and returns the
# estimated probability of 1 and the expectation of Z, each rounded to 3
# places. Try 612 zeros and 388 ones, then 47 and 3.
# Expected output:
#   (0.388, 0.224)
#   (0.06, 0.88)
# ======================================================================
print("--- Exercise 1 ---")
def estimate(counts):
    shots = counts['0'] + counts['1']
    # TODO: p1 = ones / shots, and the expectation of Z is 1 - 2 * p1
    return (0.0, 0.0)

print(estimate({'0': 612, '1': 388}))
print(estimate({'0': 47, '1': 3}))


# ======================================================================
# Exercise 2: Shots you need
# Write needed, which returns the shots for a target standard error,
# rounded up. Print it for a 50 percent outcome at 0.01, and for a 5
# percent fraud rate at 0.005.
# Expected output:
#   2500 1900
# ======================================================================
print("--- Exercise 2 ---")
def needed(p, eps):
    # TODO: math.ceil of p * (1 - p) / eps ** 2
    return 0

print(needed(0.5, 0.01), needed(0.05, 0.005))


# ======================================================================
# Exercise 3: A 95 percent interval
# Write interval, which simulates a qubit with a true probability of 1
# of 0.1, then returns the estimate and its 95 percent interval, using
# 1.96 standard errors. Compare 100 and 10000 shots.
# Expected output:
#   100 (0.12, 0.0563, 0.1837)
#   10000 (0.1001, 0.0942, 0.106)
# ======================================================================
print("--- Exercise 3 ---")
def interval(p_true, shots):
    p_hat = rng.binomial(shots, p_true) / shots
    # TODO: se = math.sqrt(p_hat * (1 - p_hat) / shots)
    # return p_hat and p_hat minus and plus 1.96 * se, rounded to 4
    return (round(p_hat, 4), 0.0, 0.0)

for n in (100, 10000):
    print(n, interval(0.1, n))
