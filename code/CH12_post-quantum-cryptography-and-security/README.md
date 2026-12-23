# Lab for Chapter 12: Post-Quantum Cryptography and Security

Quantum Computing, QML & Quantum Finance

Files: `CH12_post-quantum-cryptography-and-security_lab_starter.py` (fill in the TODOs) and `CH12_post-quantum-cryptography-and-security_lab_solution.py` (check your work). Chapter demo: `CH12_post-quantum-cryptography-and-security_demo.py`.

Run a file with `python <file>.py`, or open the chapter on the course site and use the Lab tab, which runs Python and NumPy in your browser. Needs: Python 3.10+ and NumPy.

Both files start with this shared setup:

```python
import numpy as np

# Synthetic data only: no real cryptography runs in this lab
ALGS = ['RSA-4096', 'AES-256', 'ECDSA-P256', 'SHA-384', 'ML-DSA-65', 'DH-2048']
NAMES = ['card vault', 'trade logs', 'mobile app', 'pension records']
X = np.array([10, 7, 3, 40])  # years the data must stay secret
Y = np.array([2, 2, 2, 6])    # years the migration will take
NOW, Q_YEAR = 2026, 2040      # scenario: capable quantum computer in 2040
```

## Exercise 1: Mosca's rule

Write mosca, which returns True when x plus y is greater than z. Check a vault with x 10, y 3 and z 12, then a chat log with x 2, y 2 and z 12.

**Starter code**

```python
def mosca(x, y, z):
    # TODO: at risk when x + y is greater than z
    return False

print(mosca(10, 3, 12))
print(mosca(2, 2, 12))
```

**Expected output**

```text
True
False
```

## Exercise 2: Flag quantum-vulnerable

Write vulnerable, which returns True for algorithms that Shor's algorithm breaks: names starting with RSA, EC or DH. Print the flagged algorithms from the list, then how many there are.

**Starter code**

```python
def vulnerable(alg):
    # TODO: True if alg starts with 'RSA', 'EC' or 'DH'
    return False

flagged = [a for a in ALGS if vulnerable(a)]
print(flagged)
print(len(flagged))
```

**Expected output**

```text
['RSA-4096', 'ECDSA-P256', 'DH-2048']
3
```

## Exercise 3: Latest start year

With quantum arriving in the scenario year, each system must start migrating by that year minus x minus y. Compute it with NumPy, then print every system, most urgent first, with its year and late or years left.

**Starter code**

```python
def start_by(x, y, q_year):
    # TODO: return q_year - x - y (works on whole arrays)
    return np.zeros_like(x)

years = start_by(X, Y, Q_YEAR)
for i in np.argsort(years, kind='stable'):
    left = years[i] - NOW
    note = 'late' if left < 0 else f'{left} years left'
    print(NAMES[i], int(years[i]), note)
```

**Expected output**

```text
pension records 1994 late
card vault 2028 2 years left
trade logs 2031 5 years left
mobile app 2035 9 years left
```

---

## Solutions

### Exercise 1: Mosca's rule

```python
def mosca(x, y, z):
    return x + y > z

print(mosca(10, 3, 12))
print(mosca(2, 2, 12))
```

### Exercise 2: Flag quantum-vulnerable

```python
def vulnerable(alg):
    return alg.startswith(('RSA', 'EC', 'DH'))

flagged = [a for a in ALGS if vulnerable(a)]
print(flagged)
print(len(flagged))
```

### Exercise 3: Latest start year

```python
def start_by(x, y, q_year):
    return q_year - x - y

years = start_by(X, Y, Q_YEAR)
for i in np.argsort(years, kind='stable'):
    left = years[i] - NOW
    note = 'late' if left < 0 else f'{left} years left'
    print(NAMES[i], int(years[i]), note)
```
