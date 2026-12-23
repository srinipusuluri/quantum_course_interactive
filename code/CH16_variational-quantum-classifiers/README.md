# Lab for Chapter 16: Variational Quantum Classifiers

Quantum Computing, QML & Quantum Finance

Files: `CH16_variational-quantum-classifiers_lab_starter.py` (fill in the TODOs) and `CH16_variational-quantum-classifiers_lab_solution.py` (check your work). Chapter demo: `CH16_variational-quantum-classifiers_demo.py`.

Run a file with `python <file>.py`, or open the chapter on the course site and use the Lab tab, which runs Python and NumPy in your browser. Needs: Python 3.10+ and NumPy.

Both files start with this shared setup:

```python
import numpy as np

rng = np.random.default_rng(seed=6)  # fixed seed: same output every run

def ry(t):
    c, s = np.cos(t / 2), np.sin(t / 2)
    return np.array([[c, -s], [s, c]])

def expect_z(state):  # <Z> = P(0) - P(1)
    return float(state[0] ** 2 - state[1] ** 2)

XS = np.array([0.2, 0.5, 2.6, 2.9])  # synthetic feature values
YS = np.array([1, 1, -1, -1])         # labels
```

## Exercise 1: Parameter shift by hand

Write shift grad, which runs f at theta plus and minus pi over 2 and halves the difference. Compare it at theta 0.8 with the exact derivative of f, which is minus sine of theta.

**Starter code**

```python
def f(theta):
    return expect_z(ry(theta) @ np.array([1.0, 0.0]))

def shift_grad(theta):
    # TODO: (f(theta + pi/2) - f(theta - pi/2)) / 2
    return 0.0

print(round(shift_grad(0.8), 3))
print(round(-np.sin(0.8), 3))
```

**Expected output**

```text
-0.717
-0.717
```

## Exercise 2: Train a one-qubit model

The model encodes x, then applies a trainable rotation. Write grad with the parameter shift and the chain rule, then train from theta 1.5. Print the step, theta and loss every 10 steps.

**Starter code**

```python
def model(x, theta):
    return expect_z(ry(theta) @ ry(x) @ np.array([1.0, 0.0]))

def loss(theta):
    return np.mean([(model(x, theta) - t) ** 2 for x, t in zip(XS, YS)])

def grad(theta):
    # TODO: mean of 2 * (model - label) * parameter-shift derivative
    return 0.0

theta = 1.5
for step in range(31):
    if step % 10 == 0:
        print(step, round(theta, 3), round(float(loss(theta)), 3))
    theta = theta - 0.5 * grad(theta)
```

**Expected output**

```text
0 1.5 0.985
10 0.071 0.01
20 0.025 0.009
30 0.021 0.009
```

## Exercise 3: Gradients from shots

On hardware f comes from shots. Write f shots, which estimates f from 200 shots with a binomial draw. Compute the shift gradient at 0.8 five times, then print the values, their mean and their spread.

**Starter code**

```python
def f_shots(theta, shots=200):
    p1 = np.sin(theta / 2) ** 2  # probability of measuring 1
    # TODO: 1 - 2 * (number of ones from rng.binomial) / shots
    return 0.0

def shot_grad(theta):
    return (f_shots(theta + np.pi / 2) - f_shots(theta - np.pi / 2)) / 2

g = np.array([shot_grad(0.8) for _ in range(5)])
print(np.round(g, 3).tolist())
print(round(float(g.mean()), 3), round(float(g.std()), 3))
```

**Expected output**

```text
[-0.725, -0.73, -0.65, -0.72, -0.735]
-0.712 0.031
```

---

## Solutions

### Exercise 1: Parameter shift by hand

```python
def f(theta):
    return expect_z(ry(theta) @ np.array([1.0, 0.0]))

def shift_grad(theta):
    return (f(theta + np.pi / 2) - f(theta - np.pi / 2)) / 2

print(round(shift_grad(0.8), 3))
print(round(-np.sin(0.8), 3))
```

### Exercise 2: Train a one-qubit model

```python
def model(x, theta):
    return expect_z(ry(theta) @ ry(x) @ np.array([1.0, 0.0]))

def loss(theta):
    return np.mean([(model(x, theta) - t) ** 2 for x, t in zip(XS, YS)])

def grad(theta):
    s = np.pi / 2
    return np.mean([2 * (model(x, theta) - t)
                    * (model(x, theta + s) - model(x, theta - s)) / 2
                    for x, t in zip(XS, YS)])

theta = 1.5
for step in range(31):
    if step % 10 == 0:
        print(step, round(theta, 3), round(float(loss(theta)), 3))
    theta = theta - 0.5 * grad(theta)
```

### Exercise 3: Gradients from shots

```python
def f_shots(theta, shots=200):
    p1 = np.sin(theta / 2) ** 2  # probability of measuring 1
    return 1 - 2 * rng.binomial(shots, p1) / shots

def shot_grad(theta):
    return (f_shots(theta + np.pi / 2) - f_shots(theta - np.pi / 2)) / 2

g = np.array([shot_grad(0.8) for _ in range(5)])
print(np.round(g, 3).tolist())
print(round(float(g.mean()), 3), round(float(g.std()), 3))
```
