"""
Quantum Computing, QML & Quantum Finance
Chapter 8: Grover Search and Amplitude Amplification | Lab STARTER

Complete each exercise below, then run this file and compare with the expected output.
Run:  python CH08_grover-search-and-amplitude-amplification_lab_starter.py
Needs: Python 3.10+ and NumPy
"""
import numpy as np

def uniform(n_qubits):  # equal amplitude on every basis state
    N = 2 ** n_qubits
    return np.ones(N) / np.sqrt(N)


# ======================================================================
# Exercise 1: Build the oracle
# Write oracle, which returns an N by N identity matrix with minus one
# at the marked position. Apply it to the uniform two-qubit state with
# item 2 marked and print the amplitudes.
# Expected output:
#   [ 0.5  0.5 -0.5  0.5]
# ======================================================================
print("--- Exercise 1 ---")
def oracle(N, marked):
    # TODO: start from np.eye(N) and flip the sign at [marked, marked]
    return np.eye(N)

print(np.round(oracle(4, 2) @ uniform(2), 3))


# ======================================================================
# Exercise 2: One Grover step
# Write diffusion, which returns two times the outer product of the
# uniform state with itself, minus the identity. Do one Grover step on
# two qubits with item 2 marked and print the probabilities.
# Expected output:
#   [0. 0. 1. 0.]
# ======================================================================
print("--- Exercise 2 ---")
def diffusion(N):
    s = np.ones(N) / np.sqrt(N)
    # TODO: return 2 * np.outer(s, s) - np.eye(N)
    return np.eye(N)

state = diffusion(4) @ oracle(4, 2) @ uniform(2)
print(np.round(state ** 2, 3))


# ======================================================================
# Exercise 3: Find the best count
# Write first peak, which keeps applying Grover steps while the marked
# probability still rises, and returns the step count and that
# probability. Compare it with the pi over four root N rule for 4, 5 and
# 6 qubits.
# Expected output:
#   4 (3, 0.961) 3
#   5 (4, 0.999) 4
#   6 (6, 0.997) 6
# ======================================================================
print("--- Exercise 3 ---")
def first_peak(n_qubits, marked=0):
    N = 2 ** n_qubits
    step = diffusion(N) @ oracle(N, marked)
    state, k = uniform(n_qubits), 0
    # TODO: while one more step raises state[marked] ** 2,
    # apply step and add 1 to k
    return k, round(float(state[marked] ** 2), 3)

for n_qubits in [4, 5, 6]:
    rule = int(np.floor(np.pi / 4 * np.sqrt(2 ** n_qubits)))
    print(n_qubits, first_peak(n_qubits), rule)
