"""Chapter 1 · Quantum Computing: The Big Idea. A bit versus a qubit in NumPy.
We simulate the qubit's state vector exactly, the way a simulator such as
Qiskit Aer does. No quantum SDK, account or hardware needed.
Run:  python ch01_quantum_computing_the_big_idea_demo.py
"""
import numpy as np

rng = np.random.default_rng(seed=7)  # fixed seed: same output every run

# 1. A qubit is a vector of two amplitudes: one for |0>, one for |1>
zero = np.array([1, 0], dtype=complex)            # the state |0>
H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)      # the Hadamard gate

def probs(state):  # Born rule: probability = |amplitude| squared
    return np.round(np.abs(state) ** 2, 3)

def measure(state, shots=1000):  # every shot gives ONE classical bit
    p = np.abs(state) ** 2
    bits = rng.choice([0, 1], size=shots, p=p / p.sum())
    return {"0": int((bits == 0).sum()), "1": int((bits == 1).sum())}

# 2. Superposition: H turns |0> into equal amplitudes for 0 and 1
plus = H @ zero

# 3. Interference: a second H makes the two paths to |1> cancel out
back = H @ plus

# 4. A classical random coin, flipped twice, is still 50/50
def coin_twice(shots=1000):
    flips = rng.integers(0, 2, size=shots) ^ rng.integers(0, 2, size=shots)
    return {"0": int((flips == 0).sum()), "1": int((flips == 1).sum())}

if __name__ == "__main__":
    print("|0>       amps", np.round(zero.real, 3), "probs", probs(zero))
    print("H|0>      amps", np.round(plus.real, 3), "probs", probs(plus))
    print("H|0>      1000 shots", measure(plus))
    print("H H|0>    amps", np.round(back.real, 3), "probs", probs(back))
    print("H H|0>    1000 shots", measure(back))
    print("coin x2   1000 flips", coin_twice())
