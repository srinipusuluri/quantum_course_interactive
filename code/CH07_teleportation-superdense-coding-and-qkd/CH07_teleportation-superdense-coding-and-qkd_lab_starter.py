"""
Quantum Computing, QML & Quantum Finance
Chapter 7: Teleportation, Superdense Coding and QKD | Lab STARTER

Complete each exercise below, then run this file and compare with the expected output.
Run:  python CH07_teleportation-superdense-coding-and-qkd_lab_starter.py
Needs: Python 3.10+ and NumPy
"""
import numpy as np

rng = np.random.default_rng(seed=3)  # fixed seed: same output every run


# ======================================================================
# Exercise 1: Sift a BB84 key
# Write sift, which keeps only the positions where Alice's basis equals
# Bob's basis, and returns Alice's kept bits and Bob's kept bits. Try it
# on the eight photons given.
# Expected output:
#   ([1, 1, 0, 0, 0], [1, 1, 0, 0, 0])
# ======================================================================
print("--- Exercise 1 ---")
def sift(a_bits, a_basis, b_basis, b_bits):
    # TODO: keep positions where a_basis equals b_basis
    return [], []

print(sift([1, 0, 1, 1, 0, 0, 1, 0], [0, 1, 1, 0, 0, 1, 0, 1],
           [0, 0, 1, 1, 0, 1, 1, 1], [1, 1, 1, 0, 0, 0, 0, 0]))


# ======================================================================
# Exercise 2: Error rate and abort
# Write qber, which returns the share of positions where two keys
# differ, rounded to 3 places, plus the word abort if it is above 0.11,
# otherwise keep. Test two pairs of keys.
# Expected output:
#   (0.1, 'keep')
#   (0.2, 'abort')
# ======================================================================
print("--- Exercise 2 ---")
def qber(a_key, b_key, limit=0.11):
    # TODO: count differing positions, divide by the key length,
    # round to 3 places, and compare with limit
    return 0.0, "keep"

print(qber([0, 1, 1, 0, 1, 0, 0, 1, 1, 0], [0, 1, 1, 0, 1, 0, 0, 1, 1, 1]))
print(qber([0, 1, 1, 0, 1, 0, 0, 1, 1, 0], [1, 1, 1, 0, 1, 0, 0, 1, 0, 0]))


# ======================================================================
# Exercise 3: Catch the eavesdropper
# Write read, which returns the bit when the two bases match and a
# random bit otherwise. Then run a thousand photons with and without an
# intercept and resend eavesdropper and compare the error rates.
# Expected output:
#   (0.0, 'keep')
#   (0.241, 'abort')
# ======================================================================
print("--- Exercise 3 ---")
def read(bit, sent_basis, read_basis):
    # TODO: same basis -> bit; different basis -> int(rng.integers(0, 2))
    return bit

def run(n, eve):
    a_bits, a_basis = rng.integers(0, 2, n), rng.integers(0, 2, n)
    sent, basis = list(a_bits), list(a_basis)
    if eve:  # Eve reads in her own random basis and resends
        e_basis = rng.integers(0, 2, n)
        sent = [read(b, s, e) for b, s, e in zip(a_bits, a_basis, e_basis)]
        basis = list(e_basis)
    b_basis = rng.integers(0, 2, n)
    b_bits = [read(b, s, r) for b, s, r in zip(sent, basis, b_basis)]
    a_key, b_key = sift(a_bits, a_basis, b_basis, b_bits)
    return qber(a_key, b_key)

print(run(1000, eve=False))
print(run(1000, eve=True))
