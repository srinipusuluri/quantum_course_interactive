"""
Quantum Computing, QML & Quantum Finance
Chapter 6: Entanglement, CNOT and Bell States | Lab SOLUTION

Reference solutions. Try the starter file first!
Run:  python CH06_entanglement-cnot-and-bell-states_lab_solution.py
Needs: Python 3.10+ and NumPy
"""
import numpy as np

ZERO, ONE = np.array([1.0, 0.0]), np.array([0.0, 1.0])
I = np.eye(2)
H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
CNOT = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]])
PLUS, MINUS = H @ ZERO, H @ ONE

def amps(v):  # rounded amplitudes as a plain list
    return [round(float(a), 3) + 0.0 for a in v]


# ======================================================================
# Exercise 1: Tensor products
# Use the kron function to build the two-qubit state one, plus, then
# plus, minus. Print their amplitudes in the order 00, 01, 10, 11.
# Expected output:
#   [0.0, 0.0, 0.707, 0.707]
#   [0.5, -0.5, 0.5, -0.5]
# ======================================================================
print("--- Exercise 1 ---")
one_plus = np.kron(ONE, PLUS)
plus_minus = np.kron(PLUS, MINUS)
print(amps(one_plus))
print(amps(plus_minus))


# ======================================================================
# Exercise 2: All four Bell states
# Write bell, which applies H to qubit 0 and then CNOT to a two-qubit
# start state. Print the result for starts 00, 01, 10 and 11.
# Expected output:
#   00 [0.707, 0.0, 0.0, 0.707]
#   01 [0.0, 0.707, 0.707, 0.0]
#   10 [0.707, 0.0, 0.0, -0.707]
#   11 [0.0, 0.707, -0.707, 0.0]
# ======================================================================
print("--- Exercise 2 ---")
def bell(a, b):
    start = np.kron(a, b)
    return CNOT @ np.kron(H, I) @ start

for name, a, b in [('00', ZERO, ZERO), ('01', ZERO, ONE),
                   ('10', ONE, ZERO), ('11', ONE, ONE)]:
    print(name, amps(bell(a, b)))


# ======================================================================
# Exercise 3: Entangled or not?
# Write entangled, using the singular value trick from the demo. Test
# the Bell state from 01, the product plus, minus, and a controlled Z
# gate applied to plus, plus.
# Expected output:
#   True False True
# ======================================================================
print("--- Exercise 3 ---")
def entangled(state):
    s = np.linalg.svd(state.reshape(2, 2), compute_uv=False)
    return bool((s > 1e-9).sum() > 1)

CZ = np.diag([1, 1, 1, -1])
print(entangled(bell(ZERO, ONE)), entangled(np.kron(PLUS, MINUS)),
      entangled(CZ @ np.kron(PLUS, PLUS)))
