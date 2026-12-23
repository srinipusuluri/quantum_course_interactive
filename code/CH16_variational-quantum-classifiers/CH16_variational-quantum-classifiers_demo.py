"""Chapter 16 · Variational Quantum Classifiers. Train a circuit like a model.
A 2-qubit circuit with 3 trainable angles is simulated exactly in NumPy and
trained with parameter-shift gradients on SYNTHETIC data. On hardware each
number would come from shots; PennyLane and Qiskit Machine Learning (VQC)
compute these gradients for you.
Run:  python ch16_variational_quantum_classifiers_demo.py
"""
import numpy as np

rng = np.random.default_rng(seed=16)  # fixed seed: same output every run

# 1. Synthetic data: 2 features in [0, pi], class +1 when x0 > x1
X = rng.uniform(0, np.pi, size=(120, 2))
y = np.where(X[:, 0] > X[:, 1], 1, -1)
Xtr, ytr, Xte, yte = X[:80], y[:80], X[80:], y[80:]

def ry(t):  # Y rotation: real amplitudes, so probabilities = amplitude**2
    c, s = np.cos(t / 2), np.sin(t / 2)
    return np.array([[c, -s], [s, c]])

CNOT = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]])
Z1 = np.array([1, -1, 1, -1])  # measure Z on qubit 1: the model's output

# 2. The circuit, run for every row of X: encode, train, entangle, train
def model(X, th):
    q0 = np.c_[np.cos(X[:, 0] / 2), np.sin(X[:, 0] / 2)]  # RY(x0)|0>
    q1 = np.c_[np.cos(X[:, 1] / 2), np.sin(X[:, 1] / 2)]  # RY(x1)|0>
    s = (q0[:, :, None] * q1[:, None, :]).reshape(-1, 4)   # angle encoding
    U = np.kron(np.eye(2), ry(th[2])) @ CNOT @ np.kron(ry(th[0]), ry(th[1]))
    return (s @ U.T) ** 2 @ Z1                             # <Z>, -1 to 1

# 3. Parameter-shift gradient: two shifted runs per angle, exact for RY
def grad(th, X, y):
    f, g = model(X, th), np.zeros(len(th))
    for k in range(len(th)):
        e = np.eye(len(th))[k] * np.pi / 2
        df = (model(X, th + e) - model(X, th - e)) / 2
        g[k] = np.mean(2 * (f - y) * df)  # chain rule on the squared loss
    return g

# 4. Loss (mean squared error) and test accuracy, then train
def loss(th, X, y):
    return float(np.mean((model(X, th) - y) ** 2))

def accuracy(th):
    return float(np.mean(np.sign(model(Xte, th)) == yte))

if __name__ == "__main__":
    th = rng.uniform(-0.1, 0.1, size=3)  # small random start
    p1 = (1 - model(Xtr[:1], th)[0]) / 2  # P(1) on qubit 1 for one point
    print(f"one output: exact {1 - 2 * p1:.3f},",
          f"from 100 shots {1 - 2 * rng.binomial(100, p1) / 100:.3f}")
    for step in range(41):
        if step % 10 == 0:
            print(f"step {step:2}  loss {loss(th, Xtr, ytr):.3f}",
                  f" test accuracy {accuracy(th):.3f}")
        if step < 40:  # 40 steps of plain gradient descent
            th = th - 0.5 * grad(th, Xtr, ytr)
    w = np.linalg.lstsq(np.c_[Xtr, np.ones(80)], ytr, rcond=None)[0]
    base = np.mean(np.sign(np.c_[Xte, np.ones(40)] @ w) == yte)
    print(f"classical linear baseline, test accuracy {base:.3f}")
    print("circuit runs for training:", 40 * 80 * (1 + 2 * 3), "x shots")
