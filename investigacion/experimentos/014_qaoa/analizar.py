"""Resumen del exp. 014: peor daño (máx. sobre capas) con pruebas locales y + gratis, daño relativo a la señal honesta,
reducción por correlaciones gratis y variación entre capas; QAOA frente al control aleatorio."""
import json, os
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
F = json.load(open(os.path.join(AQUI, "r_qaoa.json")))["filas"]
circs = sorted({f["circuito"] for f in F}); ruidos = ["ninguno", "heron", "heron_x10"]
res = {}
print("circuito ruido | honesto | peor D locales (capa) | peor D gratis (capa) | reducción | D_loc/|señal| | máx/mín capas (loc)")
for c in circs:
    for r in ruidos:
        g = [f for f in F if f["circuito"] == c and f["ruido"] == r]
        if not g: continue
        d = {p: {f["k"]: f["D"] for f in g if f["pruebas"] == p} for p in ("locales", "gratis")}
        if len(d["locales"]) != g[0]["L"] or len(d["gratis"]) != g[0]["L"]: continue
        kl = max(d["locales"], key=d["locales"].get); kg = max(d["gratis"], key=d["gratis"].get)
        h = g[0]["honesto"]; red = 1 - d["gratis"][kg] / d["locales"][kl]
        var = max(d["locales"].values()) / min(d["locales"].values())
        res[f"{c}|{r}"] = dict(L=g[0]["L"], honesto=h, peor_loc=d["locales"][kl], k_loc=kl, peor_gra=d["gratis"][kg],
                              k_gra=kg, reduccion=red, rel=d["locales"][kl] / abs(h), var_capas=var,
                              D_loc=[d["locales"][k] for k in sorted(d["locales"])],
                              D_gra=[d["gratis"][k] for k in sorted(d["gratis"])])
        print(f"{c:18} {r:9} | {h:+.3f} | {d['locales'][kl]:.3f} ({kl:2}) | {d['gratis'][kg]:.3f} ({kg:2}) | "
              f"{100*red:4.0f} % | {d['locales'][kl]/abs(h):6.2f} | {var:.2f}")
json.dump(res, open(os.path.join(AQUI, "resumen.json"), "w"), indent=1)
