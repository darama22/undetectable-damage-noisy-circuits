"""Resumen del exp. 008: D(L)/D(1), D(L/2)/D(1) y la misma razón con la cota sin pruebas T_mu, por tipo, ruido y L."""
import glob, json, os
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
filas = []
for f in glob.glob(os.path.join(AQUI, "r_*.json")):
    filas += json.load(open(f))["filas"]
D = {(f["tipo"], f["ruido"], f["L"], f["semilla"], f["k"]): f for f in filas}
res = {}
print("tipo ruido L | D(L)/D(1) por circuito | media | mediana | D(L/2)/D(1) media | T(L)/T(1) media | D(1) medio | D(L) medio | violaciones D>T")
for tipo in ("haar", "ladrillo"):
    for ruido in ("local", "amortiguamiento"):
        for L in (8, 16, 24):
            sems = sorted({s for (t, r, l, s, k) in D if (t, r, l) == (tipo, ruido, L)})
            q = [D[(tipo, ruido, L, s, L)]["D_mixto"] / D[(tipo, ruido, L, s, 1)]["D_mixto"] for s in sems]
            qm = [D[(tipo, ruido, L, s, L // 2)]["D_mixto"] / D[(tipo, ruido, L, s, 1)]["D_mixto"] for s in sems]
            qt = [D[(tipo, ruido, L, s, L)]["T_mu"] / D[(tipo, ruido, L, s, 1)]["T_mu"] for s in sems]
            d1 = np.mean([D[(tipo, ruido, L, s, 1)]["D_mixto"] for s in sems]); dL = np.mean([D[(tipo, ruido, L, s, L)]["D_mixto"] for s in sems])
            viol = sum(D[(tipo, ruido, L, s, k)]["D_mixto"] > D[(tipo, ruido, L, s, k)]["T_mu"] + 1e-5 for s in sems for k in (L // 2, L))
            print(tipo, ruido, L, "|", " ".join(f"{x:.2f}" for x in q), f"| {np.mean(q):.2f} | {np.median(q):.2f} | {np.mean(qm):.2f} | {np.mean(qt):.2f} | {d1:.3f} | {dL:.3f} | {viol}")
            res[f"{tipo}_{ruido}_{L}"] = {"cocientes": q, "media": float(np.mean(q)), "mediana": float(np.median(q)),
                                          "media_mitad": float(np.mean(qm)), "media_T": float(np.mean(qt)),
                                          "D1": float(d1), "DL": float(dL), "violaciones": int(viol)}
json.dump(res, open(os.path.join(AQUI, "resumen.json"), "w"), indent=1)
