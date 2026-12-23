"""
Quantum Computing, QML & Quantum Finance
Chapter 10: Noise, Decoherence and Error Correction | Lab STARTER

Complete each exercise below, then run this file and compare with the expected output.
Run:  python CH10_noise-decoherence-and-error-correction_lab_starter.py
Needs: Python 3.10+ and NumPy
"""
import numpy as np

rng = np.random.default_rng(seed=5)  # fixed seed: same output every run
X = np.array([[0, 1], [1, 0]])
rho0 = np.array([[1, 0], [0, 0]], dtype=complex)  # density matrix of |0>


# ======================================================================
# Exercise 1: Noise versus depth
# Write p correct, which applies X depth times, each followed by
# depolarizing noise with probability p, and returns the chance of
# reading 0, rounded to 3 places. Try depths 10 and 50 with 2 percent
# noise.
# Expected output:
#   0.909 0.682
# ======================================================================
print("--- Exercise 1 ---")
def p_correct(depth, p):
    rho = rho0
    for _ in range(depth):
        # TODO: rho = (1 - p) * (X @ rho @ X) + p * np.eye(2) / 2
        rho = X @ rho @ X
    return round(float(rho[0, 0].real), 3)

print(p_correct(10, 0.02), p_correct(50, 0.02))


# ======================================================================
# Exercise 2: Find a depth budget
# Write depth budget, which adds X gates in pairs while the chance of
# reading 0 stays at least 0.9, and returns the largest depth. Compare 1
# percent noise with 0.1 percent noise.
# Expected output:
#   22 224
# ======================================================================
print("--- Exercise 2 ---")
def depth_budget(p, target=0.9):
    depth = 0
    # TODO: while p_correct(depth + 2, p) >= target, add 2 to depth
    return depth

print(depth_budget(0.01), depth_budget(0.001))


# ======================================================================
# Exercise 3: Repetition code
# Write decode, a majority vote over three bits, and logical error,
# which encodes 0, flips each copy with probability p, decodes, and
# returns the share of wrong answers. Compare with the formula for p of
# 0.05 and 0.2.
# Expected output:
#   0.05 0.009 0.007
#   0.2 0.104 0.104
# ======================================================================
print("--- Exercise 3 ---")
def encode(bit):
    return np.array([bit, bit, bit])

def decode(bits):
    # TODO: return 1 if at least two of the bits are 1, else 0
    return int(bits[0])

def logical_error(p, trials=20_000):
    wrong = 0
    for _ in range(trials):
        noisy = encode(0) ^ (rng.random(3) < p)  # each copy flips with prob p
        # TODO: add 1 to wrong when decode(noisy) is not 0
    return round(wrong / trials, 3)

for p in [0.05, 0.2]:
    print(p, logical_error(p), round(3 * p**2 - 2 * p**3, 3))
