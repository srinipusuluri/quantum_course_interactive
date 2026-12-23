# Lab for Chapter 6: Entanglement, CNOT and Bell States

Quantum Computing, QML & Quantum Finance

Files: `CH06_entanglement-cnot-and-bell-states_lab_starter.py` (fill in the TODOs) and `CH06_entanglement-cnot-and-bell-states_lab_solution.py` (check your work). Chapter demo: `CH06_entanglement-cnot-and-bell-states_demo.py`.

Run a file with `python <file>.py`, or open the chapter on the course site and use the Lab tab, which runs Python and NumPy in your browser. Needs: Python 3.10+ and NumPy.

Both files start with this shared setup:

```python
import numpy as np

ZERO, ONE = np.array([1.0, 0.0]), np.array([0.0, 1.0])
I = np.eye(2)
H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
CNOT = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]])
PLUS, MINUS = H @ ZERO, H @ ONE

def amps(v):  # rounded amplitudes as a plain list
    return [round(float(a), 3) + 0.0 for a in v]
```

## Exercise 1: Tensor products

Use the kron function to build the two-qubit state one, plus, then plus, minus. Print their amplitudes in the order 00, 01, 10, 11.

**Starter code**

```python
# TODO: replace each ZERO-based state with the right np.kron(...)
one_plus = np.kron(ZERO, ZERO)
plus_minus = np.kron(ZERO, ZERO)
print(amps(one_plus))
print(amps(plus_minus))
```

**Expected output**

```text
[0.0, 0.0, 0.707, 0.707]
[0.5, -0.5, 0.5, -0.5]
```

## Exercise 2: All four Bell states

Write bell, which applies H to qubit 0 and then CNOT to a two-qubit start state. Print the result for starts 00, 01, 10 and 11.

**Starter code**

```python
def bell(a, b):
    start = np.kron(a, b)
    # TODO: apply np.kron(H, I), then CNOT
    return start

for name, a, b in [('00', ZERO, ZERO), ('01', ZERO, ONE),
                   ('10', ONE, ZERO), ('11', ONE, ONE)]:
    print(name, amps(bell(a, b)))
```

**Expected output**

```text
00 [0.707, 0.0, 0.0, 0.707]
01 [0.0, 0.707, 0.707, 0.0]
10 [0.707, 0.0, 0.0, -0.707]
11 [0.0, 0.707, -0.707, 0.0]
```

## Exercise 3: Entangled or not?

Write entangled, using the singular value trick from the demo. Test the Bell state from 01, the product plus, minus, and a controlled Z gate applied to plus, plus.

**Starter code**

```python
def entangled(state):
    # TODO: singular values of state.reshape(2, 2) with np.linalg.svd;
    # entangled if more than one is above 1e-9
    return False

CZ = np.diag([1, 1, 1, -1])
print(entangled(bell(ZERO, ONE)), entangled(np.kron(PLUS, MINUS)),
      entangled(CZ @ np.kron(PLUS, PLUS)))
```

**Expected output**

```text
True False True
```

---

## Solutions

### Exercise 1: Tensor products

```python
one_plus = np.kron(ONE, PLUS)
plus_minus = np.kron(PLUS, MINUS)
print(amps(one_plus))
print(amps(plus_minus))
```

### Exercise 2: All four Bell states

```python
def bell(a, b):
    start = np.kron(a, b)
    return CNOT @ np.kron(H, I) @ start

for name, a, b in [('00', ZERO, ZERO), ('01', ZERO, ONE),
                   ('10', ONE, ZERO), ('11', ONE, ONE)]:
    print(name, amps(bell(a, b)))
```

### Exercise 3: Entangled or not?

```python
def entangled(state):
    s = np.linalg.svd(state.reshape(2, 2), compute_uv=False)
    return bool((s > 1e-9).sum() > 1)

CZ = np.diag([1, 1, 1, -1])
print(entangled(bell(ZERO, ONE)), entangled(np.kron(PLUS, MINUS)),
      entangled(CZ @ np.kron(PLUS, PLUS)))
```
