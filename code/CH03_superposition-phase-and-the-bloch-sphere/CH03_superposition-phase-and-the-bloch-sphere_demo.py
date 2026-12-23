"""Chapter 3 · Superposition, Phase and the Bloch Sphere. Geometry in NumPy.
Every single-qubit state is a point on a sphere, set by two angles. Gates turn
the point; phase sets how amplitudes interfere. Exact state-vector math, the
same a simulator such as Qiskit Aer runs (its plot_bloch_vector draws it).
Run:  python ch03_superposition_phase_and_the_bloch_sphere_demo.py
"""
import numpy as np

rng = np.random.default_rng(seed=3)  # fixed seed: same output every run
H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)      # Hadamard
Z = np.array([[1, 0], [0, -1]])                   # phase flip: turns |1> by -1

# 1. Two angles describe any qubit: theta (north to south), phi (around)
def state(theta, phi):
    return np.array([np.cos(theta / 2), np.exp(1j * phi) * np.sin(theta / 2)])

def bloch(s):  # the point (x, y, z) on the sphere for state s = [a, b]
    a, b = s
    xy = 2 * np.conj(a) * b
    xyz = np.round([xy.real, xy.imag, abs(a) ** 2 - abs(b) ** 2], 3) + 0.0
    return tuple(float(v) for v in xyz)

def p0(s):  # Born rule: probability of measuring 0
    return round(float(abs(s[0]) ** 2), 3)

# 2. Five famous states: all but |0> and |1> are 50/50 superpositions
named = {"|0>": (0, 0), "|1>": (np.pi, 0), "|+>": (np.pi / 2, 0),
         "|->": (np.pi / 2, np.pi), "|+i>": (np.pi / 2, np.pi / 2)}

# 3. Interference: add a phase phi, then H. P(0) follows cos^2(phi / 2)
def fringe(phi, shots=1000):
    s = H @ state(np.pi / 2, phi)
    zeros = int((rng.random(shots) < abs(s[0]) ** 2).sum())
    return p0(s), zeros

if __name__ == "__main__":
    print("state  P(0)   Bloch point (x, y, z)")
    for name, (th, ph) in named.items():
        print(f"{name:6} {p0(state(th, ph)):<6} {bloch(state(th, ph))}")
    plus = state(np.pi / 2, 0)
    print("Z|+>  ", bloch(Z @ plus), " Z turns + into - around z")
    print("H|+>  ", bloch(H @ plus), " H swaps the x and z axes")
    print("phase phi  P(0) after H  zeros in 1000 shots")
    for deg in (0, 45, 90, 135, 180):
        prob, zeros = fringe(np.radians(deg))
        print(f"{deg:>5} deg  {prob:<12} {zeros}")
