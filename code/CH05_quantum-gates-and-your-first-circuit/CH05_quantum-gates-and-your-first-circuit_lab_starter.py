"""
Quantum Computing, QML & Quantum Finance
Chapter 5: Quantum Gates and Your First Circuit | Lab STARTER

Complete each exercise below, then run this file and compare with the expected output.
Run:  python CH05_quantum-gates-and-your-first-circuit_lab_starter.py
Needs: Python 3.10+ and NumPy
"""
import numpy as np

I = np.eye(2)
X = np.array([[0, 1], [1, 0]])
H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
S = np.diag([1, 1j])
ZERO = np.array([1, 0], dtype=complex)

def probs(state):  # Born rule, rounded to 3 places
    return [round(float(abs(a) ** 2), 3) for a in state]


# ======================================================================
# Exercise 1: Is it unitary?
# Write unitary, which returns True when the conjugate transpose of U
# times U is the identity. Test X, H, and the matrix with rows 1, 1 and
# 0, 1.
# Expected output:
#   True True False
# ======================================================================
print("--- Exercise 1 ---")
def unitary(U):
    U = np.asarray(U)
    # TODO: compare U.conj().T @ U with I using np.allclose
    return False

print(unitary(X), unitary(H), unitary([[1, 1], [0, 1]]))


# ======================================================================
# Exercise 2: Build a rotation
# Write ry, the RY rotation matrix for an angle t. Print the
# probabilities of RY of pi and RY of pi over 3 on the zero state, and
# check RY of 0.7 is unitary.
# Expected output:
#   [0.0, 1.0] [0.75, 0.25] True
# ======================================================================
print("--- Exercise 2 ---")
def ry(t):
    # TODO: rows [cos(t/2), -sin(t/2)] and [sin(t/2), cos(t/2)]
    return I

print(probs(ry(np.pi) @ ZERO), probs(ry(np.pi / 3) @ ZERO), unitary(ry(0.7)))


# ======================================================================
# Exercise 3: Run a circuit
# Write run, which applies a list of gates to a state in order. Show
# that H, S, S, H acts like X, that H, S, H gives 50 50, and that
# swapping RY of pi over 3 and H changes the result.
# Expected output:
#   [0.0, 1.0] [0.5, 0.5]
#   [0.933, 0.067] [0.067, 0.933]
# ======================================================================
print("--- Exercise 3 ---")
def run(gates, state):
    # TODO: apply each gate in turn: state = g @ state
    return state

print(probs(run([H, S, S, H], ZERO)), probs(run([H, S, H], ZERO)))
print(probs(run([ry(np.pi / 3), H], ZERO)), probs(run([H, ry(np.pi / 3)], ZERO)))
