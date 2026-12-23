# Lab for Chapter 13: Quantum Machine Learning: The Landscape

Quantum Computing, QML & Quantum Finance

Files: `CH13_quantum-machine-learning-the-landscape_lab_starter.py` (fill in the TODOs) and `CH13_quantum-machine-learning-the-landscape_lab_solution.py` (check your work). Chapter demo: `CH13_quantum-machine-learning-the-landscape_demo.py`.

Run a file with `python <file>.py`, or open the chapter on the course site and use the Lab tab, which runs Python and NumPy in your browser. Needs: Python 3.10+ and NumPy.

Both files start with this shared setup:

```python
import numpy as np

CHECKLIST = ['data encoding cost', 'circuit depth', 'number of shots',
             'noise model', 'trainability', 'dataset size',
             'classical baseline quality', 'total runtime', 'reproducibility']
# Synthetic test accuracies from an imaginary fraud experiment
RESULTS = {'quantum kernel': 0.91, 'classical SVM': 0.90, 'logistic': 0.84}
N_TEST = 100
ACC_Q = np.array([0.91, 0.86, 0.93, 0.88, 0.87])  # quantum, 5 seeds
ACC_C = np.array([0.90, 0.89, 0.90, 0.91, 0.88])  # classical, 5 seeds
```

## Exercise 1: Score a claim

A paper reports circuit depth, number of shots, baseline quality and reproducibility. Write score, which returns how many checklist items are reported and the missing ones. Print the score and the first two missing items.

**Starter code**

```python
def score(reported):
    # TODO: count checklist items in reported, list the missing ones
    return 0, []

reported = {'circuit depth', 'number of shots',
            'classical baseline quality', 'reproducibility'}
n, missing = score(reported)
print(f'{n}/{len(CHECKLIST)}')
print(missing[:2])
```

**Expected output**

```text
4/9
['data encoding cost', 'noise model']
```

## Exercise 2: Gap in test points

Accuracy gaps hide how few examples differ. Write gap, which turns two accuracies into a number of test points out of the 100 in the test set. Print the quantum kernel's gap over the SVM, then over logistic regression.

**Starter code**

```python
def gap(a, b, n=N_TEST):
    # TODO: (a - b) times n, rounded to a whole number
    return 0

q = RESULTS['quantum kernel']
print(gap(q, RESULTS['classical SVM']))
print(gap(q, RESULTS['logistic']))
```

**Expected output**

```text
1
7
```

## Exercise 3: Repeat over seeds

One seed can mislead. Print the mean and standard deviation of both accuracy arrays, rounded to 3 places. Then print quantum wins only if its mean beats the classical mean by more than the larger spread.

**Starter code**

```python
def summary(acc):
    # TODO: return the mean and the std, each rounded to 3 places
    return 0.0, 0.0

mq, sq = summary(ACC_Q)
mc, sc = summary(ACC_C)
print(mq, sq)
print(mc, sc)
# TODO: compare mq - mc with max(sq, sc)
print('no clear winner')
```

**Expected output**

```text
0.89 0.026
0.896 0.01
no clear winner
```

---

## Solutions

### Exercise 1: Score a claim

```python
def score(reported):
    missing = [c for c in CHECKLIST if c not in reported]
    return len(CHECKLIST) - len(missing), missing

reported = {'circuit depth', 'number of shots',
            'classical baseline quality', 'reproducibility'}
n, missing = score(reported)
print(f'{n}/{len(CHECKLIST)}')
print(missing[:2])
```

### Exercise 2: Gap in test points

```python
def gap(a, b, n=N_TEST):
    return round((a - b) * n)

q = RESULTS['quantum kernel']
print(gap(q, RESULTS['classical SVM']))
print(gap(q, RESULTS['logistic']))
```

### Exercise 3: Repeat over seeds

```python
def summary(acc):
    return round(float(acc.mean()), 3), round(float(acc.std()), 3)

mq, sq = summary(ACC_Q)
mc, sc = summary(ACC_C)
print(mq, sq)
print(mc, sc)
print('quantum wins' if mq - mc > max(sq, sc) else 'no clear winner')
```
