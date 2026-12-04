"""
Experimento 012 (iteración 18): H17, ¿cómo escala con γ la meseta del daño de la última capa?
Ruido t1t2 con T2/T1 = 0,7 y p_dep = c·γ; γ ∈ {0,1; 0,03; 0,01; 0,003; 0,001}; L = 5/((1 + c)γ) y 10/((1 + c)γ)
(para comprobar que se ha llegado a la meseta); ataque en k = L; n = 3; 5 circuitos. Reanudable.
Uso: python -W ignore escala.py --tipo ladrillo --c 0 --salida r_ladrillo_c0.json
"""
import argparse, json, os, sys, time
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "..", "qguard"))
from qguard.circuito import circuito_aleatorio, circuito_ladrillo, dano_en_capa
from qguard.paulis import pruebas_locales

ap = argparse.ArgumentParser()
ap.add_argument("--tipo", choices=["ladrillo", "haar"], required=True)
ap.add_argument("--c", type=float, required=True)
ap.add_argument("--gammas", type=float, nargs="+", default=[0.1, 0.03, 0.01, 0.003, 0.001])
ap.add_argument("--semillas", type=int, nargs="+", default=[1, 2, 3, 4, 5])
ap.add_argument("--salida", required=True)
a = ap.parse_args()
gen = circuito_ladrillo if a.tipo == "ladrillo" else circuito_aleatorio
filas = json.load(open(a.salida))["filas"] if os.path.exists(a.salida) else []
hechos = {(f["gamma"], f["L"], f["semilla"]) for f in filas}
for g in a.gammas:
    for mult in (5, 10):
        L = int(round(mult / ((1 + a.c) * g)))
        for s in a.semillas:
            sem = 8000 + s
            if (g, L, sem) in hechos:
                continue
            c = gen(3, L, sem, ruido="t1t2", p=g, t2_t1=0.7, p_dep=a.c * g)
            t = time.time()
            r = dano_en_capa(c, L, "ZZZ", pruebas_locales(3), 0.02, "mixto")
            rho = c.estado_antes_del_ataque(L); d = rho.shape[0]
            f = {"tipo": a.tipo, "c": a.c, "gamma": g, "L": L, "mult": mult, "semilla": sem, "D_L": r.valor,
                 "dist_I": float(np.abs(np.linalg.eigvalsh(rho - np.eye(d) / d)).sum()),
                 "incidencias": len(r.incidencias), "seg": time.time() - t}
            filas.append(f); print(json.dumps(f), flush=True)
            json.dump({"filas": filas}, open(a.salida, "w"), indent=1)
