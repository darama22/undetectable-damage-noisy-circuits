"""Resumen del exp. 007: D(L)/D(1) por n, ruido y p, comparado con el exp. 004 (Haar), y capa más vulnerable."""
import glob, json, os
from collections import defaultdict
AQUI = os.path.dirname(os.path.abspath(__file__))

def cargar(patron):
    filas = []
    for f in glob.glob(os.path.join(AQUI, patron)):
        filas += json.load(open(f))["filas"]
    return filas

def cocientes(filas, L=8):
    D = {(f["n"], f["ruido"], f["p"], f["semilla"], f["k"]): f["D_mixto"] for f in filas}
    out = defaultdict(dict)
    for (n, r, p, s, k), v in D.items():
        if k == L and (n, r, p, s, 1) in D:
            out[(n, r, p)][s] = (v / D[(n, r, p, s, 1)], D[(n, r, p, s, 1)], v)
    return out

lad = cocientes(cargar("r_*.json"))
haar = cocientes(cargar("../004_escalado/r_*.json"))
res = {}
print("n ruido p | ladrillo D(8)/D(1) por circuito (media) | Haar exp. 004 (media) | D(1)->D(8) ladrillo")
for key in sorted(lad):
    v = lad[key]; m = sum(x[0] for x in v.values()) / len(v)
    h = haar.get(key); mh = sum(x[0] for x in h.values()) / len(h) if h else None
    print(key, " / ".join(f"{x[0]:.2f}" for x in v.values()), f"({m:.2f})", "|", f"{mh:.2f}" if mh else "-", "|",
          " ".join(f"{x[1]:.3f}->{x[2]:.3f}" for x in v.values()))
    res[str(key)] = {"cocientes": {str(s): x[0] for s, x in v.items()}, "media": m, "media_haar": mh}
# comparación emparejada amortiguamiento vs local (mismo circuito y p)
gana = tot = 0
for (n, r, p), v in lad.items():
    if r != "amortiguamiento" or (n, "local", p) not in lad:
        continue
    for s, x in v.items():
        if s in lad[(n, "local", p)]:
            tot += 1; gana += x[0] > lad[(n, "local", p)][s][0]
print(f"emparejado: amortiguamiento > local en {gana}/{tot}")
# capa peor (n = 2, 3, todas las capas)
peor = defaultdict(list)
for f in cargar("r_n23_*.json"):
    peor[(f["n"], f["ruido"], f["p"], f["semilla"])].append((f["D_mixto"], f["k"]))
for key in sorted(peor):
    if len(peor[key]) == 8:
        print("capa peor", key, max(peor[key])[1])
res["emparejado"] = [gana, tot]
json.dump(res, open(os.path.join(AQUI, "resumen.json"), "w"), indent=1)
