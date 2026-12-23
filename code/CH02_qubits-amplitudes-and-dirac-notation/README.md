# Lab for Chapter 2: Qubits, Amplitudes and Dirac Notation

Quantum Computing, QML & Quantum Finance

Files: `CH02_qubits-amplitudes-and-dirac-notation_lab_starter.py` (fill in the TODOs) and `CH02_qubits-amplitudes-and-dirac-notation_lab_solution.py` (check your work). Chapter demo: `CH02_qubits-amplitudes-and-dirac-notation_demo.py`.

Run a file with `python <file>.py`, or open the chapter on the course site and use the Lab tab, which runs Python and NumPy in your browser. Needs: Python 3.10+ and NumPy.

Both files start with this shared setup:

```python
import numpy as np

ZERO = np.array([1, 0], dtype=complex)
ONE = np.array([0, 1], dtype=complex)
H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)

def probs(state):  # Born rule, rounded to 3 places
    return [round(float(abs(a) ** 2), 3) for a in state]
```

## Exercise 1: Magnitude squared

Write born, which returns the probability for one complex amplitude, rounded to 3 places. Print it for 0.6, for 0.8 times i, and for minus 0.8. Notice the phase does not change the probability.

**Starter code**

```python
def born(z):
    # TODO: return the size of z, squared, rounded to 3 places
    return 0.0

print(born(0.6), born(0.8j), born(-0.8))
```

**Expected output**

```text
0.36 0.64 0.64
```

## Exercise 2: Normalize complex amplitudes

The amplitudes 2 and 1 minus i are not a valid state. Write normalize, then print the original length, the new probabilities and their sum.

**Starter code**

```python
def normalize(v):
    v = np.array(v, dtype=complex)
    # TODO: divide v by np.linalg.norm(v)
    return v

raw = [2, 1 - 1j]
print(round(float(np.linalg.norm(raw)), 3))
state = normalize(raw)
print(probs(state), round(sum(probs(state)), 3))
```

**Expected output**

```text
2.449
[0.667, 0.333] 1.0
```

## Exercise 3: Global versus relative phase

Build a, which is 0.6 for zero and 0.8 for one, times a global phase of i. Build b with amplitudes 0.6 and minus 0.8. Print the probabilities of each before and after H.

**Starter code**

```python
a = np.array([0.6, 0.8], dtype=complex)  # TODO: multiply by 1j
b = np.array([0.6, 0.8], dtype=complex)  # TODO: make the 0.8 negative
print('a', probs(a), probs(H @ a))
print('b', probs(b), probs(H @ b))
```

**Expected output**

```text
a [0.36, 0.64] [0.98, 0.02]
b [0.36, 0.64] [0.02, 0.98]
```

---

## Solutions

### Exercise 1: Magnitude squared

```python
def born(z):
    return round(abs(z) ** 2, 3)

print(born(0.6), born(0.8j), born(-0.8))
```

### Exercise 2: Normalize complex amplitudes

```python
def normalize(v):
    v = np.array(v, dtype=complex)
    return v / np.linalg.norm(v)

raw = [2, 1 - 1j]
print(round(float(np.linalg.norm(raw)), 3))
state = normalize(raw)
print(probs(state), round(sum(probs(state)), 3))
```

### Exercise 3: Global versus relative phase

```python
a = 1j * np.array([0.6, 0.8], dtype=complex)
b = np.array([0.6, -0.8], dtype=complex)
print('a', probs(a), probs(H @ a))
print('b', probs(b), probs(H @ b))
```
