"""
Quantum Computing, QML & Quantum Finance
Chapter 2: Qubits, Amplitudes and Dirac Notation | Lab STARTER

Complete each exercise below, then run this file and compare with the expected output.
Run:  python CH02_qubits-amplitudes-and-dirac-notation_lab_starter.py
Needs: Python 3.10+ and NumPy
"""
import numpy as np

ZERO = np.array([1, 0], dtype=complex)
ONE = np.array([0, 1], dtype=complex)
H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)

def probs(state):  # Born rule, rounded to 3 places
    return [round(float(abs(a) ** 2), 3) for a in state]


# ======================================================================
# Exercise 1: Magnitude squared
# Write born, which returns the probability for one complex amplitude,
# rounded to 3 places. Print it for 0.6, for 0.8 times i, and for minus
# 0.8. Notice the phase does not change the probability.
# Expected output:
#   0.36 0.64 0.64
# ======================================================================
print("--- Exercise 1 ---")
def born(z):
    # TODO: return the size of z, squared, rounded to 3 places
    return 0.0

print(born(0.6), born(0.8j), born(-0.8))


# ======================================================================
# Exercise 2: Normalize complex amplitudes
# The amplitudes 2 and 1 minus i are not a valid state. Write normalize,
# then print the original length, the new probabilities and their sum.
# Expected output:
#   2.449
#   [0.667, 0.333] 1.0
# ======================================================================
print("--- Exercise 2 ---")
def normalize(v):
    v = np.array(v, dtype=complex)
    # TODO: divide v by np.linalg.norm(v)
    return v

raw = [2, 1 - 1j]
print(round(float(np.linalg.norm(raw)), 3))
state = normalize(raw)
print(probs(state), round(sum(probs(state)), 3))


# ======================================================================
# Exercise 3: Global versus relative phase
# Build a, which is 0.6 for zero and 0.8 for one, times a global phase
# of i. Build b with amplitudes 0.6 and minus 0.8. Print the
# probabilities of each before and after H.
# Expected output:
#   a [0.36, 0.64] [0.98, 0.02]
#   b [0.36, 0.64] [0.02, 0.98]
# ======================================================================
print("--- Exercise 3 ---")
a = np.array([0.6, 0.8], dtype=complex)  # TODO: multiply by 1j
b = np.array([0.6, 0.8], dtype=complex)  # TODO: make the 0.8 negative
print('a', probs(a), probs(H @ a))
print('b', probs(b), probs(H @ b))
