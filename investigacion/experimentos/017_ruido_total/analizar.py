"""Exp. 017: por L, media sobre 5 circuitos de: peor daño (capa peor de 1, L/2, L) con pruebas locales y con gratis,
reducción, señal honesta |⟨ZZZ⟩| ideal y ruidosa, η = ruidoso/ideal, daño corregido D/|η| (si |ideal| ≥ 0,05)."""
import json, os
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(AQUI, "r_barrido.json")))
D = {(f["L"], f["semilla"], f["k"], f["pruebas"]): f["D"] for f in d["filas"]}
Ls = sorted({f["L"] for f in d["filas"]}); sems = sorted({f["semilla"] for f in d["filas"]})
res = {}
print("  L  p_dep·L | peor locales | peor gratis | reducción | |señal| ideal / ruidosa | η medio | D_corr locales / gratis (n)")
for L in Ls:
    ks = (1, L // 2, L)
    pl = [max(D[(L, s, k, "locales")] for k in ks) for s in sems]
    pg = [max(D[(L, s, k, "gratis")] for k in ks) for s in sems]
    red = [1 - g / l for l, g in zip(pl, pg)]
    sen = [d["senal"][f"{L}_{s}"] for s in sems]
    eta = [x["ruidoso"] / x["ideal"] for x in sen if abs(x["ideal"]) >= 0.05]
    corr = [(l / abs(x["ruidoso"] / x["ideal"]), g / abs(x["ruidoso"] / x["ideal"])) for l, g, x in zip(pl, pg, sen)
            if abs(x["ideal"]) >= 0.05]
    res[L] = {"pdepL": 0.0051 * L, "peor_locales": float(np.mean(pl)), "peor_gratis": float(np.mean(pg)),
              "reduccion": float(np.mean(red)), "reduccion_rango": [float(min(red)), float(max(red))],
              "senal_ideal": float(np.mean([abs(x["ideal"]) for x in sen])), "senal_ruidosa": float(np.mean([abs(x["ruidoso"]) for x in sen])),
              "eta": float(np.mean(eta)) if eta else None,
              "corr_locales": float(np.mean([c[0] for c in corr])) if corr else None,
              "corr_gratis": float(np.mean([c[1] for c in corr])) if corr else None, "n_corr": len(corr)}
    r = res[L]
    print(f"{L:4d}  {r['pdepL']:.2f}  |   {r['peor_locales']:.3f}     |   {r['peor_gratis']:.3f}    | {100*r['reduccion']:5.1f} % "
          f"({100*min(red):.0f}–{100*max(red):.0f}) |   {r['senal_ideal']:.3f} / {r['senal_ruidosa']:.3f}     | {r['eta']:.3f} | "
          f"{r['corr_locales']:.2f} / {r['corr_gratis']:.2f} ({r['n_corr']})")
json.dump(res, open(os.path.join(AQUI, "resumen.json"), "w"), indent=1)
