"""Resumen del exp. 013: D medio por ruido, L, capa (primera / mitad / última) y pruebas; reducción por correlaciones gratis;
diferencia entre capas y entre ruidos frente a la diferencia entre conjuntos de pruebas."""
import glob, json, os
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
filas = [x for g in glob.glob(os.path.join(AQUI, "r_*.json")) for x in json.load(open(g))["filas"]]
D = {(f["ruido"], f["L"], f["semilla"], f["k"], f["pruebas"]): f["D"] for f in filas}
res = {}
print("ruido L | pruebas locales: D(1) / D(L/2) / D(L) | + gratis: D(1) / D(L/2) / D(L) | reducción del peor daño")
for ruido in ("ninguno", "local", "t1t2"):
    for L in (10, 50, 200):
        sems = sorted({k[2] for k in D if k[:2] == (ruido, L)})
        ks = (1, L // 2, L)
        m = {p: [np.mean([D[(ruido, L, s, k, p)] for s in sems]) for k in ks] for p in ("locales", "gratis")}
        peor = {p: [max(D[(ruido, L, s, k, p)] for k in ks) for s in sems] for p in ("locales", "gratis")}
        red = np.mean([1 - g / l for l, g in zip(peor["locales"], peor["gratis"])])
        res[f"{ruido}_{L}"] = {"locales": m["locales"], "gratis": m["gratis"], "reduccion_peor": float(red)}
        print(f"{ruido:8} {L:3} | " + " / ".join(f"{v:.3f}" for v in m["locales"]) + " | " +
              " / ".join(f"{v:.3f}" for v in m["gratis"]) + f" | {100*red:.0f} %")
# variación relativa por capa (máx/mín de las 3 capas) y por ruido (t1t2 frente a ninguno), con pruebas locales
vc = [max(D[(r, L, s, k, "locales")] for k in (1, L // 2, L)) / min(D[(r, L, s, k, "locales")] for k in (1, L // 2, L))
      for (r, L, s, k, p) in D if p == "locales" and k == L and r != "ninguno"]
vr = [D[("t1t2", L, s, k, "locales")] / D[("ninguno", L, s, k, "locales")] for (r, L, s, k, p) in D
      if r == "ninguno" and p == "locales"]
vp = [D[(r, L, s, k, "gratis")] / D[(r, L, s, k, "locales")] for (r, L, s, k, p) in D if p == "locales"]
print(f"capa: máx/mín entre capas {min(vc):.2f}–{max(vc):.2f}; ruido t1t2/ninguno {min(vr):.2f}–{max(vr):.2f}; "
      f"pruebas gratis/locales {min(vp):.2f}–{max(vp):.2f}")
res["variacion"] = {"capa": [min(vc), max(vc)], "ruido_t1t2_vs_ninguno": [min(vr), max(vr)], "pruebas": [min(vp), max(vp)]}
json.dump(res, open(os.path.join(AQUI, "resumen.json"), "w"), indent=1)
