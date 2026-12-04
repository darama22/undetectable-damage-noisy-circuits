"""Evaluación honesta de la capacidad basada en el Lema 3 (iteración 13).
(a) Ajuste: cociente daño real / cota en los datos del exp. 008 (ruido local, n = 3).
(b) Utilidad: profundidad mínima L para garantizar D ≤ 0,1 según n y p (¿es realista para un circuito actual?)."""
import glob, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, ".."))
from qguard.recomendar import cota_lema3_sin_simular, profundidad_minima

filas = []
for f in glob.glob(os.path.join(AQUI, "..", "..", "investigacion", "experimentos", "008_profundidad", "r_*_local.json")):
    filas += json.load(open(f))["filas"]
res = {"ajuste": {}, "profundidad_minima_eps_0.1": {}}
for L in (8, 16, 24):
    B = cota_lema3_sin_simular(3, L, 0.1)
    peor = max(max(r["D_mixto"] for r in filas if r["L"] == L and r["semilla"] == s)
               for s in {r["semilla"] for r in filas if r["L"] == L})
    res["ajuste"][L] = {"cota": B, "peor_dano_observado": peor, "fraccion": peor / B}
    print(f"(a) n = 3, p = 0,1, L = {L}: cota {B:.3f} ({'trivial' if B >= 2 else 'útil'}); peor daño real {peor:.4f} ({100*peor/B:.1f} % de la cota)")
print("(b) L mínima para garantizar D ≤ 0,1 con ruido despolarizante:")
for p in (0.001, 0.01, 0.05):
    fila = {n: profundidad_minima(n, p, 0.1) for n in (2, 5, 10, 20, 50)}
    res["profundidad_minima_eps_0.1"][p] = fila
    print(f"    p = {p}: " + ", ".join(f"n = {n}: L ≥ {L}" for n, L in fila.items()))
json.dump(res, open(os.path.join(AQUI, "lema3.json"), "w"), indent=1)
