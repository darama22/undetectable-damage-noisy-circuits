"""It. 33: R13 con valores de Heron con fuente (h_heron68.json, h_heron136.json) frente al Heron de la it. 19 (r_t1t2.json).
Mismos circuitos (semillas), capas y pruebas. Resumen: D medio por capa, reducción del peor daño con correlaciones gratis,
variación entre capas, cambio frente a la it. 19; y comprobaciones: D ≤ cota del Lema 2, gratis ≤ locales."""
import json, os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "..", "qguard"))
from qguard.circuito import circuito_ladrillo
from qguard.hardware import parametros
from qguard.recomendar import cota_sin_pruebas
RU = {"t1t2": dict(ruido="t1t2", p=4e-4, t2_t1=0.7, p_dep=2e-3),
      "heron68": dict(ruido="t1t2", **parametros(160, 130, 68, 0.0023)),
      "heron136": dict(ruido="t1t2", **parametros(160, 130, 136, 0.0051))}
ARCH = {"t1t2": "r_t1t2.json", "heron68": "h_heron68.json", "heron136": "h_heron136.json"}
D = {}; F = {}
for r, a in ARCH.items():
    for f in json.load(open(os.path.join(AQUI, a)))["filas"]:
        D[(r, f["L"], f["semilla"], f["k"], f["pruebas"])] = f["D"]; F[(r, f["L"], f["semilla"], f["k"], f["pruebas"])] = f
res = {}
print("ruido     L  | locales D(1)/D(L/2)/D(L) | gratis D(1)/D(L/2)/D(L) | reducción peor | capa máx/mín | peor vs it.19")
for r in RU:
    for L in (10, 50, 200):
        sems = sorted({k[2] for k in D if k[:2] == (r, L)}); ks = (1, L // 2, L)
        m = {p: [np.mean([D[(r, L, s, k, p)] for s in sems]) for k in ks] for p in ("locales", "gratis")}
        peor = {p: [max(D[(r, L, s, k, p)] for k in ks) for s in sems] for p in ("locales", "gratis")}
        red = np.mean([1 - g / l for l, g in zip(peor["locales"], peor["gratis"])])
        capa = [max(D[(r, L, s, k, "locales")] for k in ks) / min(D[(r, L, s, k, "locales")] for k in ks) for s in sems]
        base = [max(D[("t1t2", L, s, k, "locales")] for k in ks) for s in sems]
        cambio = np.mean([a / b - 1 for a, b in zip(peor["locales"], base)])
        res[f"{r}_{L}"] = {"locales": m["locales"], "gratis": m["gratis"], "reduccion_peor": float(red),
                           "capa_max_min": [min(capa), max(capa)], "cambio_vs_it19": float(cambio)}
        print(f"{r:8} {L:4} | " + " / ".join(f"{v:.3f}" for v in m["locales"]) + " | " + " / ".join(f"{v:.3f}" for v in m["gratis"])
              + f" | {100*red:5.1f} % | {min(capa):.2f}–{max(capa):.2f} | {100*cambio:+.1f} %")
v1 = v2 = 0; cache = {}
for (r, L, s, k, p), f in F.items():
    if r == "t1t2":
        continue
    if (r, L, s) not in cache:
        cache[(r, L, s)] = circuito_ladrillo(3, L, s, **RU[r])
    v1 += f["D"] > cota_sin_pruebas(cache[(r, L, s)], "ZZZ", k, "general" if k == 1 else "mixto") + 1e-5
    if p == "gratis":
        v2 += f["D"] > D[(r, L, s, k, "locales")] + 1e-5
n = sum(1 for k in F if k[0] != "t1t2")
inc = sum(1 for k, f in F.items() if k[0] != "t1t2" and f["incidencias"])
print(f"comprobaciones: D > cota Lema 2 en {v1}/{n}; gratis > locales en {v2}/{n//2}; filas con incidencias del solucionador: {inc}")
json.dump(res, open(os.path.join(AQUI, "resumen_heron.json"), "w"), indent=1)
