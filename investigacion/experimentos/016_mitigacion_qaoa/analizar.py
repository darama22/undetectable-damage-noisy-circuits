"""Resumen del exp. 016: daño sobre el valor corregido frente a L; monotonía; ventaja de las pruebas gratis con L."""
import json, os
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
F = json.load(open(os.path.join(AQUI, "r_mitigacion.json")))["filas"]
res = {}; monot = 0; series = 0
for e in dict.fromkeys(f["estado"] for f in F):
    for ru in ("global", "local"):
        d = {p: sorted([(f["L"], f["D_corr"]) for f in F if f["estado"] == e and f["ruido"] == ru and f["pruebas"] == p]) for p in ("locales", "gratis")}
        h = [f["honesto"] for f in F if f["estado"] == e][0]
        for p in d:
            v = [x for _, x in d[p]]; series += 1; monot += all(b >= a - 1e-6 for a, b in zip(v, v[1:]))
        Ls = [L for L, _ in d["locales"]]
        ventaja = [1 - g / l for (_, l), (_, g) in zip(d["locales"], d["gratis"])]
        res[f"{e}|{ru}"] = {"honesto": h, "L": Ls, "locales": [x for _, x in d["locales"]], "gratis": [x for _, x in d["gratis"]], "ventaja_gratis": ventaja}
        print(f"{e:17} {ru:6} ⟨C⟩={h:+.2f} | locales: " + " ".join(f"{x:.2f}" for _, x in d["locales"]) +
              " | gratis: " + " ".join(f"{x:.2f}" for _, x in d["gratis"]) + " | ventaja gratis: " + " ".join(f"{100*v:.0f}%" for v in ventaja))
print(f"L = {Ls}; series no decrecientes: {monot}/{series}")
json.dump(res, open(os.path.join(AQUI, "resumen.json"), "w"), indent=1)
