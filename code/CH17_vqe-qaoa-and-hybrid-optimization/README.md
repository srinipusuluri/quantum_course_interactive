# Lab for Chapter 17: VQE, QAOA and Hybrid Optimization

Quantum Computing, QML & Quantum Finance

Files: `CH17_vqe-qaoa-and-hybrid-optimization_lab_starter.py` (fill in the TODOs) and `CH17_vqe-qaoa-and-hybrid-optimization_lab_solution.py` (check your work). Chapter demo: `CH17_vqe-qaoa-and-hybrid-optimization_demo.py`.

Run a file with `python <file>.py`, or open the chapter on the course site and use the Lab tab, which runs Python and NumPy in your browser. Needs: Python 3.10+ and NumPy.

Both files start with this shared setup:

```python
import itertools
from functools import reduce
import numpy as np

X = np.array([[0, 1], [1, 0]])
EDGES = [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4)]  # 5 nodes: a triangle plus a tail
```

## Exercise 1: Score a cut

Write cut value, which counts the edges whose two ends are in different groups. Print it for the groups 0, 1, 0, 1, 0 and for all ones.

**Starter code**

```python
def cut_value(bits, edges):
    # TODO: count edges (i, j) where bits[i] differs from bits[j]
    return 0

print(cut_value((0, 1, 0, 1, 0), EDGES))
print(cut_value((1, 1, 1, 1, 1), EDGES))
```

**Expected output**

```text
4
0
```

## Exercise 2: Brute force baseline

Build the classical baseline. Score all 32 answers for the five node graph, then print the best cut and how many answers reach it.

**Starter code**

```python
answers = list(itertools.product([0, 1], repeat=5))
# TODO: score every answer with cut_value, find the best and count it
cuts = [1 for a in answers]  # placeholder
best = max(cuts)
print("best cut", best, "optimal answers", cuts.count(best))
```

**Expected output**

```text
best cut 4 optimal answers 6
```

## Exercise 3: QAOA expected cut

Write expected cut for a depth one QAOA circuit on n qubits: equal amplitudes, a phase of gamma times each cut, then the RX mixer on every qubit. Grid search the angles and print the best expected cut and its ratio.

**Starter code**

```python
def expected_cut(gamma, beta, edges, n):
    cut = np.array([cut_value(a, edges)
                    for a in itertools.product([0, 1], repeat=n)])
    # TODO: start with equal amplitudes, multiply by exp(-1j * gamma * cut),
    # apply reduce(np.kron, [rx] * n) where rx = cos(beta) I - 1j sin(beta) X,
    # then return the probabilities @ cut
    return 0.0

angles = np.linspace(0, np.pi, 31)
top = max(expected_cut(g, b, EDGES, 5) for g in angles for b in angles / 2)
print("QAOA expected cut", round(top, 3), "ratio", round(top / best, 3))
```

**Expected output**

```text
QAOA expected cut 3.44 ratio 0.86
```

---

## Solutions

### Exercise 1: Score a cut

```python
def cut_value(bits, edges):
    return sum(1 for i, j in edges if bits[i] != bits[j])

print(cut_value((0, 1, 0, 1, 0), EDGES))
print(cut_value((1, 1, 1, 1, 1), EDGES))
```

### Exercise 2: Brute force baseline

```python
answers = list(itertools.product([0, 1], repeat=5))
cuts = [cut_value(a, EDGES) for a in answers]
best = max(cuts)
print("best cut", best, "optimal answers", cuts.count(best))
```

### Exercise 3: QAOA expected cut

```python
def expected_cut(gamma, beta, edges, n):
    cut = np.array([cut_value(a, edges)
                    for a in itertools.product([0, 1], repeat=n)])
    state = np.ones(2 ** n, dtype=complex) / np.sqrt(2 ** n)
    state = np.exp(-1j * gamma * cut) * state
    rx = np.cos(beta) * np.eye(2) - 1j * np.sin(beta) * X
    state = reduce(np.kron, [rx] * n) @ state
    return float(np.abs(state) ** 2 @ cut)

angles = np.linspace(0, np.pi, 31)
top = max(expected_cut(g, b, EDGES, 5) for g in angles for b in angles / 2)
print("QAOA expected cut", round(top, 3), "ratio", round(top / best, 3))
```
