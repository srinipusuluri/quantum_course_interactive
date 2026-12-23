# Lab for Chapter 1: Quantum Computing: The Big Idea

Quantum Computing, QML & Quantum Finance

Files: `CH01_quantum-computing-the-big-idea_lab_starter.py` (fill in the TODOs) and `CH01_quantum-computing-the-big-idea_lab_solution.py` (check your work). Chapter demo: `CH01_quantum-computing-the-big-idea_demo.py`.

Run a file with `python <file>.py`, or open the chapter on the course site and use the Lab tab, which runs Python and NumPy in your browser. Needs: Python 3.10+ and NumPy.

Both files start with this shared setup:

```python
import numpy as np

rng = np.random.default_rng(seed=1)  # fixed seed: same output every run
ZERO = np.array([1, 0], dtype=complex)
ONE = np.array([0, 1], dtype=complex)
H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
X = np.array([[0, 1], [1, 0]])  # the NOT gate: swaps the two amplitudes
```

## Exercise 1: Amplitudes to probabilities

Write probabilities, which returns the probability of 0 and of 1 for a state, rounded to 3 places. Print it for the one state, and for X applied to the zero state.

**Starter code**

```python
def probabilities(state):
    # TODO: square the size of each amplitude, round to 3 places
    return [0.0, 0.0]

print(probabilities(ONE))
print(probabilities(X @ ZERO))
```

**Expected output**

```text
[0.0, 1.0]
[0.0, 1.0]
```

## Exercise 2: Normalize a state

A valid state's probabilities add up to 1. Write normalize, which divides a vector by its length. Normalize amplitudes 3 and 4, then print the new probabilities.

**Starter code**

```python
def normalize(v):
    v = np.array(v, dtype=complex)
    # TODO: divide v by its length (np.linalg.norm)
    return v

state = normalize([3, 4])
print(probabilities(state))
print(round(sum(probabilities(state)), 3))
```

**Expected output**

```text
[0.36, 0.64]
1.0
```

## Exercise 3: Interference with shots

Write shots, which measures a state 500 times and returns how many zeros and ones came out. Compare H on the one state, then H applied twice to the one state.

**Starter code**

```python
def shots(state, n=500):
    p = np.abs(state) ** 2
    # TODO: sample n outcomes with rng.choice([0, 1], size=n, p=p)
    # and return [number of zeros, number of ones]
    return [0, 0]

print(shots(H @ ONE))
print(shots(H @ (H @ ONE)))
```

**Expected output**

```text
[259, 241]
[0, 500]
```

---

## Solutions

### Exercise 1: Amplitudes to probabilities

```python
def probabilities(state):
    return [round(float(abs(a) ** 2), 3) for a in state]

print(probabilities(ONE))
print(probabilities(X @ ZERO))
```

### Exercise 2: Normalize a state

```python
def normalize(v):
    v = np.array(v, dtype=complex)
    return v / np.linalg.norm(v)

state = normalize([3, 4])
print(probabilities(state))
print(round(sum(probabilities(state)), 3))
```

### Exercise 3: Interference with shots

```python
def shots(state, n=500):
    p = np.abs(state) ** 2
    bits = rng.choice([0, 1], size=n, p=p / p.sum())
    return [int((bits == 0).sum()), int((bits == 1).sum())]

print(shots(H @ ONE))
print(shots(H @ (H @ ONE)))
```
