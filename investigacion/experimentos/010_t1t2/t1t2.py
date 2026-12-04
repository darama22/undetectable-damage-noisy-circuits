"""
Experimento 010 (iteración 16): ¿sobrevive R8 (con amortiguamiento el daño de la última capa no se apaga) cuando se
añade el desfase realista (T2 < 2T1)? Ruido t1t2 de qguard con γ = 0,1 por capa y T2/T1 = r.
n = 3, circuitos en ladrillo (mismas semillas que el exp. 008), L ∈ {8, 16, 24}, k ∈ {1, L}, 5 circuitos.
Reanudable. Uso: python -W ignore t1t2.py --r 0.7 --salida r_0.7.json
"""
import argparse, json, os, sys, time
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "..", "qguard"))
from qguard.circuito import circuito_ladrillo, dano_en_capa
from qguard.paulis import pruebas_locales

ap = argparse.ArgumentParser()
ap.add_argument("--r", type=float, required=True)
ap.add_argument("--Ls", type=int, nargs="+", default=[8, 16, 24])
ap.add_argument("--semillas", type=int, nargs="+", default=[1, 2, 3, 4, 5])
ap.add_argument("--salida", required=True)
a = ap.parse_args()
filas = json.load(open(a.salida))["filas"] if os.path.exists(a.salida) else []
hechos = {(f["L"], f["semilla"], f["k"]) for f in filas}
for L in a.Ls:
    for s in a.semillas:
        sem = 1000 * L + 300 + s
        c = circuito_ladrillo(3, L, sem, ruido="t1t2", p=0.1, t2_t1=a.r)
        for k in (1, L):
            if (L, sem, k) in hechos:
                continue
            t = time.time()
            r = dano_en_capa(c, k, "ZZZ", pruebas_locales(3), 0.02, "general" if k == 1 else "mixto")
            rho = c.estado_antes_del_ataque(k); d = rho.shape[0]
            f = {"r": a.r, "L": L, "semilla": sem, "k": k, "D_mixto": r.valor,
                 "dist_I": float(np.abs(np.linalg.eigvalsh(rho - np.eye(d) / d)).sum()), "seg": time.time() - t}
            filas.append(f); print(json.dumps(f), flush=True)
            json.dump({"filas": filas}, open(a.salida, "w"), indent=1)
