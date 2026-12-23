"""Chapter 8 · Grover Search and Amplitude Amplification, simulated in NumPy.
An exact 3-qubit state-vector Grover search, the same math Qiskit Aer runs for
a Grover circuit, then a query count comparison with classical search.
Run:  python ch08_grover_search_and_amplitude_amplification_demo.py
"""
import numpy as np

rng = np.random.default_rng(seed=8)  # fixed seed: same output every run
n = 3                         # qubits
N = 2 ** n                    # 8 possible answers: 000 ... 111
marked = 5                    # the answer we search for: 101

# 1. Start in the uniform superposition: every answer has amplitude 1/root 8
s = np.ones(N) / np.sqrt(N)

# 2. The oracle flips the sign of the marked answer's amplitude
oracle = np.eye(N)
oracle[marked, marked] = -1

# 3. Diffusion reflects every amplitude about the average: 2|s><s| - I
diffusion = 2 * np.outer(s, s) - np.eye(N)
grover = diffusion @ oracle   # one Grover iteration = one oracle query

def p_marked(k):  # probability of reading the marked answer after k steps
    state = np.linalg.matrix_power(grover, k) @ s
    return round(float(state[marked] ** 2), 3)

def shots(k, n_shots=1000):  # measure the state after k iterations
    state = np.linalg.matrix_power(grover, k) @ s
    outs = rng.choice(N, size=n_shots, p=state ** 2 / np.sum(state ** 2))
    hits = int((outs == marked).sum())
    return {"101": hits, "other": n_shots - hits}

def queries(n_items):  # classical average vs Grover's best iteration count
    grover_k = int(np.floor(np.pi / 4 * np.sqrt(n_items)))
    return n_items // 2, grover_k

if __name__ == "__main__":
    print(f"search {N} items for {marked:03b}, start p = {p_marked(0)}")
    for k in range(1, 6):
        print(f"after {k} Grover iteration(s): p(101) = {p_marked(k)}")
    print("1000 shots after 2 iterations:", shots(2))
    print(f"{'items':>17}  {'classical avg':>15}  {'Grover':>8}")
    for n_items in [8, 1_000_000, 10 ** 12]:
        c, g = queries(n_items)
        print(f"{n_items:>17,}  {c:>15,}  {g:>8,}")
