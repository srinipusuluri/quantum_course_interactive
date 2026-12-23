# Lab for Chapter 9: QFT, Phase Estimation and Shor's Algorithm

Quantum Computing, QML & Quantum Finance

Files: `CH09_qft-phase-estimation-and-shors-algorithm_lab_starter.py` (fill in the TODOs) and `CH09_qft-phase-estimation-and-shors-algorithm_lab_solution.py` (check your work). Chapter demo: `CH09_qft-phase-estimation-and-shors-algorithm_demo.py`.

Run a file with `python <file>.py`, or open the chapter on the course site and use the Lab tab, which runs Python and NumPy in your browser. Needs: Python 3.10+ and NumPy.

Both files start with this shared setup:

```python
from math import gcd
import numpy as np
```

## Exercise 1: Build and check the QFT

Write qft, which returns the QFT matrix for n qubits: entry j, k is e to the 2 pi i j k over N, divided by root N. Check that the 2-qubit QFT is unitary and apply it to the zero state.

**Starter code**

```python
def qft(n):
    N = 2 ** n
    # TODO: j, k = np.meshgrid(np.arange(N), np.arange(N))
    # and return np.exp(2j * np.pi * j * k / N) / np.sqrt(N)
    return np.eye(N, dtype=complex)

F = qft(2)
print(np.allclose(F.conj().T @ F, np.eye(4)))
print(np.round(np.abs(F @ np.array([1, 0, 0, 0])) ** 2, 3))
```

**Expected output**

```text
True
[0.25 0.25 0.25 0.25]
```

## Exercise 2: Estimate a phase

Write estimate phase, which builds the counting register for a phase phi on n qubits, applies the inverse QFT and returns the most likely reading divided by N. Try 0.25 with 3 qubits, then 0.7 with 4 and 8 qubits.

**Starter code**

```python
def estimate_phase(phi, n):
    N = 2 ** n
    register = np.exp(2j * np.pi * phi * np.arange(N)) / np.sqrt(N)
    # TODO: p = probabilities after the inverse QFT, qft(n).conj().T
    # then return the index of the largest p, divided by N
    return 0.0

print(estimate_phase(0.25, 3), estimate_phase(0.7, 4), estimate_phase(0.7, 8))
```

**Expected output**

```text
0.25 0.6875 0.69921875
```

## Exercise 3: Factor 21

Write shor classical, which finds the period r of a to the x mod N, returns None for the factors if r is odd or a to the r over 2 is minus one mod N, and otherwise the two gcds. Try a equal to 2, 4 and 5 for N equal to 21.

**Starter code**

```python
def shor_classical(a, N):
    r, value = 1, a % N
    while value != 1:
        r, value = r + 1, (value * a) % N
    # TODO: if r is odd or pow(a, r // 2, N) == N - 1: return r, None
    # else half = pow(a, r // 2, N) and return r and the two gcds
    return r, None

for a in [2, 4, 5]:
    print(a, shor_classical(a, 21))
```

**Expected output**

```text
2 (6, (7, 3))
4 (3, None)
5 (6, None)
```

---

## Solutions

### Exercise 1: Build and check the QFT

```python
def qft(n):
    N = 2 ** n
    j, k = np.meshgrid(np.arange(N), np.arange(N))
    return np.exp(2j * np.pi * j * k / N) / np.sqrt(N)

F = qft(2)
print(np.allclose(F.conj().T @ F, np.eye(4)))
print(np.round(np.abs(F @ np.array([1, 0, 0, 0])) ** 2, 3))
```

### Exercise 2: Estimate a phase

```python
def estimate_phase(phi, n):
    N = 2 ** n
    register = np.exp(2j * np.pi * phi * np.arange(N)) / np.sqrt(N)
    p = np.abs(qft(n).conj().T @ register) ** 2
    return int(np.argmax(p)) / N

print(estimate_phase(0.25, 3), estimate_phase(0.7, 4), estimate_phase(0.7, 8))
```

### Exercise 3: Factor 21

```python
def shor_classical(a, N):
    r, value = 1, a % N
    while value != 1:
        r, value = r + 1, (value * a) % N
    if r % 2 == 1 or pow(a, r // 2, N) == N - 1:
        return r, None  # unlucky choice of a: try another
    half = pow(a, r // 2, N)
    return r, (gcd(half - 1, N), gcd(half + 1, N))

for a in [2, 4, 5]:
    print(a, shor_classical(a, 21))
```
