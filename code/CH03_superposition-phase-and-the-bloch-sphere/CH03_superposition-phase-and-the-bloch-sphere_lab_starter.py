"""
Quantum Computing, QML & Quantum Finance
Chapter 3: Superposition, Phase and the Bloch Sphere | Lab STARTER

Complete each exercise below, then run this file and compare with the expected output.
Run:  python CH03_superposition-phase-and-the-bloch-sphere_lab_starter.py
Needs: Python 3.10+ and NumPy
"""
import numpy as np

H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
T = np.diag([1, np.exp(1j * np.pi / 4)])  # T gate: a 45 degree phase turn

def p0(s):  # probability of measuring 0
    return round(float(abs(s[0]) ** 2), 3)


# ======================================================================
# Exercise 1: Bloch coordinates
# Write bloch, which returns the x, y and z coordinates of a state,
# rounded to 3 places. Print them for amplitudes 0.6 and 0.8, then for
# 0.6 and 0.8 times i. What changed?
# Expected output:
#   (0.96, 0.0, -0.28) (0.0, 0.96, -0.28)
# ======================================================================
print("--- Exercise 1 ---")
def bloch(s):
    a, b = s
    # TODO: x and y are the real and imaginary parts of 2 * conj(a) * b
    # z is abs(a) ** 2 - abs(b) ** 2; round each to 3 places
    return (0.0, 0.0, 0.0)

print(bloch(np.array([0.6, 0.8])), bloch(np.array([0.6, 0.8j])))


# ======================================================================
# Exercise 2: From angles to a state
# Write ket, which takes theta and phi in degrees and returns the qubit
# state. Print the probability of 0 and the Bloch point for theta 60 and
# phi 90.
# Expected output:
#   0.75 (0.0, 0.866, 0.5)
# ======================================================================
print("--- Exercise 2 ---")
def ket(theta, phi):
    t, f = np.radians(theta), np.radians(phi)
    # TODO: amplitudes cos(t / 2) and exp(1j * f) * sin(t / 2)
    return np.array([1, 0], dtype=complex)

s = ket(60, 90)
print(p0(s), bloch(s))


# ======================================================================
# Exercise 3: Steer it with T gates
# Write through, which starts in the plus i state, applies k T gates,
# then H, and returns the probability of 0. Print it for k from 0 to 4,
# then the first k that gives 0.
# Expected output:
#   [0.5, 0.146, 0.0, 0.146, 0.5]
#   2
# ======================================================================
print("--- Exercise 3 ---")
def through(k):
    s = ket(90, 90)  # the plus i state
    # TODO: apply T to s, k times, then return p0(H @ s)
    return 0.0

print([through(k) for k in range(5)])
print(min([k for k in range(1, 9) if through(k) == 0], default=None))
