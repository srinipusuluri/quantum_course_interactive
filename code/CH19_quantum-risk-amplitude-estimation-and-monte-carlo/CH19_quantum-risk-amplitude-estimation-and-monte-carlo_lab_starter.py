"""
Quantum Computing, QML & Quantum Finance
Chapter 19: Quantum Risk: Amplitude Estimation and Monte Carlo | Lab STARTER

Complete each exercise below, then run this file and compare with the expected output.
Run:  python CH19_quantum-risk-amplitude-estimation-and-monte-carlo_lab_starter.py
Needs: Python 3.10+ and NumPy
"""
from math import erf, log, sqrt
import numpy as np

rng = np.random.default_rng(seed=5)  # fixed seed: same output every run
S0, DRIFT, VOL = 50.0, 0.05, 0.35    # a synthetic stock, one year ahead

def norm_cdf(x):
    return 0.5 * (1 + erf(x / sqrt(2)))

EXACT_DROP = norm_cdf((log(0.8) - (DRIFT - VOL ** 2 / 2)) / VOL)  # exact answer


# ======================================================================
# Exercise 1: Monte Carlo probability
# Write prob drop: simulate n one year prices and return the share that
# end below 80 percent of today's price. Compare 10,000 samples with the
# exact answer.
# Expected output:
#   MC 0.2683 exact 0.2725
# ======================================================================
print("--- Exercise 1 ---")
def prob_drop(n, level=0.8):
    z = rng.standard_normal(n)
    s_t = S0 * np.exp((DRIFT - VOL ** 2 / 2) + VOL * z)
    # TODO: return the share of s_t below level * S0
    return 0.0

print("MC", round(prob_drop(10_000), 4), "exact", round(EXACT_DROP, 4))


# ======================================================================
# Exercise 2: Value at risk
# Simulate 50,000 days of synthetic profit and loss. Write value at
# risk, which returns the loss at the given confidence level using a
# percentile. Print the 95 and 99 percent values.
# Expected output:
#   95% VaR 9637
#   99% VaR 13666
# ======================================================================
print("--- Exercise 2 ---")
pnl = rng.normal(200, 6_000, size=50_000)   # synthetic daily P&L in dollars

def value_at_risk(pnl, level):
    # TODO: return -np.percentile(pnl, 100 - level)
    return 0.0

print("95% VaR", round(value_at_risk(pnl, 95)))
print("99% VaR", round(value_at_risk(pnl, 99)))


# ======================================================================
# Exercise 3: Error scaling
# Estimate a probability of 0.3 by Monte Carlo, 300 times each with 100,
# 400, 1,600 and 6,400 samples. Print the average error. Each 4 times
# more samples should roughly halve it.
# Expected output:
#   100 0.0343
#   400 0.0195
#   1600 0.0084
#   6400 0.0043
# ======================================================================
print("--- Exercise 3 ---")
for n in (100, 400, 1600, 6400):
    # TODO: 300 times, compare np.mean(rng.random(n) < 0.3) with 0.3
    errors = [0.0]
    print(n, round(float(np.mean(errors)), 4))
