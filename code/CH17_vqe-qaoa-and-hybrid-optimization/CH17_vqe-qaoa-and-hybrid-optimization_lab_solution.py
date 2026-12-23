"""
Quantum Computing, QML & Quantum Finance
Chapter 17: VQE, QAOA and Hybrid Optimization | Lab SOLUTION

Reference solutions. Try the starter file first!
Run:  python CH17_vqe-qaoa-and-hybrid-optimization_lab_solution.py
Needs: Python 3.10+ and NumPy
"""
import itertools
from functools import reduce
import numpy as np

X = np.array([[0, 1], [1, 0]])
EDGES = [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4)]  # 5 nodes: a triangle plus a tail


# ======================================================================
# Exercise 1: Score a cut
# Write cut value, which counts the edges whose two ends are in
# different groups. Print it for the groups 0, 1, 0, 1, 0 and for all
# ones.
# Expected output:
#   4
#   0
# ======================================================================
print("--- Exercise 1 ---")
def cut_value(bits, edges):
    return sum(1 for i, j in edges if bits[i] != bits[j])

print(cut_value((0, 1, 0, 1, 0), EDGES))
print(cut_value((1, 1, 1, 1, 1), EDGES))


# ======================================================================
# Exercise 2: Brute force baseline
# Build the classical baseline. Score all 32 answers for the five node
# graph, then print the best cut and how many answers reach it.
# Expected output:
#   best cut 4 optimal answers 6
# ======================================================================
print("--- Exercise 2 ---")
answers = list(itertools.product([0, 1], repeat=5))
cuts = [cut_value(a, EDGES) for a in answers]
best = max(cuts)
print("best cut", best, "optimal answers", cuts.count(best))


# ======================================================================
# Exercise 3: QAOA expected cut
# Write expected cut for a depth one QAOA circuit on n qubits: equal
# amplitudes, a phase of gamma times each cut, then the RX mixer on
# every qubit. Grid search the angles and print the best expected cut
# and its ratio.
# Expected output:
#   QAOA expected cut 3.44 ratio 0.86
# ======================================================================
print("--- Exercise 3 ---")
def expected_cut(gamma, beta, edges, n):
    cut = np.array([cut_value(a, edges)
                    for a in itertools.product([0, 1], repeat=n)])
    state = np.ones(2 ** n, dtype=complex) / np.sqrt(2 ** n)
    state = np.exp(-1j * gamma * cut) * state
    rx = np.cos(beta) * np.eye(2) - 1j * np.sin(beta) * X
    state = reduce(np.kron, [rx] * n) @ state
    return float(np.abs(state) ** 2 @ cut)

angles = np.linspace(0, np.pi, 31)
top = max(expected_cut(g, b, EDGES, 5) for g in angles for b in angles / 2)
print("QAOA expected cut", round(top, 3), "ratio", round(top / best, 3))
