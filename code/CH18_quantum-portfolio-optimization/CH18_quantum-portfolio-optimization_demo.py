"""Chapter 18 · Quantum Portfolio Optimization. Pick 3 of 6 assets as a QUBO.
The market data is SYNTHETIC (made-up returns, volatilities, correlations).
Brute force and a greedy rule are the classical baselines; QAOA (depth p=1)
is simulated exactly in NumPy, a stand-in for Qiskit Finance on a real device.
Run:  python ch18_quantum_portfolio_optimization_demo.py
"""
import itertools
from functools import reduce
import numpy as np

rng = np.random.default_rng(seed=18)  # fixed seed: same output every run

# 1. Synthetic market: yearly expected return and volatility per asset
NAMES = ["BANK", "TECH", "ENER", "HLTH", "UTIL", "GOLD"]
MU = np.array([0.09, 0.14, 0.11, 0.07, 0.05, 0.04])
VOL = np.array([0.20, 0.30, 0.26, 0.16, 0.12, 0.15])
CORR = np.full((6, 6), 0.3)                      # assets move a bit together
for i, j, c in [(0, 1, 0.6), (1, 2, 0.4), (2, 4, 0.5), (3, 4, 0.4)]:
    CORR[i, j] = CORR[j, i] = c
CORR[5, :5] = CORR[:5, 5] = 0.0                  # gold: a diversifier
np.fill_diagonal(CORR, 1.0)
COV = np.outer(VOL, VOL) * CORR                  # covariance matrix

# 2. QUBO: risk minus return, plus a penalty unless exactly K assets are picked
K, RISK, PENALTY = 3, 0.5, 0.3
ALL = np.array(list(itertools.product([0, 1], repeat=6)))   # 64 portfolios
def qubo(x):
    return RISK * x @ COV @ x - MU @ x + PENALTY * (x.sum() - K) ** 2
E = np.array([qubo(x) for x in ALL])
valid = ALL.sum(axis=1) == K
best = int(np.argmin(E))                         # baseline: brute force

# 3. A cheap classical heuristic: the 3 best return-to-risk ratios
greedy = np.zeros(6, int)
greedy[np.argsort(-MU / VOL)[:K]] = 1

# 4. QAOA p=1: phase each portfolio by its energy, mix, tune two angles
X = np.array([[0, 1], [1, 0]])
def qaoa_probs(gamma, beta):
    state = np.exp(-1j * gamma * E) * np.ones(64) / 8      # H on 6 qubits
    rx = np.cos(beta) * np.eye(2) - 1j * np.sin(beta) * X
    return np.abs(reduce(np.kron, [rx] * 6) @ state) ** 2
grid = [(g, b) for g in np.linspace(0, 6, 61)
        for b in np.linspace(0, 1.57, 21)]
g, b = min(grid, key=lambda gb: qaoa_probs(*gb) @ E)   # lowest expected energy

def show(x):  # names, QUBO energy, return and risk with equal weights
    x = np.array(x)
    return (f"{' '.join(n for n, k in zip(NAMES, x) if k):15s}"
            f"energy {qubo(x):.4f} ret {MU @ x / K:.1%} risk "
            f"{np.sqrt(x @ COV @ x) / K:.1%}")

def sample(p, label):  # 1000 shots: how often valid, how often the best?
    picks = rng.choice(64, size=1000, p=p / p.sum())
    top = picks[np.argmin(E[picks])]
    print(f"{label} valid {valid[picks].mean():.1%}, best "
          f"{np.mean(picks == best):.1%}, found best: {top == best}")

if __name__ == "__main__":
    print("Synthetic market: 6 assets, pick 3, 64 possible portfolios")
    print("Brute force  ", show(ALL[best]))
    print("Greedy rule  ", show(greedy))
    sample(np.ones(64), "Random 1000 ")
    print(f"QAOA p=1      gamma {g:.2f}, beta {b:.3f}, {len(grid)} tries")
    sample(qaoa_probs(g, b), "QAOA 1000   ")
    print(f"Best invalid portfolio energy {E[~valid].min():.4f}")
