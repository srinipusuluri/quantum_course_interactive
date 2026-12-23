# Lab for Chapter 15: Quantum Kernels and Quantum SVMs

Quantum Computing, QML & Quantum Finance

Files: `CH15_quantum-kernels-and-quantum-svms_lab_starter.py` (fill in the TODOs) and `CH15_quantum-kernels-and-quantum-svms_lab_solution.py` (check your work). Chapter demo: `CH15_quantum-kernels-and-quantum-svms_demo.py`.

Run a file with `python <file>.py`, or open the chapter on the course site and use the Lab tab, which runs Python and NumPy in your browser. Needs: Python 3.10+ and NumPy.

Both files start with this shared setup:

```python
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
```

## Exercise 1: One kernel entry

Write kernel, the squared overlap of the two encoded states. Print it for a point with itself, for two opposite points, and for two nearby points.

**Starter code**

```python
def kernel(x, y):
    # TODO: abs(np.vdot(phi(x), phi(y))) squared, as a float
    return 0.0

print(round(kernel([0.5, 1.0], [0.5, 1.0]), 3))
print(round(kernel([0, 0], [np.pi, 0]), 3))
print(round(kernel([0.5, 1.0], [1.0, 0.5]), 3))
```

**Expected output**

```text
1.0
0.0
0.881
```

## Exercise 2: The kernel matrix

Build the four by four kernel matrix for POINTS. Print it rounded to 3 places, then check that it is symmetric and print its diagonal.

**Starter code**

```python
# TODO: K[i][j] = kernel(POINTS[i], POINTS[j]) for every pair
K = np.eye(len(POINTS))
print(np.round(K, 3).tolist())
print(bool(np.allclose(K, K.T)), np.round(np.diag(K), 3).tolist())
```

**Expected output**

```text
[[1.0, 0.995, 0.022, 0.01], [0.995, 1.0, 0.034, 0.018], [0.022, 0.034, 1.0, 0.951], [0.01, 0.018, 0.951, 1.0]]
True [1.0, 1.0, 1.0, 1.0]
```

## Exercise 3: Classify by similarity

Write predict: average the kernel between a test point and each class's training points, and pick the class with the higher average. Print the label and both averages for every test point.

**Starter code**

```python
def predict(x):
    # TODO: mean kernel to TRAIN_A and to TRAIN_B, pick the larger
    return 'A', 0.0, 0.0

for t in TEST:
    print(t.tolist(), *predict(t))
```

**Expected output**

```text
[0.5, 0.5] A 0.971 0.036
[2.7, 2.5] B 0.029 0.974
[1.5, 1.6] B 0.44 0.462
```

---

## Solutions

### Exercise 1: One kernel entry

```python
def kernel(x, y):
    return float(abs(np.vdot(phi(x), phi(y))) ** 2)

print(round(kernel([0.5, 1.0], [0.5, 1.0]), 3))
print(round(kernel([0, 0], [np.pi, 0]), 3))
print(round(kernel([0.5, 1.0], [1.0, 0.5]), 3))
```

### Exercise 2: The kernel matrix

```python
K = np.array([[kernel(a, b) for b in POINTS] for a in POINTS])
print(np.round(K, 3).tolist())
print(bool(np.allclose(K, K.T)), np.round(np.diag(K), 3).tolist())
```

### Exercise 3: Classify by similarity

```python
def predict(x):
    sa = np.mean([kernel(x, a) for a in TRAIN_A])
    sb = np.mean([kernel(x, b) for b in TRAIN_B])
    return ('A' if sa > sb else 'B'), round(float(sa), 3), round(float(sb), 3)

for t in TEST:
    print(t.tolist(), *predict(t))
```
