"""
Quantum Computing, QML & Quantum Finance
Chapter 13: Quantum Machine Learning: The Landscape | Lab STARTER

Complete each exercise below, then run this file and compare with the expected output.
Run:  python CH13_quantum-machine-learning-the-landscape_lab_starter.py
Needs: Python 3.10+ and NumPy
"""
import numpy as np

CHECKLIST = ['data encoding cost', 'circuit depth', 'number of shots',
             'noise model', 'trainability', 'dataset size',
             'classical baseline quality', 'total runtime', 'reproducibility']
# Synthetic test accuracies from an imaginary fraud experiment
RESULTS = {'quantum kernel': 0.91, 'classical SVM': 0.90, 'logistic': 0.84}
N_TEST = 100
ACC_Q = np.array([0.91, 0.86, 0.93, 0.88, 0.87])  # quantum, 5 seeds
ACC_C = np.array([0.90, 0.89, 0.90, 0.91, 0.88])  # classical, 5 seeds


# ======================================================================
# Exercise 1: Score a claim
# A paper reports circuit depth, number of shots, baseline quality and
# reproducibility. Write score, which returns how many checklist items
# are reported and the missing ones. Print the score and the first two
# missing items.
# Expected output:
#   4/9
#   ['data encoding cost', 'noise model']
# ======================================================================
print("--- Exercise 1 ---")
def score(reported):
    # TODO: count checklist items in reported, list the missing ones
    return 0, []

reported = {'circuit depth', 'number of shots',
            'classical baseline quality', 'reproducibility'}
n, missing = score(reported)
print(f'{n}/{len(CHECKLIST)}')
print(missing[:2])


# ======================================================================
# Exercise 2: Gap in test points
# Accuracy gaps hide how few examples differ. Write gap, which turns two
# accuracies into a number of test points out of the 100 in the test
# set. Print the quantum kernel's gap over the SVM, then over logistic
# regression.
# Expected output:
#   1
#   7
# ======================================================================
print("--- Exercise 2 ---")
def gap(a, b, n=N_TEST):
    # TODO: (a - b) times n, rounded to a whole number
    return 0

q = RESULTS['quantum kernel']
print(gap(q, RESULTS['classical SVM']))
print(gap(q, RESULTS['logistic']))


# ======================================================================
# Exercise 3: Repeat over seeds
# One seed can mislead. Print the mean and standard deviation of both
# accuracy arrays, rounded to 3 places. Then print quantum wins only if
# its mean beats the classical mean by more than the larger spread.
# Expected output:
#   0.89 0.026
#   0.896 0.01
#   no clear winner
# ======================================================================
print("--- Exercise 3 ---")
def summary(acc):
    # TODO: return the mean and the std, each rounded to 3 places
    return 0.0, 0.0

mq, sq = summary(ACC_Q)
mc, sc = summary(ACC_C)
print(mq, sq)
print(mc, sc)
# TODO: compare mq - mc with max(sq, sc)
print('no clear winner')
