"""Resumen del exp. 010: D(1), D(L), D(L)/D(1) y ‖ρ_L − I/d‖₁ medios por T2/T1 y L; referencia: ruido local del exp. 008."""
import glob, json, os
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
filas = []
for f in glob.glob(os.path.join(AQUI, "r_*.json")):
    filas += json.load(open(f))["filas"]
D = {(f["r"], f["L"], f["semilla"], f["k"]): f for f in filas}
loc = {}
for f in json.load(open(os.path.join(AQUI, "..", "008_profundidad", "r_ladrillo_local.json")))["filas"]:
    loc[(f["L"], f["semilla"], f["k"])] = f["D_mixto"]
res = {}
print("T2/T1 L | D(1) medio | D(L) medio [mín–máx] | D(L)/D(1) medio | ‖ρ_L − I/d‖₁ medio")
for r in sorted({k[0] for k in D}):
    for L in (8, 16, 24):
        s = sorted({k[2] for k in D if k[:2] == (r, L)})
        d1 = [D[(r, L, x, 1)]["D_mixto"] for x in s]; dL = [D[(r, L, x, L)]["D_mixto"] for x in s]
        di = [D[(r, L, x, L)]["dist_I"] for x in s]
        q = [b / a for a, b in zip(d1, dL)]
        res[f"{r}_{L}"] = {"D1": float(np.mean(d1)), "DL": float(np.mean(dL)), "DL_min": min(dL), "DL_max": max(dL),
                           "cociente": float(np.mean(q)), "dist_I": float(np.mean(di))}
        print(f"{r:4} {L:2} | {np.mean(d1):.4f} | {np.mean(dL):.4f} [{min(dL):.3f}–{max(dL):.3f}] | {np.mean(q):.2f} | {np.mean(di):.3f}")
for L in (8, 16, 24):
    s = sorted({k[1] for k in loc if k[0] == L})
    print(f"local(008) {L} | D(L) medio {np.mean([loc[(L, x, L)] for x in s]):.4f}")
json.dump(res, open(os.path.join(AQUI, "resumen.json"), "w"), indent=1)
