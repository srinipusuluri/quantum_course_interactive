"""
Quantum Computing, QML & Quantum Finance
Chapter 11: Quantum Hardware, Software and the Cloud | Lab SOLUTION

Reference solutions. Try the starter file first!
Run:  python CH11_quantum-hardware-software-and-the-cloud_lab_solution.py
Needs: Python 3.10+ and NumPy
"""
import numpy as np

def rz(t): return np.diag([np.exp(-0.5j * t), np.exp(0.5j * t)])
def rx(t): return np.array([[np.cos(t / 2), -1j * np.sin(t / 2)],
                            [-1j * np.sin(t / 2), np.cos(t / 2)]])
X = np.array([[0, 1], [1, 0]])
Z = np.diag([1, -1])


# ======================================================================
# Exercise 1: Measure circuit depth
# Write depth, which places each gate one layer after the latest gate on
# any of its qubits and returns the number of layers. Find the depth of
# the two circuits given.
# Expected output:
#   3
#   2
# ======================================================================
print("--- Exercise 1 ---")
def depth(circuit):
    level = {}
    for gate in circuit:
        layer = 1 + max(level.get(q, 0) for q in gate[1:])
        for q in gate[1:]:
            level[q] = layer
    return max(level.values(), default=0)

print(depth([("h", 0), ("h", 1), ("cx", 0, 1), ("h", 2), ("cx", 1, 2)]))
print(depth([("h", 0), ("h", 1), ("h", 2), ("h", 3), ("cx", 0, 1), ("cx", 2, 3)]))


# ======================================================================
# Exercise 2: Native gates, up to phase
# Write same up to phase, which says whether two gates match apart from
# a global phase. Check X against an X rotation by pi, Z against a Z
# rotation by pi, and X against a Z rotation by pi.
# Expected output:
#   True True False
# ======================================================================
print("--- Exercise 2 ---")
def same_up_to_phase(a, b):
    return bool(np.isclose(abs(np.vdot(a.ravel(), b.ravel())), a.shape[0]))

print(same_up_to_phase(X, rx(np.pi)), same_up_to_phase(Z, rz(np.pi)),
      same_up_to_phase(X, rz(np.pi)))


# ======================================================================
# Exercise 3: Count SWAPs on a line
# Write swaps on line for five qubits in a line. For each CNOT, swap the
# control one step toward the target until they are neighbours. Return
# the SWAP count and the extra CNOTs, three per SWAP.
# Expected output:
#   (3, 9)
#   (0, 0)
#   (4, 12)
# ======================================================================
print("--- Exercise 3 ---")
def swaps_on_line(cnots, n=5):
    where, swaps = {q: q for q in range(n)}, 0
    for a, b in cnots:
        while abs(where[a] - where[b]) > 1:
            step = 1 if where[b] > where[a] else -1
            other = next(q for q in where if where[q] == where[a] + step)
            where[a], where[other] = where[other], where[a]
            swaps += 1
    return swaps, 3 * swaps  # each SWAP costs 3 extra CNOTs

print(swaps_on_line([(0, 1), (0, 2), (0, 3), (0, 4)]))
print(swaps_on_line([(0, 1), (1, 2), (2, 3), (3, 4)]))
print(swaps_on_line([(0, 4), (4, 0), (1, 3)]))
