"""Evaluación honesta de la capacidad 1 (iteración 3): coste y exactitud del atajo del Lema 1
frente al análisis capa a capa, y qué informa el análisis por capa con amortiguamiento."""
import json, os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from qguard.circuito import circuito_aleatorio, dano_ruido_global, analizar
from qguard.paulis import pruebas_locales

out = {}
for n, L, s in ((2, 20, 1), (3, 6, 11)):
    c = circuito_aleatorio(n, L, s, ruido="global", p=0.05)
    obj = "Z" * n
    t = time.time(); a = dano_ruido_global(c, obj, pruebas_locales(n), 0.02).valor; ta = time.time() - t
    t = time.time(); r = analizar(c, obj, delta=0.02); tc = time.time() - t
    err = max(abs(f["mixto"] - a) for f in r["capas"])
    out[f"global_n{n}_L{L}"] = {"atajo": a, "seg_atajo": ta, "seg_capa_a_capa": tc, "err_max": err}
    print(f"global n={n} L={L}: atajo {a:.5f} en {ta:.2f}s; capa a capa {tc:.1f}s; err {err:.1e}")
c = circuito_aleatorio(2, 20, 1, ruido="amortiguamiento", p=0.1)
r = analizar(c, "ZZ", delta=0.02, atacantes=("mixto", "general"))
v = [f["mixto"] for f in r["capas"]]
out["amortiguamiento_n2_L20_p0.1"] = {"capa_mas_vulnerable": r["capa_mas_vulnerable"], "D_max": max(v),
                                      "D_min": min(v), "capa_menos_vulnerable": v.index(min(v)) + 1}
print(out["amortiguamiento_n2_L20_p0.1"])
json.dump(out, open(os.path.join(os.path.dirname(__file__), "capacidad1.json"), "w"), indent=2)
