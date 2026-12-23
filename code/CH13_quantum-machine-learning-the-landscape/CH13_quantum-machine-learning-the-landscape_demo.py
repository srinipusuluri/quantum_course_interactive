"""Chapter 13 · Quantum Machine Learning: The Landscape. A fair QML comparison.
SYNTHETIC data, one model, three feature sets: raw inputs (weak baseline),
quantum features from a simulated 2-qubit circuit with shot noise, and a
strong classical baseline. In a real project the circuit would run in Qiskit
or PennyLane and the baselines in scikit-learn.
Run:  python ch13_quantum_machine_learning_the_landscape_demo.py
"""
import numpy as np

rng = np.random.default_rng(seed=13)  # fixed seed: same output every run

# 1. Synthetic data: class 1 sits inside a circle, so a straight line fails
X = rng.uniform(-2.5, 2.5, size=(240, 2))
y = (X[:, 0] ** 2 + X[:, 1] ** 2 < 3.0).astype(int)
train, test = slice(0, 160), slice(160, 240)

# 2. One simple model for everything: least-squares linear classifier
def accuracy(F):
    A = np.c_[F, np.ones(len(F))]  # add a bias column
    w = np.linalg.lstsq(A[train], 2 * y[train] - 1, rcond=None)[0]
    return round(float(((A[test] @ w > 0) == y[test]).mean()), 3)

# 3. Quantum features: RY(x) on each qubit, then estimate <Z> from shots
def quantum_features(X, shots=1000):
    p1 = np.sin(X / 2) ** 2            # Born rule: P(1) after RY(x) on |0>
    ones = rng.binomial(shots, p1)     # each estimate costs `shots` runs
    return 1 - 2 * ones / shots        # <Z> estimate, close to cos(x)

# 4. The critical evaluation checklist from the course sites
CHECKLIST = ["data encoding cost", "circuit depth", "number of shots",
             "noise model", "trainability", "dataset size",
             "classical baseline quality", "total runtime", "reproducibility"]
claim = {"circuit depth", "number of shots", "dataset size"}  # what a demo reported

if __name__ == "__main__":
    print("data:", len(X), "points,", int(y.sum()), "in class 1 (synthetic)")
    print("weak baseline, raw x:       ", accuracy(X))
    print("quantum features <Z>:       ", accuracy(quantum_features(X)))
    print("strong baseline, x squared: ", accuracy(X ** 2))
    print("classical cos(x), no qubits:", accuracy(np.cos(X)))
    print("circuit: 2 qubits, depth 1, 1000 shots x", len(X), "points")
    missing = [c for c in CHECKLIST if c not in claim]
    print(f"claim checklist: {len(claim)}/{len(CHECKLIST)} reported")
    print("missing:", ", ".join(missing[:3]), "...")
