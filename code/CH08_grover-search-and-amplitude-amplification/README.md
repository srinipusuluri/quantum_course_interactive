# Lab for Chapter 8: Grover Search and Amplitude Amplification

Quantum Computing, QML & Quantum Finance

Files: `CH08_grover-search-and-amplitude-amplification_lab_starter.py` (fill in the TODOs) and `CH08_grover-search-and-amplitude-amplification_lab_solution.py` (check your work). Chapter demo: `CH08_grover-search-and-amplitude-amplification_demo.py`.

Run a file with `python <file>.py`, or open the chapter on the course site and use the Lab tab, which runs Python and NumPy in your browser. Needs: Python 3.10+ and NumPy.

Both files start with this shared setup:

```python
import numpy as np

def uniform(n_qubits):  # equal amplitude on every basis state
    N = 2 ** n_qubits
    return np.ones(N) / np.sqrt(N)
```

## Exercise 1: Build the oracle

Write oracle, which returns an N by N identity matrix with minus one at the marked position. Apply it to the uniform two-qubit state with item 2 marked and print the amplitudes.

**Starter code**

```python
def oracle(N, marked):
    # TODO: start from np.eye(N) and flip the sign at [marked, marked]
    return np.eye(N)

print(np.round(oracle(4, 2) @ uniform(2), 3))
```

**Expected output**

```text
[ 0.5  0.5 -0.5  0.5]
```

## Exercise 2: One Grover step

Write diffusion, which returns two times the outer product of the uniform state with itself, minus the identity. Do one Grover step on two qubits with item 2 marked and print the probabilities.

**Starter code**

```python
def diffusion(N):
    s = np.ones(N) / np.sqrt(N)
    # TODO: return 2 * np.outer(s, s) - np.eye(N)
    return np.eye(N)

state = diffusion(4) @ oracle(4, 2) @ uniform(2)
print(np.round(state ** 2, 3))
```

**Expected output**

```text
[0. 0. 1. 0.]
```

## Exercise 3: Find the best count

Write first peak, which keeps applying Grover steps while the marked probability still rises, and returns the step count and that probability. Compare it with the pi over four root N rule for 4, 5 and 6 qubits.

**Starter code**

```python
def first_peak(n_qubits, marked=0):
    N = 2 ** n_qubits
    step = diffusion(N) @ oracle(N, marked)
    state, k = uniform(n_qubits), 0
    # TODO: while one more step raises state[marked] ** 2,
    # apply step and add 1 to k
    return k, round(float(state[marked] ** 2), 3)

for n_qubits in [4, 5, 6]:
    rule = int(np.floor(np.pi / 4 * np.sqrt(2 ** n_qubits)))
    print(n_qubits, first_peak(n_qubits), rule)
```

**Expected output**

```text
4 (3, 0.961) 3
5 (4, 0.999) 4
6 (6, 0.997) 6
```

---

## Solutions

### Exercise 1: Build the oracle

```python
def oracle(N, marked):
    o = np.eye(N)
    o[marked, marked] = -1
    return o

print(np.round(oracle(4, 2) @ uniform(2), 3))
```

### Exercise 2: One Grover step

```python
def diffusion(N):
    s = np.ones(N) / np.sqrt(N)
    return 2 * np.outer(s, s) - np.eye(N)

state = diffusion(4) @ oracle(4, 2) @ uniform(2)
print(np.round(state ** 2, 3))
```

### Exercise 3: Find the best count

```python
def first_peak(n_qubits, marked=0):
    N = 2 ** n_qubits
    step = diffusion(N) @ oracle(N, marked)
    state, k = uniform(n_qubits), 0
    while (step @ state)[marked] ** 2 > state[marked] ** 2:
        state, k = step @ state, k + 1   # keep going while p still rises
    return k, round(float(state[marked] ** 2), 3)

for n_qubits in [4, 5, 6]:
    rule = int(np.floor(np.pi / 4 * np.sqrt(2 ** n_qubits)))
    print(n_qubits, first_peak(n_qubits), rule)
```
