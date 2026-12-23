"""Chapter 20 · QML for Fraud, Credit Risk and Your Roadmap. A fair benchmark.
SYNTHETIC card transactions (6% fraud). A quantum-kernel classifier, simulated
exactly in NumPy (a stand-in for Qiskit's ZZFeatureMap and a quantum kernel),
against classical baselines on the same split, features and settings.
Run:  python ch20_qml_for_fraud_credit_risk_and_your_roadmap_demo.py
"""
import numpy as np

rng = np.random.default_rng(seed=20)  # fixed seed: same output every run

# 1. Synthetic data: 2 features (amount, distance from home), rare fraud
def make(n, fraud_rate=0.06):
    y = (rng.random(n) < fraud_rate).astype(int)
    x = rng.normal(0, 1, size=(n, 2))
    x[y == 1] = rng.normal([1.6, 1.4], [1.0, 1.2], size=(y.sum(), 2))
    return x, y
x_tr, y_tr = make(600)
x_te, y_te = make(400)
lo, hi = x_tr.min(0), x_tr.max(0)    # scale with TRAIN stats only: no leakage
def scale(x):
    return np.clip((x - lo) / (hi - lo), 0, 1) * np.pi
x_tr, x_te = scale(x_tr), scale(x_te)
WEIGHT = np.where(y_tr == 1, 0.5 / y_tr.mean(), 0.5 / (1 - y_tr.mean()))

# 2. Quantum kernel: ZZ-style feature map on 2 qubits, 2 repetitions
H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
HH = np.kron(H, H)
Z0, Z1 = np.array([1, 1, -1, -1]), np.array([1, -1, 1, -1])   # Z on each qubit
def feature_state(x1, x2):
    s = np.array([1, 0, 0, 0], dtype=complex)
    for _ in range(2):
        s = HH @ s
        s = np.exp(-1j * (x1 * Z0 + x2 * Z1) / 2) * s        # one per qubit
        s = np.exp(-1j * (np.pi - x1) * (np.pi - x2) * Z0 * Z1 / 2) * s  # ZZ
    return s
def quantum_kernel(a, b):  # similarity = overlap of the two states, squared
    sa = np.array([feature_state(*x) for x in a])
    sb = np.array([feature_state(*x) for x in b])
    return np.abs(sa.conj() @ sb.T) ** 2

# 3. Classical baselines: an RBF kernel and weighted logistic regression
def rbf_kernel(a, b, gamma=1.0):
    return np.exp(-gamma * ((a[:, None, :] - b[None, :, :]) ** 2).sum(-1))
def kernel_model(kernel, lam=0.1):  # kernel ridge, fraud weighted up
    target = np.where(y_tr == 1, 1.0, -1.0) * WEIGHT
    alpha = np.linalg.solve(kernel(x_tr, x_tr) + lam * np.eye(600), target)
    return (kernel(x_te, x_tr) @ alpha > 0).astype(int)
def logistic_model(steps=2000, lr=0.1):
    a_tr, a_te = np.c_[x_tr, np.ones(600)], np.c_[x_te, np.ones(400)]
    w = np.zeros(3)
    for _ in range(steps):
        p = 1 / (1 + np.exp(-a_tr @ w))
        w -= lr * a_tr.T @ (WEIGHT * (p - y_tr)) / 600
    return (a_te @ w > 0).astype(int)

def report(name, pred):  # accuracy hides rare fraud; use precision and recall
    tp = int(np.sum((pred == 1) & (y_te == 1)))
    prec = tp / max(pred.sum(), 1)
    rec = tp / y_te.sum()
    f1 = 2 * prec * rec / max(prec + rec, 1e-12)
    print(f"{name:26s}{np.mean(pred == y_te):6.3f}{prec:7.3f}{rec:7.3f}"
          f"{f1:7.3f}")

if __name__ == "__main__":
    print(f"Synthetic: 600 train, 400 test, {y_te.sum()} frauds in test")
    print(f"{'Model':26s}{'acc':>6s}{'prec':>7s}{'recall':>7s}{'F1':>7s}")
    report("Always say legit", np.zeros(400, int))
    report("Logistic regression", logistic_model())
    report("RBF kernel (classical)", kernel_model(rbf_kernel))
    report("Quantum kernel (2 qubits)", kernel_model(quantum_kernel))
    print("Quantum kernel cost: 600 x 600 train entries, each needing")
    print("many shots on hardware; here it is exact and noise-free")
