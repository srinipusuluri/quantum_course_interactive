"""Chapter 12 · Post-Quantum Cryptography and Security. A crypto inventory.
A SYNTHETIC list of systems is scanned for public-key algorithms that a large
quantum computer could break, then ranked with Mosca's rule. No real
cryptography runs here: a real inventory comes from scanners, configs and
certificate stores, and migration uses vetted, standardized libraries.
Run:  python ch12_post_quantum_cryptography_and_security_demo.py
"""
import numpy as np

# 1. Synthetic inventory: system, algorithm, x = years data must stay
#    secret (shelf life), y = years the migration will take
INVENTORY = [
    ("payments TLS",     "ECDHE",     2, 4),
    ("customer vault",   "RSA-2048", 12, 4),
    ("loan archive",     "RSA-3072", 25, 5),
    ("code signing",     "ECDSA",    10, 3),
    ("backup storage",   "AES-128",  20, 2),
    ("session tokens",   "HMAC-SHA256", 1, 1),
    ("partner VPN",      "ML-KEM-768", 8, 0),
]

# 2. Quantum risk by algorithm family (keep the rules simple and safe)
def status(alg):
    if alg.startswith(("RSA", "EC", "DH")):
        return "replace"      # Shor's algorithm breaks these
    if alg == "AES-128":
        return "use AES-256"  # Grover only weakens it: bigger key
    if alg.startswith(("ML-KEM", "ML-DSA", "SLH-DSA")):
        return "PQC ready"    # NIST FIPS 203, 204, 205
    return "ok"

# 3. Mosca's rule: at risk if x + y > z, z = years until a
#    cryptographically relevant quantum computer (unknown: try scenarios)
x = np.array([row[2] for row in INVENTORY])
y = np.array([row[3] for row in INVENTORY])
flagged = np.array([status(r[1]) == "replace" for r in INVENTORY])

def at_risk(z):
    return flagged & (x + y > z)

if __name__ == "__main__":
    print(f"{'system':16}{'algorithm':13}{'status':12}{'x+y':>4}  z=10")
    for i, (name, alg, _, _) in enumerate(INVENTORY):
        risk = "AT RISK" if at_risk(10)[i] else "-"
        print(f"{name:16}{alg:13}{status(alg):12}{x[i] + y[i]:>4}  {risk}")
    for z in (5, 10, 15, 20):
        print(f"if z = {z:2} years: {int(at_risk(z).sum())} of 7 systems at risk")
    order = np.argsort(-(x + y) * flagged, kind="stable")[:3]
    print("migrate first:", ", ".join(INVENTORY[i][0] for i in order))
