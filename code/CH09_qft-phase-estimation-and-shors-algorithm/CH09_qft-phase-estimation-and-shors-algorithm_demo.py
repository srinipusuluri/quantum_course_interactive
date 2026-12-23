"""Chapter 9 · QFT, Phase Estimation and Shor's Algorithm, simulated in NumPy.
The QFT as a matrix, phase estimation on its counting register, and the
classical half of Shor's algorithm for 15. Qiskit has a QFT circuit and phase
estimation built in; here the period search is a classical stand-in.
Run:  python ch09_qft_phase_estimation_and_shors_algorithm_demo.py
"""
from math import gcd
import numpy as np

def qft(n):  # the QFT on n qubits is an N x N matrix, N = 2**n
    N = 2 ** n
    j, k = np.meshgrid(np.arange(N), np.arange(N))
    return np.exp(2j * np.pi * j * k / N) / np.sqrt(N)

# 1. The QFT is unitary, and it is the discrete Fourier transform
F = qft(3)
x = np.arange(8) % 3 + 1.0                       # any 8-number input
is_unitary = np.allclose(F.conj().T @ F, np.eye(8))
is_dft = np.allclose(F @ x, np.fft.ifft(x) * np.sqrt(8))

# 2. A periodic state (period 4) turns into peaks at multiples of 8/4
periodic = np.zeros(8); periodic[[1, 5]] = 1 / np.sqrt(2)
peaks = np.round(np.abs(F @ periodic) ** 2, 3)

# 3. Phase estimation: the counting register holds e^(2 pi i phi k),
#    and the inverse QFT turns that phase into a readable binary number
def estimate_phase(phi, n):
    N = 2 ** n
    register = np.exp(2j * np.pi * phi * np.arange(N)) / np.sqrt(N)
    p = np.abs(qft(n).conj().T @ register) ** 2   # inverse QFT, then measure
    best = int(np.argmax(p))
    return best / N, round(float(p[best]), 3)     # estimate, its probability

# 4. Shor, classical half: find the period r of a^x mod N, then use gcd
def period(a, N):   # a quantum computer does THIS step with phase estimation
    r, value = 1, a % N
    while value != 1:
        r, value = r + 1, (value * a) % N
    return r

if __name__ == "__main__":
    print(f"QFT(3 qubits) unitary: {is_unitary}, equals the DFT: {is_dft}")
    print("period-4 state after QFT:", " ".join(f"{q:g}" for q in peaks))
    for phi, n in [(0.375, 3), (0.3, 3), (0.3, 6)]:
        est, prob = estimate_phase(phi, n)
        print(f"phase {phi} with {n} qubits -> {est:.4f} (prob {prob})")
    a, N = 7, 15
    print(f"{a}^x mod {N}:", [pow(a, x, N) for x in range(8)])
    r = period(a, N)
    half = pow(a, r // 2)
    print(f"period r = {r} -> gcd({half}-1, {N}) = {gcd(half - 1, N)},"
          f" gcd({half}+1, {N}) = {gcd(half + 1, N)}")
