"""Intento de romper el exp. 013: (1) ningún D supera la cota sin pruebas del Lema 2; (2) añadir pruebas nunca sube el
daño (gratis ≤ locales); (3) sin ruido, D no depende de la capa (control); todo con atención a las filas con incidencias."""
import glob, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "..", "qguard"))
from qguard.circuito import circuito_ladrillo
from qguard.recomendar import cota_sin_pruebas
RUIDOS = {"t1t2": dict(ruido="t1t2", p=4e-4, t2_t1=0.7, p_dep=2e-3),
          "local": dict(ruido="local", p=2.4e-3), "ninguno": dict(ruido="ninguno", p=0.0)}
filas = [x for g in glob.glob(os.path.join(AQUI, "r_*.json")) for x in json.load(open(g))["filas"]]
D = {(f["ruido"], f["L"], f["semilla"], f["k"], f["pruebas"]): f for f in filas}
v1 = v2 = 0; maxctrl = 0
cache = {}
for (r, L, s, k, p), f in D.items():
    if (r, L, s) not in cache:
        cache[(r, L, s)] = circuito_ladrillo(3, L, s, **RUIDOS[r])
    T = cota_sin_pruebas(cache[(r, L, s)], "ZZZ", k, "general" if k == 1 else "mixto")
    v1 += f["D"] > T + 1e-5
    if p == "gratis":
        v2 += f["D"] > D[(r, L, s, k, "locales")]["D"] + 1e-5
    if r == "ninguno":
        maxctrl = max(maxctrl, abs(f["D"] - D[(r, L, s, L, p)]["D"]))
inc = [f for f in filas if f["incidencias"]]
print(f"(1) D > cota Lema 2: {v1} de {len(filas)} (de ellas con incidencias: {len(inc)} filas en total)")
print(f"(2) gratis > locales: {v2} de {len(filas)//2}")
print(f"(3) sin ruido, máxima diferencia entre capas: {maxctrl:.1e}")
