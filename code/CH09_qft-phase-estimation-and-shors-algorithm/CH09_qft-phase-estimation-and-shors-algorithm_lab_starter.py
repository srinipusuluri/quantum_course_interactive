"""
Quantum Computing, QML & Quantum Finance
Chapter 9: QFT, Phase Estimation and Shor's Algorithm | Lab STARTER

Complete each exercise below, then run this file and compare with the expected output.
Run:  python CH09_qft-phase-estimation-and-shors-algorithm_lab_starter.py
Needs: Python 3.10+ and NumPy
"""
from math import gcd
import numpy as np


# ======================================================================
# Exercise 1: Build and check the QFT
# Write qft, which returns the QFT matrix for n qubits: entry j, k is e
# to the 2 pi i j k over N, divided by root N. Check that the 2-qubit
# QFT is unitary and apply it to the zero state.
# Expected output:
#   True
#   [0.25 0.25 0.25 0.25]
# ======================================================================
print("--- Exercise 1 ---")
def qft(n):
    N = 2 ** n
    # TODO: j, k = np.meshgrid(np.arange(N), np.arange(N))
    # and return np.exp(2j * np.pi * j * k / N) / np.sqrt(N)
    return np.eye(N, dtype=complex)

F = qft(2)
print(np.allclose(F.conj().T @ F, np.eye(4)))
print(np.round(np.abs(F @ np.array([1, 0, 0, 0])) ** 2, 3))


# ======================================================================
# Exercise 2: Estimate a phase
# Write estimate phase, which builds the counting register for a phase
# phi on n qubits, applies the inverse QFT and returns the most likely
# reading divided by N. Try 0.25 with 3 qubits, then 0.7 with 4 and 8
# qubits.
# Expected output:
#   0.25 0.6875 0.69921875
# ======================================================================
print("--- Exercise 2 ---")
def estimate_phase(phi, n):
    N = 2 ** n
    register = np.exp(2j * np.pi * phi * np.arange(N)) / np.sqrt(N)
    # TODO: p = probabilities after the inverse QFT, qft(n).conj().T
    # then return the index of the largest p, divided by N
    return 0.0

print(estimate_phase(0.25, 3), estimate_phase(0.7, 4), estimate_phase(0.7, 8))


# ======================================================================
# Exercise 3: Factor 21
# Write shor classical, which finds the period r of a to the x mod N,
# returns None for the factors if r is odd or a to the r over 2 is minus
# one mod N, and otherwise the two gcds. Try a equal to 2, 4 and 5 for N
# equal to 21.
# Expected output:
#   2 (6, (7, 3))
#   4 (3, None)
#   5 (6, None)
# ======================================================================
print("--- Exercise 3 ---")
def shor_classical(a, N):
    r, value = 1, a % N
    while value != 1:
        r, value = r + 1, (value * a) % N
    # TODO: if r is odd or pow(a, r // 2, N) == N - 1: return r, None
    # else half = pow(a, r // 2, N) and return r and the two gcds
    return r, None

for a in [2, 4, 5]:
    print(a, shor_classical(a, 21))
