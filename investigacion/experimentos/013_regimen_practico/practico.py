"""
Experimento 013 (iteración 19): régimen práctico con ruido de un IBM Heron por capa: γ = 4·10⁻⁴ (T1), T2/T1 = 0,7 y
error de puerta p_dep = 5γ = 0,002 (ruido t1t2), frente a un despolarizante local de intensidad parecida (p = 0,0024) y
sin ruido. n = 3, ladrillo, L ∈ {10, 50, 200}, k ∈ {1, L/2, L}, 5 circuitos, δ = 0,02, objetivo ZZZ.
Dos conjuntos de pruebas: locales (9) y locales + correlaciones gratis de peso 2 (mismos 3 ajustes de medida).
Reanudable. Uso: python -W ignore practico.py --ruido t1t2 --salida r_t1t2.json
"""
import argparse, json, os, sys, time
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "..", "qguard"))
from qguard.circuito import circuito_ladrillo, dano_en_capa
from qguard.paulis import pruebas_locales
from qguard.recomendar import correlaciones_gratis

RUIDOS = {"t1t2": dict(ruido="t1t2", p=4e-4, t2_t1=0.7, p_dep=2e-3),
          "local": dict(ruido="local", p=2.4e-3), "ninguno": dict(ruido="ninguno", p=0.0)}
# It. 33: valores de Heron con fuente (it. 31, qguard/hardware.py): T1 = 160 µs, T2/T1 = 0,81; capa de 68 ns con p_dep
# 0,0023 (ejemplo de IBM) o de 136 ns con p_dep 0,0051 (mediana de ibm_torino), el caso más ruidoso. Salida h_*.json.
from qguard.hardware import parametros
RUIDOS["heron68"] = dict(ruido="t1t2", **parametros(160, 130, 68, 0.0023))
RUIDOS["heron136"] = dict(ruido="t1t2", **parametros(160, 130, 136, 0.0051))
ap = argparse.ArgumentParser()
ap.add_argument("--ruido", choices=list(RUIDOS), required=True)
ap.add_argument("--Ls", type=int, nargs="+", default=[10, 50, 200])
ap.add_argument("--semillas", type=int, nargs="+", default=[1, 2, 3, 4, 5])
ap.add_argument("--salida", required=True)
a = ap.parse_args()
P = {"locales": pruebas_locales(3), "gratis": pruebas_locales(3) + correlaciones_gratis(3, "ZZZ")}
filas = json.load(open(a.salida))["filas"] if os.path.exists(a.salida) else []
hechos = {(f["L"], f["semilla"], f["k"], f["pruebas"]) for f in filas}
for L in a.Ls:
    for s in a.semillas:
        sem = 9000 + 10 * L + s
        c = circuito_ladrillo(3, L, sem, **RUIDOS[a.ruido])
        for k in (1, L // 2, L):
            for nombre, pr in P.items():
                if (L, sem, k, nombre) in hechos:
                    continue
                t = time.time()
                r = dano_en_capa(c, k, "ZZZ", pr, 0.02, "general" if k == 1 else "mixto")
                f = {"ruido": a.ruido, "L": L, "semilla": sem, "k": k, "pruebas": nombre, "n_pruebas": len(pr),
                     "D": r.valor, "incidencias": len(r.incidencias), "seg": time.time() - t}
                filas.append(f); print(json.dumps(f), flush=True)
                json.dump({"filas": filas, "pruebas": P}, open(a.salida, "w"), indent=1)
