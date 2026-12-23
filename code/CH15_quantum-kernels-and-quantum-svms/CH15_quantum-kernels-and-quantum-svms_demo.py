"""Chapter 15 · Quantum Kernels and Quantum SVMs. Similarity from a circuit.
A 2-qubit ZZ-style feature map is simulated exactly in NumPy, its kernel
|<phi(x)|phi(y)>|^2 feeds a kernel classifier, and a classical RBF kernel is
the baseline. Data is SYNTHETIC. In practice: Qiskit Machine Learning's
FidelityQuantumKernel + QSVC, or PennyLane, with scikit-learn's SVC.
Run:  python ch15_quantum_kernels_and_quantum_svms_demo.py
"""
import numpy as np

rng = np.random.default_rng(seed=15)  # fixed seed: same output every run

# 1. Synthetic data: 2 features in [0, 2*pi), label = XOR of two halves
X = rng.uniform(0, 2 * np.pi, size=(160, 2))
y = np.where((X[:, 0] > np.pi) ^ (X[:, 1] > np.pi), 1, -1)
Xtr, ytr, Xte, yte = X[:100], y[:100], X[100:], y[100:]

# 2. Feature map: H on both qubits, Z phases, then an entangling ZZ phase
H2 = np.kron([[1, 1], [1, -1]], [[1, 1], [1, -1]]) / 2
Z0 = np.array([1, 1, -1, -1])  # Z on qubit 0, as the diagonal of a matrix
Z1 = np.array([1, -1, 1, -1])  # Z on qubit 1
ZZ = Z0 * Z1                   # the two-qubit ZZ term: where entanglement enters

def phi(x):  # returns the 4 amplitudes of the encoded state
    phase = x[0] * Z0 + x[1] * Z1 + (np.pi - x[0]) * (np.pi - x[1]) * ZZ
    return np.exp(-1j * phase) * (H2 @ np.array([1, 0, 0, 0]))

# 3. Kernels: quantum = squared overlap, classical = RBF baseline
def quantum_kernel(A, B, scale=1.0):  # scale = bandwidth, tune it like gamma
    SA = np.array([phi(scale * a) for a in A])
    SB = np.array([phi(scale * b) for b in B])
    return np.abs(SA.conj() @ SB.T) ** 2

def rbf_kernel(A, B, gamma=0.5):
    d2 = ((A[:, None, :] - B[None, :, :]) ** 2).sum(-1)
    return np.exp(-gamma * d2)

# 4. Kernel classifier (kernel ridge, a simple cousin of the SVM)
def kernel_accuracy(kernel, lam=0.1):
    alpha = np.linalg.solve(kernel(Xtr, Xtr) + lam * np.eye(len(Xtr)), ytr)
    pred = np.sign(kernel(Xte, Xtr) @ alpha)
    return round(float((pred == yte).mean()), 3)

if __name__ == "__main__":
    K = quantum_kernel(Xtr[:3], Xtr[:3], scale=0.3)
    print("quantum kernel, first 3 training points:")
    print(np.round(K, 3))
    exact = K[0, 1]
    est = rng.binomial(1000, exact) / 1000  # hardware estimates it from shots
    print(f"entry (0,1): exact {exact:.3f}, from 1000 shots {est:.3f}")
    print("test accuracy, quantum, scale 1.0:", kernel_accuracy(quantum_kernel))
    tuned = lambda A, B: quantum_kernel(A, B, scale=0.3)
    print("test accuracy, quantum, scale 0.3:", kernel_accuracy(tuned))
    print("test accuracy, classical RBF:     ", kernel_accuracy(rbf_kernel))
    pairs = len(Xtr) * (len(Xtr) - 1) // 2
    print(f"training kernel: {pairs} circuits x 1000 shots each")
