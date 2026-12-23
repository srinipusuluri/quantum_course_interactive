"""Chapter 11 · Quantum Hardware, Software and the Cloud: a tiny transpiler.
Counts gates and depth, rewrites H into a chip's native rotations, and routes
CNOTs on a chip whose qubits sit in a line. Qiskit's transpile() does all of
this for real devices, with far smarter layout and routing.
Run:  python ch11_quantum_hardware_software_and_the_cloud_demo.py
"""
import numpy as np

def rz(t): return np.diag([np.exp(-0.5j * t), np.exp(0.5j * t)])
def rx(t): return np.array([[np.cos(t / 2), -1j * np.sin(t / 2)],
                            [-1j * np.sin(t / 2), np.cos(t / 2)]])
H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)

def same_up_to_phase(a, b):  # a global phase never changes measurements
    return bool(np.isclose(abs(np.vdot(a.ravel(), b.ravel())), a.shape[0]))

# 1. Depth = number of layers, when gates on different qubits run together
def depth(circuit):
    level = {}
    for gate in circuit:
        layer = 1 + max(level.get(q, 0) for q in gate[1:])
        for q in gate[1:]:
            level[q] = layer
    return max(level.values())

def counts(circuit):
    cx = sum(g[0] == "cx" for g in circuit)
    return f"{len(circuit):>2} gates, {cx:>2} CNOTs, depth {depth(circuit):>2}"

# 2. Native gates: this chip only knows rz, rx and cx, so H is rewritten
def to_native(circuit):
    out = []
    for g in circuit:
        out += [("rz", g[1]), ("rx", g[1]), ("rz", g[1])] if g[0] == "h" else [g]
    return out

# 3. Routing: on a line 0-1-2-3 a CNOT needs neighbours, so SWAP them closer
def route_on_line(circuit):
    where, out = {q: q for q in range(4)}, []     # logical -> physical qubit
    for g in circuit:
        if g[0] == "cx":
            a, b = g[1], g[2]
            while abs(where[a] - where[b]) > 1:   # move a one step toward b
                step = 1 if where[b] > where[a] else -1
                other = next(q for q in where if where[q] == where[a] + step)
                pa, po = where[a], where[other]
                out += [("cx", pa, po), ("cx", po, pa), ("cx", pa, po)]  # SWAP
                where[a], where[other] = where[other], where[a]
            out.append(("cx", where[a], where[b]))
        else:
            out.append((g[0], where[g[1]]))
    return out

if __name__ == "__main__":
    print("H = RZ RX RZ (pi/2 each), up to phase:",
          same_up_to_phase(H, rz(np.pi / 2) @ rx(np.pi / 2) @ rz(np.pi / 2)))
    ghz = [("h", 0), ("cx", 0, 1), ("cx", 0, 2), ("cx", 0, 3)]
    chain = [("h", 0), ("cx", 0, 1), ("cx", 1, 2), ("cx", 2, 3)]  # same state
    for name, circ in [("GHZ fan", ghz), ("GHZ chain", chain)]:
        native = to_native(circ)
        print(f"{name:<9} logical      : {counts(circ)}")
        print(f"{name:<9} all-to-all   : {counts(native)}")
        print(f"{name:<9} line 0-1-2-3 : {counts(route_on_line(native))}")
