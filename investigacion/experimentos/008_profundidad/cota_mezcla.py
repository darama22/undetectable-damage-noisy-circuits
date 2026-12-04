"""Comprueba la cota D_mu(k) <= amp(O_k)·||ρ_k − I/d||_1 (el ataque mixto-unitario deja fijo I/d) en todas las filas
del exp. 008, y muestra cómo se comportan sus dos factores en k = 1 y k = L."""
import glob, json, os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "..", "qguard"))
from qguard.circuito import circuito_ladrillo, circuito_aleatorio
from qguard.paulis import pauli
filas = []
for f in glob.glob(os.path.join(AQUI, "r_*.json")):
    filas += json.load(open(f))["filas"]
viol, holgura, fact = 0, [], {}
for r in filas:
    gen = circuito_ladrillo if r["tipo"] == "ladrillo" else circuito_aleatorio
    c = gen(r["n"], r["L"], r["semilla"], r["ruido"], r["p"])
    Ok = c.heisenberg(pauli("Z" * r["n"]), r["k"]); ev = np.linalg.eigvalsh(Ok)
    rho = c.estado_antes_del_ataque(r["k"]); d = rho.shape[0]
    dist = np.abs(np.linalg.eigvalsh(rho - np.eye(d) / d)).sum()
    B = (ev[-1] - ev[0]) * dist
    if r["D_mixto"] > B + 1e-6:
        viol += 1
    holgura.append(r["D_mixto"] / B)
    if r["semilla"] % 100 == 1 and r["k"] in (1, r["L"]):
        fact[(r["tipo"], r["ruido"], r["L"], r["k"])] = (ev[-1] - ev[0], dist)
print(f"violaciones: {viol} de {len(filas)}; D/cota entre {min(holgura):.3f} y {max(holgura):.3f}")
print("tipo ruido L k | amp(O_k) | ||ρ_k − I/d||_1   (circuito de semilla ...01)")
for key in sorted(fact):
    print(*key, "|", f"{fact[key][0]:.4f} | {fact[key][1]:.4f}")
