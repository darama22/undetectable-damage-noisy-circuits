"""Evaluación honesta de la cota del Lema 4 en qguard (it. 22): ¿se viola alguna vez y cuánto de floja es?
24 circuitos en ladrillo de 3 cúbits (L = 6; ruido ninguno / t1t2 de Heron ×10 / local), objetivos con términos de peso 2
de la misma letra (al azar, coeficientes ±1 o ±0,5), pruebas locales + correlaciones gratis. Se compara con la SDP
(canal general en k = 1, mixto y general en k = L/2 y L) y con la cota sin pruebas del Lema 2. Reanudable.
Uso: python -W ignore evaluacion/evaluar_lema4.py"""
import json, os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, ".."))
from qguard.circuito import circuito_ladrillo, dano_en_capa
from qguard.paulis import pruebas_locales
from qguard.recomendar import correlaciones_gratis, cota_lema4, cota_sin_pruebas

RUIDOS = {"ninguno": dict(ruido="ninguno"), "t1t2": dict(ruido="t1t2", p=4e-3, t2_t1=0.7, p_dep=2e-2),
          "local": dict(ruido="local", p=0.02)}
SAL = os.path.join(AQUI, "lema4.json")
filas = json.load(open(SAL)) if os.path.exists(SAL) else []
hechos = {(f["sem"], f["ruido"]) for f in filas}
pares = ["XXI", "YYI", "ZZI", "IXX", "IYY", "IZZ", "XIX", "YIY", "ZIZ"]
for sem in range(1, 9):
    rng = np.random.default_rng(500 + sem)
    ts = rng.choice(pares, size=rng.integers(1, 4), replace=False)
    obj = "+".join(f"{rng.choice([1, -1, 0.5, -0.5])}*{t}" for t in ts).replace("+-", "-")
    for ruido, kw in RUIDOS.items():
        if (sem, ruido) in hechos:
            continue
        c = circuito_ladrillo(3, 6, 22000 + sem, **kw)
        pr = pruebas_locales(3) + correlaciones_gratis(3, obj)
        l4 = cota_lema4(c, obj, pr, 0.02)
        D = {}
        for k, at in ((1, "general"), (3, "mixto"), (3, "general"), (6, "mixto"), (6, "general")):
            D[f"{k}_{at}"] = dano_en_capa(c, k, obj, pr, 0.02, at).valor
        l2 = max(cota_sin_pruebas(c, obj, k, "general") for k in (1, 3, 6))
        f = {"sem": sem, "ruido": ruido, "objetivo": obj, "cota4": l4["cota"], "cubiertos": l4["cubiertos"],
             "D": D, "peor_D": max(D.values()), "cota2": l2}
        filas.append(f); print(json.dumps(f), flush=True)
        json.dump(filas, open(SAL, "w"), indent=1)
nc = [f for f in filas if f["cota4"] is None]
print(f"sin términos cubiertos (sus compañeras forman parte del objetivo): {len(nc)}/{len(filas)}")
filas = [f for f in filas if f["cota4"] is not None]
v = sum(f["peor_D"] > f["cota4"] + 1e-5 for f in filas)
r = [f["peor_D"] / f["cota4"] for f in filas]
mej = [f["cota4"] / f["cota2"] for f in filas]
print(f"violaciones {v}/{len(filas)}; D/cota4: {min(r):.2f}–{max(r):.2f} (mediana {np.median(r):.2f}); "
      f"cota4/cota2: {min(mej):.2f}–{max(mej):.2f} (mediana {np.median(mej):.2f})")
for ruido in RUIDOS:
    g = [f for f in filas if f["ruido"] == ruido]
    print(f"  {ruido}: D/cota4 mediana {np.median([f['peor_D']/f['cota4'] for f in g]):.2f}; "
          f"cota4 mediana {np.median([f['cota4'] for f in g]):.3f}; peor D mediana {np.median([f['peor_D'] for f in g]):.3f}")
