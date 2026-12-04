"""Resumen del exp. 015: por grafo, p y ruido: valor honesto, ⟨SWAP⟩ medio de las aristas, peor daño con pruebas locales
y con gratis (máx. sobre k = 1, L/2, L), reducción y cota del Lema 4. ¿Predice ⟨SWAP⟩ la reducción (H19)?"""
import json, os
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(AQUI, "r_qaoa4.json")))
res = {}
print("grafo p ruido | ⟨C⟩ honesto (ideal) | SWAP medio (mín) | peor D loc | peor D gratis | reducción | cota L4")
for clave, info in D["info"].items():
    g, p, ruido = clave.rsplit("_", 2)[0], int(clave.rsplit("_", 2)[1][1:]), clave.rsplit("_", 2)[2]
    F = [f for f in D["filas"] if f["grafo"] == g and f["p"] == p and f["ruido"] == ruido]
    if len({(f["k"], f["pruebas"]) for f in F}) < 6:
        continue
    loc = max(f["D"] for f in F if f["pruebas"] == "locales"); gra = max(f["D"] for f in F if f["pruebas"] == "gratis")
    sw = list(info["swap"].values())
    ideal = D["angulos"][f"{g}_p{p}"]["coste_ideal"]
    res[clave] = dict(honesto=info["honesto"], ideal=ideal, swap_medio=float(np.mean(sw)), swap_min=float(min(sw)),
                      peor_loc=loc, peor_gra=gra, reduccion=1 - gra / loc, cota4=info["cota4"])
    print(f"{g:13} {p} {ruido:7} | {info['honesto']:+.3f} ({ideal:+.3f}) | {np.mean(sw):.3f} ({min(sw):.3f}) | {loc:.3f} | "
          f"{gra:.3f} | {100*(1-gra/loc):4.0f} % | {info['cota4']:.3f}")
x = [v["swap_medio"] for v in res.values()]; y = [v["reduccion"] for v in res.values()]
if len(x) > 2:
    print(f"correlación (Pearson) SWAP medio ↔ reducción: {np.corrcoef(x, y)[0, 1]:.2f} (n = {len(x)})")
json.dump(res, open(os.path.join(AQUI, "resumen.json"), "w"), indent=1)
