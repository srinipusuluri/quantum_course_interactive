"""
Quantum Computing, QML & Quantum Finance
Chapter 1: Quantum Computing: The Big Idea | Lab SOLUTION

Reference solutions. Try the starter file first!
Run:  python CH01_quantum-computing-the-big-idea_lab_solution.py
Needs: Python 3.10+ and NumPy
"""
import numpy as np

rng = np.random.default_rng(seed=1)  # fixed seed: same output every run
ZERO = np.array([1, 0], dtype=complex)
ONE = np.array([0, 1], dtype=complex)
H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
X = np.array([[0, 1], [1, 0]])  # the NOT gate: swaps the two amplitudes


# ======================================================================
# Exercise 1: Amplitudes to probabilities
# Write probabilities, which returns the probability of 0 and of 1 for a
# state, rounded to 3 places. Print it for the one state, and for X
# applied to the zero state.
# Expected output:
#   [0.0, 1.0]
#   [0.0, 1.0]
# ======================================================================
print("--- Exercise 1 ---")
def probabilities(state):
    return [round(float(abs(a) ** 2), 3) for a in state]

print(probabilities(ONE))
print(probabilities(X @ ZERO))


# ======================================================================
# Exercise 2: Normalize a state
# A valid state's probabilities add up to 1. Write normalize, which
# divides a vector by its length. Normalize amplitudes 3 and 4, then
# print the new probabilities.
# Expected output:
#   [0.36, 0.64]
#   1.0
# ======================================================================
print("--- Exercise 2 ---")
def normalize(v):
    v = np.array(v, dtype=complex)
    return v / np.linalg.norm(v)

state = normalize([3, 4])
print(probabilities(state))
print(round(sum(probabilities(state)), 3))


# ======================================================================
# Exercise 3: Interference with shots
# Write shots, which measures a state 500 times and returns how many
# zeros and ones came out. Compare H on the one state, then H applied
# twice to the one state.
# Expected output:
#   [259, 241]
#   [0, 500]
# ======================================================================
print("--- Exercise 3 ---")
def shots(state, n=500):
    p = np.abs(state) ** 2
    bits = rng.choice([0, 1], size=n, p=p / p.sum())
    return [int((bits == 0).sum()), int((bits == 1).sum())]

print(shots(H @ ONE))
print(shots(H @ (H @ ONE)))
