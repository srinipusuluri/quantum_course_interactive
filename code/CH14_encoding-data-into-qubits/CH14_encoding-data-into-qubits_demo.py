"""Chapter 14 · Encoding Data into Qubits. Basis, angle and amplitude encoding.
One SYNTHETIC transaction (4 features scaled to 0..1) is loaded three ways
into an exact NumPy state vector. Qiskit and PennyLane offer the same ideas
as ready-made circuits (for example PennyLane's AngleEmbedding).
Run:  python ch14_encoding_data_into_qubits_demo.py
"""
import numpy as np
from functools import reduce

x = np.array([0.8, 0.1, 0.5, 0.3])  # amount, hour, distance, merchant risk
ZERO = np.array([1.0, 0.0])

def ry(theta):  # rotation about the Y axis: real amplitudes, easy to read
    c, s = np.cos(theta / 2), np.sin(theta / 2)
    return np.array([[c, -s], [s, c]])

# 1. Basis encoding: one qubit per bit, so continuous data must be rounded
def basis_encode(x, threshold=0.5):
    label = "".join("1" if xi >= threshold else "0" for xi in x)
    state = np.zeros(2 ** len(x))
    state[int(label, 2)] = 1.0  # a single basis state, e.g. |1010>
    return label, state

# 2. Angle encoding: one qubit per feature, one rotation each (depth 1)
def angle_encode(x):
    qubits = [ry(np.pi * xi) @ ZERO for xi in x]
    return reduce(np.kron, qubits)  # tensor product of the qubits

# 3. Amplitude encoding: the whole vector becomes the amplitudes
def amplitude_encode(x):
    n = int(np.ceil(np.log2(len(x))))  # only log2(d) qubits
    padded = np.zeros(2 ** n)
    padded[: len(x)] = x
    return padded / np.linalg.norm(padded), n  # normalized: length is lost

if __name__ == "__main__":
    label, b = basis_encode(x)
    print("features:", x)
    print(f"basis:     |{label}>, amplitude", b[int(label, 2)], "(detail lost)")
    a = angle_encode(x)
    p1 = np.round(np.sin(np.pi * x / 2) ** 2, 3)  # P(1) of each qubit
    print(f"angle:     {len(x)} qubits, {len(a)} amplitudes, sum {a @ a:.3f}")
    print("angle:     P(1) per qubit", p1)
    amps, n = amplitude_encode(x)
    print("amplitude:", n, "qubits, amplitudes", np.round(amps, 3))
    print("amplitude: probabilities", np.round(amps ** 2, 3))
    print("amplitude: keep the length", round(float(np.linalg.norm(x)), 3))
    print("qubits for d features:   basis  angle  amplitude")
    for d in (4, 64, 1024):
        print(f"  d = {d:4}                {d:5}  {d:5}  {int(np.ceil(np.log2(d))):9}")
    print("circuit cost: angle depth 1; amplitude prep grows with d")
