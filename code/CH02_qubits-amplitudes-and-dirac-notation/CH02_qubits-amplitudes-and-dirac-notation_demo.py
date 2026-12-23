"""Chapter 2 · Qubits, Amplitudes and Dirac Notation. Kets as NumPy vectors.
A ket |psi> is a column of complex amplitudes, and the Born rule turns them
into probabilities. Same math a simulator such as Qiskit Aer runs inside.
Run:  python ch02_qubits_amplitudes_and_dirac_notation_demo.py
"""
import numpy as np

rng = np.random.default_rng(seed=2)  # fixed seed: same output every run

# 1. Kets are vectors of complex amplitudes (1j is Python's imaginary unit)
ket0 = np.array([1, 0], dtype=complex)            # |0>
ket1 = np.array([0, 1], dtype=complex)            # |1>
psi = (ket0 + 1j * ket1) / np.sqrt(2)             # (|0> + i|1>) / sqrt(2)

def bra(ket):  # the bra <psi| is the conjugate of the ket, laid flat
    return ket.conj()

def born(ket):  # Born rule: probability = |amplitude| squared
    return [round(float(p), 3) for p in np.abs(ket) ** 2]

def counts(ket, shots=1000):  # each shot returns ONE classical bit
    p = np.abs(ket) ** 2
    bits = rng.choice([0, 1], size=shots, p=p / p.sum())
    return {"0": int((bits == 0).sum()), "1": int((bits == 1).sum())}

# 2. A raw guess at amplitudes must be normalized: length 1
raw = np.array([1, 1 + 1j])
fixed = raw / np.linalg.norm(raw)

# 3. Phase: same probabilities now, but H reveals relative phase
H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)      # mixes |0> and |1>
plus = (ket0 + ket1) / np.sqrt(2)
states = {"plus":         plus,
          "global phase": np.exp(1j * np.pi / 3) * plus,  # whole state
          "relative i":   psi,                            # only |1> turns
          "relative -1":  (ket0 - ket1) / np.sqrt(2)}     # the minus state

def c(z):  # print a complex number compactly, e.g. 0.707i
    re, im = round(z.real, 3) + 0.0, round(z.imag, 3) + 0.0
    return f"{re}" if im == 0 else f"{im}i" if re == 0 else f"{re}{im:+}i"

if __name__ == "__main__":
    print("psi amplitudes    ", ", ".join(c(a) for a in psi))
    print("<0|psi>, <1|psi>  ", c(bra(ket0) @ psi) + ",", c(bra(ket1) @ psi))
    print("<psi|psi>         ", c(bra(psi) @ psi))
    print("Born probs        ", born(psi), "shots", counts(psi))
    print("raw length        ", round(float(np.linalg.norm(raw)), 3))
    print("normalized probs  ", born(fixed), "sum", round(sum(born(fixed)), 3))
    print("state          probs now     probs after H")
    for name, s in states.items():
        print(f"{name:14} {str(born(s)):13} {born(H @ s)}")
