"""Chapter 4 · Measurement, Shots and Uncertainty. Why one run is one sample.
We prepare a qubit whose P(1) is 0.3, then estimate it from shots, the way
you would on Qiskit Aer or real hardware. NumPy stands in for the device.
Run:  python ch04_measurement_shots_and_uncertainty_demo.py
"""
import numpy as np

rng = np.random.default_rng(seed=4)  # fixed seed: same output every run

# 1. A "risk qubit": RY(theta)|0> with P(1) = 0.3 (think: a 30% event)
p_true = 0.3
theta = 2 * np.arcsin(np.sqrt(p_true))
psi = np.array([np.cos(theta / 2), np.sin(theta / 2)])   # amplitudes
z_exact = abs(psi[0]) ** 2 - abs(psi[1]) ** 2            # <Z> = P(0) - P(1)

def measure(state, shots):  # each shot gives ONE bit: 1 with prob |b|^2
    return (rng.random(shots) < abs(state[1]) ** 2).astype(int)

# 2. More shots, smaller error: spread over 500 repeated experiments
def spread(shots, repeats=500):
    estimates = rng.binomial(shots, p_true, size=repeats) / shots
    return estimates.std()

def formula(shots):  # standard error of a measured probability
    return np.sqrt(p_true * (1 - p_true) / shots)

# 3. Collapse: after a measurement the qubit IS |0> or |1>
def remeasure(bits):
    after = np.eye(2)[bits]                       # collapsed state per shot
    again = rng.random(len(bits)) < after[:, 1] ** 2   # measure each again
    return int((again.astype(int) == bits).sum())

if __name__ == "__main__":
    print(f"target P(1) = {p_true}   exact <Z> = {z_exact:.3f}")
    print("shots   one run P(1)   spread (500 runs)   formula")
    for n in (10, 100, 1000, 10000):
        one = measure(psi, n).mean()
        print(f"{n:>5}   {one:<14.3f} {spread(n):<19.4f} {formula(n):.4f}")
    bits = measure(psi, 1000)
    print("re-measure:", remeasure(bits), "of 1000 second readings match")
    print(f"<Z> from 1000 shots: {1 - 2 * bits.mean():.3f}")
    for eps in (0.01, 0.001):  # shots so one standard error is eps
        need = int(np.ceil(p_true * (1 - p_true) / eps ** 2))
        print(f"shots for +-{eps}: {need}")
