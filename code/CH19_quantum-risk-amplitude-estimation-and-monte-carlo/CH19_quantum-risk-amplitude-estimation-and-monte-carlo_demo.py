"""Chapter 19 · Quantum Risk: Amplitude Estimation and Monte Carlo.
Classical Monte Carlo prices a call option and estimates value at risk on
SYNTHETIC data. Then the ideal, noise-free amplitude estimation (QAE) outcome
distribution is computed exactly in NumPy, a stand-in for Qiskit's estimators.
Run:  python ch19_quantum_risk_amplitude_estimation_and_monte_carlo_demo.py
"""
from math import erf, exp, log, pi, sqrt
import numpy as np

rng = np.random.default_rng(seed=19)  # fixed seed: same output every run
S0, STRIKE, RATE, VOL, T = 100.0, 110.0, 0.03, 0.25, 1.0   # synthetic stock

# 1. Exact answer from the Black-Scholes formula: our ground truth
def norm_cdf(x):
    return 0.5 * (1 + erf(x / sqrt(2)))
d1 = (log(S0 / STRIKE) + (RATE + VOL ** 2 / 2) * T) / (VOL * sqrt(T))
d2 = d1 - VOL * sqrt(T)
exact = S0 * norm_cdf(d1) - STRIKE * exp(-RATE * T) * norm_cdf(d2)
p_itm = norm_cdf(d2)            # probability the option ends in the money

# 2. Classical Monte Carlo: simulate prices, average the discounted payoff
def mc_price(n):
    z = rng.standard_normal(n)
    s_t = S0 * np.exp((RATE - VOL ** 2 / 2) * T + VOL * sqrt(T) * z)
    return exp(-RATE * T) * np.maximum(s_t - STRIKE, 0).mean()

# 3. Ideal QAE: about M oracle calls, M possible outcomes, exact odds of each
def qae_error(a, m_calls):
    phi = np.arcsin(np.sqrt(a)) / pi                # the amplitude as a phase
    y = np.arange(m_calls)
    def outcome_probs(ph):                          # phase estimation, exact
        d = (ph - y / m_calls + 0.5) % 1 - 0.5
        d = np.where(np.abs(d) < 1e-12, 1e-12, d)   # avoid 0/0, the limit is 1
        return (np.sin(pi * m_calls * d) / (m_calls * np.sin(pi * d))) ** 2
    probs = 0.5 * outcome_probs(phi) + 0.5 * outcome_probs(1 - phi)
    return float(probs @ np.abs(np.sin(pi * y / m_calls) ** 2 - a))

def mc_error(a, n):                                 # average Monte Carlo error
    return sqrt(a * (1 - a) / n) * sqrt(2 / pi)
TARGETS = np.linspace(0.05, 0.95, 91)   # average over many targets: no grid luck

# 4. Value at risk: simulate one day of a synthetic 3-asset portfolio
WEIGHTS = np.array([0.5, 0.3, 0.2]) * 1_000_000    # dollars in each asset
DAILY_COV = 1e-4 * np.array([[1.0, 0.5, 0.2], [0.5, 1.5, 0.3],
                             [0.2, 0.3, 0.6]])
pnl = rng.multivariate_normal(np.zeros(3), DAILY_COV, size=100_000) @ WEIGHTS
var_mc = -np.percentile(pnl, 5)                     # 95% one-day VaR
var_formula = 1.645 * sqrt(WEIGHTS @ DAILY_COV @ WEIGHTS)  # normal formula

if __name__ == "__main__":
    print(f"Synthetic call: S0 {S0:.0f}, strike {STRIKE:.0f}, vol {VOL:.0%}, 1 yr")
    print(f"Black-Scholes exact price  {exact:.4f}")
    for n in (100, 1_000, 10_000, 100_000):
        est = mc_price(n)
        print(f"MC {n:>7,} samples  {est:.4f}  error {abs(est - exact):.4f}")
    print(f"P(in the money) {p_itm:.4f}: a probability QAE could estimate")
    print("Samples or calls   average MC error   ideal QAE error")
    for m in (16, 64, 256, 1024):
        mc = np.mean([mc_error(a, m) for a in TARGETS])
        qae = np.mean([qae_error(a, m) for a in TARGETS])
        print(f"{m:>16,}   {mc:>16.4f}   {qae:>15.4f}")
    print(f"95% 1-day VaR on $1M: MC ${var_mc:,.0f}, "
          f"formula ${var_formula:,.0f}")
