"""Chapter 10 · Noise, Decoherence and Error Correction, simulated in NumPy.
A density matrix tracks a noisy qubit, the way a noise model in Qiskit Aer
does. Then a 3-qubit repetition code fights bit flips by majority vote.
Real devices have richer noise; these are simple textbook channels.
Run:  python ch10_noise_decoherence_and_error_correction_demo.py
"""
import numpy as np

rng = np.random.default_rng(seed=10)  # fixed seed: same output every run
X = np.array([[0, 1], [1, 0]]); Z = np.diag([1, -1])
H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
rho0 = np.array([[1, 0], [0, 0]], dtype=complex)    # density matrix of |0>

def depolarize(rho, p):  # with probability p the qubit is scrambled
    return (1 - p) * rho + p * np.eye(2) / 2

def dephase(rho, p):     # with probability p a Z error hits: phase is lost
    return (1 - p) * rho + p * (Z @ rho @ Z)

# 1. Depth: X X ... X (an even count is the identity), 1% noise per gate
def p_correct(depth, p=0.01):
    rho = rho0
    for _ in range(depth):
        rho = depolarize(X @ rho @ X, p)
    return round(float(rho[0, 0].real), 3)          # chance we still read 0

# 2. Decoherence: H, wait t steps with 1% dephasing, H. Ideal: always 0
def interference_after(t, p=0.01):
    rho = H @ rho0 @ H
    for _ in range(t):
        rho = dephase(rho, p)
    rho = H @ rho @ H
    return round(float(rho[0, 0].real), 3)

# 3. Repetition code: copy a bit to 3 qubits, flip each with prob p, vote
def logical_error(p, trials=100_000):
    flips = rng.random((trials, 3)) < p             # which copies flipped
    return round(float(np.mean(flips.sum(axis=1) >= 2)), 4)  # majority wrong

if __name__ == "__main__":
    for d in [2, 20, 100, 400]:
        print(f"depth {d:>3}: P(correct) = {p_correct(d)}")
    for t in [0, 50, 200]:
        print(f"wait {t:>3} steps: P(0) after H, wait, H = {interference_after(t)}")
    print("bit-flip p   1 qubit   3-qubit code   formula 3p^2-2p^3")
    for p in [0.01, 0.1, 0.3]:
        formula = round(3 * p**2 - 2 * p**3, 4)
        print(f"{p:<10}   {p:>7}   {logical_error(p):>12}   {formula:>17}")
