"""
Quantum Computing, QML & Quantum Finance
Chapter 15: Quantum Kernels and Quantum SVMs | Lab SOLUTION

Reference solutions. Try the starter file first!
Run:  python CH15_quantum-kernels-and-quantum-svms_lab_solution.py
Needs: Python 3.10+ and NumPy
"""
import numpy as np

def ry(theta):
    c, s = np.cos(theta / 2), np.sin(theta / 2)
    return np.array([[c, -s], [s, c]])

def phi(x):  # angle feature map: RY(x_i) on each qubit
    state = np.array([1.0])
    for xi in x:
        state = np.kron(state, ry(xi) @ np.array([1.0, 0.0]))
    return state

POINTS = np.array([[0.2, 0.4], [0.3, 0.5], [2.5, 2.8], [2.9, 2.6]])
TRAIN_A = np.array([[0.1, 0.3], [0.4, 0.2], [0.3, 0.6]])  # synthetic
TRAIN_B = np.array([[2.6, 2.9], [2.8, 2.4], [3.0, 2.7]])  # synthetic
TEST = np.array([[0.5, 0.5], [2.7, 2.5], [1.5, 1.6]])


# ======================================================================
# Exercise 1: One kernel entry
# Write kernel, the squared overlap of the two encoded states. Print it
# for a point with itself, for two opposite points, and for two nearby
# points.
# Expected output:
#   1.0
#   0.0
#   0.881
# ======================================================================
print("--- Exercise 1 ---")
def kernel(x, y):
    return float(abs(np.vdot(phi(x), phi(y))) ** 2)

print(round(kernel([0.5, 1.0], [0.5, 1.0]), 3))
print(round(kernel([0, 0], [np.pi, 0]), 3))
print(round(kernel([0.5, 1.0], [1.0, 0.5]), 3))


# ======================================================================
# Exercise 2: The kernel matrix
# Build the four by four kernel matrix for POINTS. Print it rounded to 3
# places, then check that it is symmetric and print its diagonal.
# Expected output:
#   [[1.0, 0.995, 0.022, 0.01], [0.995, 1.0, 0.034, 0.018], [0.022, 0.034, 1.0, 0.951], [0.01, 0.018, 0.951, 1.0]]
#   True [1.0, 1.0, 1.0, 1.0]
# ======================================================================
print("--- Exercise 2 ---")
K = np.array([[kernel(a, b) for b in POINTS] for a in POINTS])
print(np.round(K, 3).tolist())
print(bool(np.allclose(K, K.T)), np.round(np.diag(K), 3).tolist())


# ======================================================================
# Exercise 3: Classify by similarity
# Write predict: average the kernel between a test point and each
# class's training points, and pick the class with the higher average.
# Print the label and both averages for every test point.
# Expected output:
#   [0.5, 0.5] A 0.971 0.036
#   [2.7, 2.5] B 0.029 0.974
#   [1.5, 1.6] B 0.44 0.462
# ======================================================================
print("--- Exercise 3 ---")
def predict(x):
    sa = np.mean([kernel(x, a) for a in TRAIN_A])
    sb = np.mean([kernel(x, b) for b in TRAIN_B])
    return ('A' if sa > sb else 'B'), round(float(sa), 3), round(float(sb), 3)

for t in TEST:
    print(t.tolist(), *predict(t))
