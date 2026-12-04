"""
Experimento 016 (iteración 27): R9 (mitigación por reescalado) con QAOA, donde la señal honesta es grande.
Modelo: el ataque ocurre al final del QAOA ideal (estado puro ψ) y después hay L capas de ruido despolarizante (global o
local, p = 0,01 por capa y cúbit), p. ej. espera o profundidad extra. El ruido despolarizante es diagonal en Paulis: una
Pauli de peso w se multiplica por η_P = (1−p)^L (global) o (1−p)^{wL} (local). El usuario corrige cada valor dividiendo por
su η_P (mitigación por reescalado, conociendo el ruido). Las pruebas se comparan en crudo con tolerancia δ = 0,02 (fijada
por los shots), así que sobre el valor corregido equivalen a tolerancia δ/η_M. Daño sobre el objetivo corregido:
    D_corr = max |Tr[O(σ − ψ)]|  s.a.  |Tr[M(σ − ψ)]| ≤ δ/η_M,   σ alcanzable desde ψ (puro: mixto = general, R2),
que se resuelve con qguard pasando las pruebas reescaladas η_M·M. Sin ruido antes del ataque (simplificación).
Estados: óptimos de QAOA p = 1 en triángulo, camino de 4, ciclo de 4 y cuadrado con diagonal; y el gato (ciclo de 4,
p = 2). Pruebas locales y + gratis. L ∈ {0, 10, 25, 50, 100, 200}. Reanudable.
Uso: python -W ignore mitigacion.py --salida r_mitigacion.json
"""
import argparse, json, os, sys, time
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); EXP = os.path.join(AQUI, "..")
sys.path.insert(0, os.path.join(EXP, "..", "..", "qguard"))
sys.path.insert(0, os.path.join(EXP, "015_qaoa4")); sys.path.insert(0, os.path.join(EXP, "014_qaoa"))
import qaoa4, qaoa
from qguard.circuito import Circuito
from qguard.dano import dano_maximo
from qguard.paulis import observable, pauli, pruebas_locales
from qguard.recomendar import correlaciones_gratis

A4 = json.load(open(os.path.join(EXP, "015_qaoa4", "r_qaoa4.json")))["angulos"]
A3 = json.load(open(os.path.join(EXP, "014_qaoa", "r_qaoa.json")))["angulos"]
ESTADOS = {
    "triangulo_p1": (lambda: Circuito(qaoa.capas_qaoa(np.array(A3["1"]["angulos"]))), "ZZI+IZZ+ZIZ", 3),
    "camino4_p1": (lambda: Circuito(qaoa4.capas_qaoa("camino4", np.array(A4["camino4_p1"]["angulos"]))), qaoa4.objetivo("camino4"), 4),
    "ciclo4_p1": (lambda: Circuito(qaoa4.capas_qaoa("ciclo4", np.array(A4["ciclo4_p1"]["angulos"]))), qaoa4.objetivo("ciclo4"), 4),
    "cuadrado_diag_p1": (lambda: Circuito(qaoa4.capas_qaoa("cuadrado_diag", np.array(A4["cuadrado_diag_p1"]["angulos"]))), qaoa4.objetivo("cuadrado_diag"), 4),
    "gato_ciclo4_p2": (lambda: Circuito(qaoa4.capas_qaoa("ciclo4", np.array(A4["ciclo4_p2"]["angulos"]))), qaoa4.objetivo("ciclo4"), 4),
}
P, DELTA = 0.01, 0.02
peso = lambda s: len(s) - s.count("I")


def eta(s, L, ruido):
    return (1 - P) ** L if ruido == "global" else (1 - P) ** (peso(s) * L)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--Ls", type=int, nargs="+", default=[0, 10, 25, 50, 100, 200])
    ap.add_argument("--salida", required=True)
    a = ap.parse_args()
    datos = json.load(open(a.salida)) if os.path.exists(a.salida) else {"filas": []}
    hechos = {(f["estado"], f["ruido"], f["pruebas"], f["L"]) for f in datos["filas"]}
    for nombre, (hacer, obj, n) in ESTADOS.items():
        psi = hacer().estado_ideal_final()
        O = observable(obj)
        honesto = float(np.real(np.trace(O @ psi)))
        PR = {"locales": pruebas_locales(n), "gratis": pruebas_locales(n) + correlaciones_gratis(n, obj)}
        for ruido in ("global", "local"):
            for npr, pr in PR.items():
                for L in a.Ls:
                    if (nombre, ruido, npr, L) in hechos:
                        continue
                    t = time.time()
                    r = dano_maximo(psi, O, [eta(m, L, ruido) * pauli(m) for m in pr], DELTA, "mixto")
                    f = {"estado": nombre, "ruido": ruido, "pruebas": npr, "L": L, "D_corr": r.valor, "honesto": honesto,
                         "eta_objetivo": eta(obj.split("+")[0], L, ruido), "seg": time.time() - t}
                    datos["filas"].append(f); print(json.dumps(f), flush=True)
                    json.dump(datos, open(a.salida, "w"), indent=1)
