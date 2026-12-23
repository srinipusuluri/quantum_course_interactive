# Lab for Chapter 18: Quantum Portfolio Optimization

Quantum Computing, QML & Quantum Finance

Files: `CH18_quantum-portfolio-optimization_lab_starter.py` (fill in the TODOs) and `CH18_quantum-portfolio-optimization_lab_solution.py` (check your work). Chapter demo: `CH18_quantum-portfolio-optimization_demo.py`.

Run a file with `python <file>.py`, or open the chapter on the course site and use the Lab tab, which runs Python and NumPy in your browser. Needs: Python 3.10+ and NumPy.

Both files start with this shared setup:

```python
import itertools
import numpy as np

NAMES = ["FUND", "CRYPTO", "BOND", "REIT"]
MU = np.array([0.08, 0.20, 0.03, 0.07])    # synthetic yearly returns
VOL = np.array([0.15, 0.60, 0.05, 0.18])   # synthetic volatilities
CORR = np.array([[1, 0.3, -0.2, 0.5], [0.3, 1, 0, 0.2],
                 [-0.2, 0, 1, -0.1], [0.5, 0.2, -0.1, 1]])
COV = np.outer(VOL, VOL) * CORR
K, RISK = 2, 0.5
ALL = [np.array(x) for x in itertools.product([0, 1], repeat=4)]
```

## Exercise 1: QUBO energy

Write energy: risk aversion times the covariance of the chosen assets, minus the return of the chosen assets, plus a penalty times the squared gap from K. Print it for fund plus bond, and for crypto alone.

**Starter code**

```python
def energy(x, penalty):
    # TODO: RISK * x @ COV @ x - MU @ x + penalty * (x.sum() - K) ** 2
    return 0.0

print(round(energy(np.array([1, 0, 1, 0]), 0.3), 4))
print(round(energy(np.array([0, 1, 0, 0]), 0.3), 4))
```

**Expected output**

```text
-0.099
0.28
```

## Exercise 2: Brute force portfolio

Write best portfolio, which returns the portfolio with the lowest energy out of all 16. Print the names of its assets and its energy, with a penalty of 0.3.

**Starter code**

```python
def best_portfolio(penalty):
    # TODO: return min(ALL, key=...) using energy(x, penalty)
    return ALL[0]

x = best_portfolio(0.3)
print([n for n, k in zip(NAMES, x) if k], round(energy(x, 0.3), 4))
```

**Expected output**

```text
['FUND', 'REIT'] -0.1091
```

## Exercise 3: Tune the budget penalty

Try penalties of 0, 0.05 and 0.3. For each, find the best portfolio and print how many assets it holds and whether it meets the budget of exactly K assets. What happens with no penalty?

**Starter code**

```python
for penalty in [0.0, 0.05, 0.3]:
    x = best_portfolio(penalty)
    # TODO: print penalty, number of assets, and whether x.sum() == K
    print(penalty, "TODO")
```

**Expected output**

```text
0.0 3 assets, valid: False
0.05 2 assets, valid: True
0.3 2 assets, valid: True
```

---

## Solutions

### Exercise 1: QUBO energy

```python
def energy(x, penalty):
    return RISK * x @ COV @ x - MU @ x + penalty * (x.sum() - K) ** 2

print(round(energy(np.array([1, 0, 1, 0]), 0.3), 4))
print(round(energy(np.array([0, 1, 0, 0]), 0.3), 4))
```

### Exercise 2: Brute force portfolio

```python
def best_portfolio(penalty):
    return min(ALL, key=lambda x: energy(x, penalty))

x = best_portfolio(0.3)
print([n for n, k in zip(NAMES, x) if k], round(energy(x, 0.3), 4))
```

### Exercise 3: Tune the budget penalty

```python
for penalty in [0.0, 0.05, 0.3]:
    x = best_portfolio(penalty)
    print(penalty, int(x.sum()), "assets, valid:", bool(x.sum() == K))
```
