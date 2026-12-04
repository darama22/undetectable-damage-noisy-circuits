"""
Experimento 011 (iteración 17): H16. Ruido mixto realista por capa = amortiguamiento γ + desfase (T2/T1 = 0,7) +
despolarizante local de puerta p_dep. γ = 0,02 y p_dep/γ = c. n = 3, ladrillo, ataque en la última capa (k = L),
L ∈ {25, 50, 100, 200}, 5 circuitos. Mide D(L) y ‖ρ_L − I/d‖₁. Reanudable.
Uso: python -W ignore mixto.py --c 5 --salida r_c5.json
"""
import argparse, json, os, sys, time
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "..", "qguard"))
from qguard.circuito import circuito_ladrillo, dano_en_capa
from qguard.paulis import pruebas_locales

ap = argparse.ArgumentParser()
ap.add_argument("--c", type=float, required=True)
ap.add_argument("--gamma", type=float, default=0.02)
ap.add_argument("--Ls", type=int, nargs="+", default=[25, 50, 100, 200])
ap.add_argument("--semillas", type=int, nargs="+", default=[1, 2, 3, 4, 5])
ap.add_argument("--salida", required=True)
a = ap.parse_args()
filas = json.load(open(a.salida))["filas"] if os.path.exists(a.salida) else []
hechos = {(f["L"], f["semilla"]) for f in filas}
for L in a.Ls:
    for s in a.semillas:
        sem = 7000 + 10 * s
        if (L, sem) in hechos:
            continue
        c = circuito_ladrillo(3, L, sem, ruido="t1t2", p=a.gamma, t2_t1=0.7, p_dep=a.c * a.gamma)
        t = time.time()
        r = dano_en_capa(c, L, "ZZZ", pruebas_locales(3), 0.02, "mixto")
        rho = c.estado_antes_del_ataque(L); d = rho.shape[0]
        f = {"c": a.c, "gamma": a.gamma, "p_dep": a.c * a.gamma, "L": L, "semilla": sem, "D_L": r.valor,
             "dist_I": float(np.abs(np.linalg.eigvalsh(rho - np.eye(d) / d)).sum()), "seg": time.time() - t}
        filas.append(f); print(json.dumps(f), flush=True)
        json.dump({"filas": filas}, open(a.salida, "w"), indent=1)
