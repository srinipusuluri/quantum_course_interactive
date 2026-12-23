"""Chapter 6 · Entanglement, CNOT and Bell States. Multi-qubit NumPy demo.
Joint states are tensor (Kronecker) products; CNOT creates entanglement.
Qiskit: qc.h(0); qc.cx(0, 1). Note: Qiskit prints bitstrings with qubit 0 on
the RIGHT; here we write qubit 0 on the LEFT, like a textbook.
Run:  python ch06_entanglement_cnot_and_bell_states_demo.py
"""
from functools import reduce
import numpy as np

rng = np.random.default_rng(seed=6)  # fixed seed: same output every run
ket0, ket1 = np.array([1.0, 0.0]), np.array([0.0, 1.0])
I = np.eye(2)
H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)

# 1. Joint states: the tensor product glues qubits together (q0 on the left)
def kron(*parts):
    return reduce(np.kron, parts)

# 2. CNOT: if the control (q0) is 1, flip the target (q1)
CNOT = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]])

def counts(state, shots=1000):  # sample bitstrings with the Born rule
    n = int(np.log2(len(state)))
    p = np.abs(state) ** 2
    picks = rng.choice(len(state), size=shots, p=p / p.sum())
    labels = [format(i, f"0{n}b") for i in range(len(state))]
    return {labels[i]: int((picks == i).sum()) for i in range(len(state))}

def entangled(state):  # product states have exactly one nonzero singular value
    s = np.linalg.svd(state.reshape(2, -1), compute_uv=False)
    return bool((s > 1e-9).sum() > 1)

# 3. The circuits: product, Bell pair, and a 3-qubit GHZ state
product = kron(H, H) @ kron(ket0, ket0)            # H on both: no CNOT
bell = CNOT @ kron(H, I) @ kron(ket0, ket0)        # H on q0, then CNOT
ghz = kron(I, CNOT) @ kron(CNOT, I) @ kron(H, I, I) @ kron(ket0, ket0, ket0)
bell_10 = CNOT @ kron(H, I) @ kron(ket1, ket0)     # start from |10>

def amps(v):  # rounded amplitudes as a plain list
    return [round(float(a), 3) + 0.0 for a in v]

if __name__ == "__main__":
    print("product amps ", amps(product), "entangled", entangled(product))
    print("product shots", counts(product))
    print("Bell amps    ", amps(bell), "entangled", entangled(bell))
    b = counts(bell)
    print("Bell shots   ", b)
    print("q0 == q1 in", b["00"] + b["11"], "of 1000 shots")
    print("GHZ shots    ", {k: v for k, v in counts(ghz).items() if v})
    print("Bell from |10>", amps(bell_10))
