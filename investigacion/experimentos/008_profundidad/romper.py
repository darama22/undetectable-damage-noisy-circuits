"""Intento de romper el exp. 008: comparación emparejada amortiguamiento vs local (mismo circuito), y si el daño
en la última capa se mantiene o se apaga al crecer L (D(L) frente a L)."""
import glob, json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
filas = []
for f in glob.glob(os.path.join(AQUI, "r_*.json")):
    filas += json.load(open(f))["filas"]
D = {(f["tipo"], f["ruido"], f["L"], f["semilla"], f["k"]): f["D_mixto"] for f in filas}
for tipo in ("haar", "ladrillo"):
    for L in (8, 16, 24):
        sems = sorted({s for (t, r, l, s, k) in D if (t, l) == (tipo, L)})
        g = sum(D[(tipo, "amortiguamiento", L, s, L)] / D[(tipo, "amortiguamiento", L, s, 1)] >
                D[(tipo, "local", L, s, L)] / D[(tipo, "local", L, s, 1)] for s in sems)
        dl = [round(D[(tipo, "amortiguamiento", L, s, L)], 3) for s in sems]
        dll = [round(D[(tipo, "local", L, s, L)], 4) for s in sems]
        print(f"{tipo} L={L}: cociente amort > local en {g}/{len(sems)}; D(L) amort {dl}; D(L) local {dll}")
