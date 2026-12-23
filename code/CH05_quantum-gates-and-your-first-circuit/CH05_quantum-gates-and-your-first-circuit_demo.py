"""Chapter 5 · Quantum Gates and Your First Circuit. Gates as 2x2 matrices.
A circuit is a list of gates applied in order. In Qiskit the same circuit is
qc.h(0); qc.z(0); qc.h(0). Here NumPy does the matrix math exactly.
Run:  python ch05_quantum_gates_and_your_first_circuit_demo.py
"""
import numpy as np

rng = np.random.default_rng(seed=5)  # fixed seed: same output every run

# 1. The everyday single-qubit gates, as matrices
I = np.eye(2)
X = np.array([[0, 1], [1, 0]])                  # bit flip (NOT)
Y = np.array([[0, -1j], [1j, 0]])               # bit and phase flip
Z = np.array([[1, 0], [0, -1]])                 # phase flip
H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)    # superposition maker
S = np.diag([1, 1j])                            # quarter turn of phase
T = np.diag([1, np.exp(1j * np.pi / 4)])        # eighth turn of phase

def RY(t):  # rotation about the y axis by angle t
    return np.array([[np.cos(t / 2), -np.sin(t / 2)],
                     [np.sin(t / 2), np.cos(t / 2)]])

def RX(t):  # rotation about the x axis by angle t
    return np.cos(t / 2) * I - 1j * np.sin(t / 2) * X

# 2. Every gate is unitary: U-dagger times U is the identity
def unitary(U):
    return bool(np.allclose(U.conj().T @ U, I))

# 3. A circuit: apply gates left to right; the matrix is the reverse product
def circuit(gates):
    U = I
    for g in gates:
        U = g @ U                               # later gates go on the left
    return U

def same_up_to_phase(A, B):  # equal except for a global phase?
    k = np.vdot(A.ravel(), B.ravel()) / np.vdot(A.ravel(), A.ravel())
    return bool(np.isclose(abs(k), 1) and np.allclose(k * A, B))

def amps(v):  # compact amplitudes, e.g. [0, 1j] prints as 0, 1i
    return ", ".join(f"{z.real:.3g}" if abs(z.imag) < 1e-9 else
                     f"{z.imag:.3g}i" for z in np.round(v, 3) + 0)

if __name__ == "__main__":
    zero = np.array([1, 0], dtype=complex)
    gates = {"X": X, "Y": Y, "Z": Z, "H": H, "S": S, "T": T,
             "RY(pi/2)": RY(np.pi / 2), "RX(pi/2)": RX(np.pi / 2)}
    print("gate      unitary  gate applied to |0>")
    for name, g in gates.items():
        print(f"{name:9} {str(unitary(g)):8} [{amps(g @ zero)}]")
    print("H, Z, H equals X:        ", np.allclose(circuit([H, Z, H]), X))
    print("X, Z equals Z, X:        ", np.allclose(circuit([X, Z]), circuit([Z, X])))
    print("RX(pi) = X up to phase:  ", same_up_to_phase(RX(np.pi), X))
    p0 = abs((circuit([H, T, H]) @ zero)[0]) ** 2
    zeros = int((rng.random(1000) < p0).sum())
    print(f"H, T, H on |0>: P(0) = {p0:.3f}, {zeros} zeros in 1000 shots")
