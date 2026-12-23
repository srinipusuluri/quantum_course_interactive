# Lab for Chapter 14: Encoding Data into Qubits

Quantum Computing, QML & Quantum Finance

Files: `CH14_encoding-data-into-qubits_lab_starter.py` (fill in the TODOs) and `CH14_encoding-data-into-qubits_lab_solution.py` (check your work). Chapter demo: `CH14_encoding-data-into-qubits_demo.py`.

Run a file with `python <file>.py`, or open the chapter on the course site and use the Lab tab, which runs Python and NumPy in your browser. Needs: Python 3.10+ and NumPy.

Both files start with this shared setup:

```python
import numpy as np

ZERO = np.array([1.0, 0.0])

def ry(theta):  # rotation about the Y axis
    c, s = np.cos(theta / 2), np.sin(theta / 2)
    return np.array([[c, -s], [s, c]])

FEATURES = np.array([3, 1, 0, 2, 4, 1], dtype=float)  # synthetic row
DEVICE_QUBITS = 12
```

## Exercise 1: Angle-encode one value

Write angle state, which rotates the zero state by pi times a value between 0 and 1. Print the rounded amplitudes for 0.25 and for 1.0.

**Starter code**

```python
def angle_state(v):
    # TODO: apply ry(np.pi * v) to ZERO
    return ZERO

print(np.round(angle_state(0.25), 3).tolist())
print(np.round(angle_state(1.0), 3).tolist())
```

**Expected output**

```text
[0.924, 0.383]
[0.0, 1.0]
```

## Exercise 2: Amplitude-encode six values

Six values need a power of two. Write amp encode: work out the qubits, pad with zeros, then normalize. Print the qubit count and the rounded probabilities.

**Starter code**

```python
def amp_encode(x):
    n = int(np.ceil(np.log2(len(x))))
    # TODO: pad x with zeros to length 2 ** n, divide by its length
    return np.zeros(2 ** n), n

amps, n = amp_encode(FEATURES)
print(n)
print(np.round(amps ** 2, 3).tolist())
```

**Expected output**

```text
3
[0.29, 0.032, 0.0, 0.129, 0.516, 0.032, 0.0, 0.0]
```

## Exercise 3: Fit on a 12-qubit device

For 8, 20, 500 and 5000 features, print the qubits that angle and amplitude encoding need, and yes or no for whether each fits on the 12-qubit device.

**Starter code**

```python
def fits(q):
    return 'yes' if q <= DEVICE_QUBITS else 'no'

for d in (8, 20, 500, 5000):
    angle_q = 0  # TODO: one qubit per feature
    amp_q = 0    # TODO: log2(d), rounded up
    print(d, 'angle', angle_q, fits(angle_q), '| amplitude', amp_q, fits(amp_q))
```

**Expected output**

```text
8 angle 8 yes | amplitude 3 yes
20 angle 20 no | amplitude 5 yes
500 angle 500 no | amplitude 9 yes
5000 angle 5000 no | amplitude 13 no
```

---

## Solutions

### Exercise 1: Angle-encode one value

```python
def angle_state(v):
    return ry(np.pi * v) @ ZERO

print(np.round(angle_state(0.25), 3).tolist())
print(np.round(angle_state(1.0), 3).tolist())
```

### Exercise 2: Amplitude-encode six values

```python
def amp_encode(x):
    n = int(np.ceil(np.log2(len(x))))
    padded = np.zeros(2 ** n)
    padded[: len(x)] = x
    return padded / np.linalg.norm(padded), n

amps, n = amp_encode(FEATURES)
print(n)
print(np.round(amps ** 2, 3).tolist())
```

### Exercise 3: Fit on a 12-qubit device

```python
def fits(q):
    return 'yes' if q <= DEVICE_QUBITS else 'no'

for d in (8, 20, 500, 5000):
    angle_q = d
    amp_q = int(np.ceil(np.log2(d)))
    print(d, 'angle', angle_q, fits(angle_q), '| amplitude', amp_q, fits(amp_q))
```
