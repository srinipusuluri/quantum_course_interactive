"""Chapter 17 · VQE, QAOA and Hybrid Optimization. Two hybrid loops in NumPy.
QAOA (depth p=1) on a 4-node Max-Cut graph, tuned by a classical grid search
and checked against brute force; then a one-qubit VQE checked against exact
math. Exact state-vector simulation: a stand-in for Qiskit or PennyLane.
Run:  python ch17_vqe_qaoa_and_hybrid_optimization_demo.py
"""
import itertools
import numpy as np

rng = np.random.default_rng(seed=17)  # fixed seed: same output every run
X = np.array([[0, 1], [1, 0]])

# 1. The problem: split 4 nodes in two groups, cutting as many edges as possible
EDGES = [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]
ANSWERS = list(itertools.product([0, 1], repeat=4))           # all 16 answers
CUT = np.array([sum(a[i] != a[j] for i, j in EDGES) for a in ANSWERS], float)
best = CUT.max()                    # classical baseline: brute force, exact
optimal = ["".join(map(str, a)) for a, c in zip(ANSWERS, CUT) if c == best]

# 2. QAOA circuit: H on every qubit, a cost layer, then a mixer layer
def qaoa_state(gamma, beta):
    state = np.ones(16, dtype=complex) / 4          # H on all 4 qubits
    state = np.exp(-1j * gamma * CUT) * state       # phase = cut size
    rx = np.cos(beta) * np.eye(2) - 1j * np.sin(beta) * X   # RX(2 beta) mixer
    return np.kron(np.kron(rx, rx), np.kron(rx, rx)) @ state

def expected_cut(gamma, beta):             # what the quantum side reports
    return float(np.abs(qaoa_state(gamma, beta)) ** 2 @ CUT)

# 3. The classical side of the loop: try angles, keep the best
grid = [(g, b) for g in np.linspace(0, np.pi, 41)
        for b in np.linspace(0, np.pi / 2, 21)]
g, b = max(grid, key=lambda gb: expected_cut(*gb))
p = np.abs(qaoa_state(g, b)) ** 2
shots = CUT[rng.choice(16, size=1000, p=p / p.sum())]   # 1000 measured answers

# 4. VQE: lowest energy of H = Z + 0.5 X with a one-angle RY ansatz
HAM = np.diag([1.0, -1.0]) + 0.5 * X
def energy(t):                                      # expectation value of HAM
    s = np.array([np.cos(t / 2), np.sin(t / 2)])
    return float(s @ HAM @ s)

theta, history = 0.3, []
for step in range(40):  # gradient descent; parameter shift gives the gradient
    grad = (energy(theta + np.pi / 2) - energy(theta - np.pi / 2)) / 2
    theta -= 0.4 * grad
    history.append(energy(theta))

if __name__ == "__main__":
    print(f"Max-Cut: 4 nodes, {len(EDGES)} edges, {len(ANSWERS)} answers")
    print(f"Brute force    best cut {best:.0f}, optimal answers {optimal}")
    print(f"Random guess   expected cut {CUT.mean():.2f}, "
          f"hits best {np.mean(CUT == best):.1%}")
    print(f"QAOA p=1       gamma {g:.3f}, beta {b:.3f} ({len(grid)} tries)")
    print(f"QAOA p=1       expected cut {expected_cut(g, b):.3f}, "
          f"ratio {expected_cut(g, b) / best:.3f}")
    print(f"QAOA 1000 shots best cut {shots.max():.0f}, "
          f"hits best {np.mean(shots == best):.1%}")
    for step in (0, 4, 9, 39):
        print(f"VQE step {step + 1:2d}    energy {history[step]:.4f}")
    exact = np.linalg.eigvalsh(HAM)[0]  # classical baseline: exact math
    print(f"Exact answer   energy {exact:.4f}")
