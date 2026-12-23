"""Chapter 7 · Teleportation, Superdense Coding and QKD, simulated in NumPy.
Exact state vectors for superdense coding and teleportation, then the BB84 key
exchange with the same measurement rules. Real QKD needs photons and fibre;
in Qiskit you would build these as circuits and run them on a simulator.
Run:  python ch07_teleportation_superdense_coding_and_qkd_demo.py
"""
import numpy as np

rng = np.random.default_rng(seed=7)  # fixed seed: same output every run
I2 = np.eye(2); X = np.array([[0, 1], [1, 0]]); Z = np.diag([1, -1])
H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
CNOT = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]])
bell = np.array([1, 0, 0, 1]) / np.sqrt(2)   # (|00> + |11>) / root 2

# 1. Superdense coding: Alice touches ONLY her qubit, Bob reads 2 bits
def superdense(two_bits):
    gate = {"00": I2, "01": X, "10": Z, "11": Z @ X}[two_bits]
    state = np.kron(gate, I2) @ bell              # Alice encodes
    state = np.kron(H, I2) @ (CNOT @ state)       # Bob decodes
    return format(int(np.argmax(np.abs(state))), "02b")  # one sure outcome

# 2. Teleportation: send 0.6|0> + 0.8i|1> using a Bell pair + 2 bits
psi = np.array([0.6, 0.8j])
state = np.kron(psi, bell)                        # qubits: psi, Alice, Bob
state = np.kron(np.kron(H, I2), I2) @ (np.kron(CNOT, I2) @ state)  # CNOT, H
def teleport(m):  # Alice measured bits m; Bob fixes his qubit with X, Z
    bob = state.reshape(4, 2)[int(m, 2)]          # Bob's qubit for result m
    bob = bob / np.linalg.norm(bob)
    fix = (Z if m[0] == "1" else I2) @ (X if m[1] == "1" else I2)
    return round(abs(np.vdot(psi, fix @ bob)) ** 2, 3)  # fidelity with psi

# 3. BB84: one photon. Basis 0 = Z basis, basis 1 = X basis (via H)
def measure(bit, send_basis, read_basis):
    q = np.array([1 - bit, bit], dtype=float)     # |0> or |1>
    if send_basis: q = H @ q                      # sender encodes in X basis
    if read_basis: q = H @ q                      # reader rotates back
    return int(rng.choice(2, p=q**2 / (q**2).sum()))  # Born rule: one bit

def bb84(n=2000, eve=False):
    a_bits, a_basis = rng.integers(0, 2, n), rng.integers(0, 2, n)
    sent, basis = a_bits, a_basis
    if eve:  # intercept-resend: Eve reads in her own random basis, resends
        basis = rng.integers(0, 2, n)
        sent = [measure(*t) for t in zip(a_bits, a_basis, basis)]
    b_basis = rng.integers(0, 2, n)
    b_bits = np.array([measure(*t) for t in zip(sent, basis, b_basis)])
    keep = a_basis == b_basis                     # public sifting step
    qber = np.mean(a_bits[keep] != b_bits[keep])  # quantum bit error rate
    return int(keep.sum()), round(float(qber), 3)

if __name__ == "__main__":
    for msg in ["00", "01", "10", "11"]:
        print(f"superdense: Alice sends {msg} -> Bob reads {superdense(msg)}")
    for m in ["00", "01", "10", "11"]:
        print(f"teleport: Alice measures {m} -> fidelity {teleport(m)}")
    for eve in (False, True):
        kept, qber = bb84(eve=eve)
        print(f"BB84 eve={eve!s:5}  sifted {kept} of 2000  QBER {qber}")
