"""
Experimento 014 (iteración 21): un algoritmo real en lugar de circuitos aleatorios. QAOA para MaxCut en un triángulo
(3 cúbits), con p = 1, 2, 3 rondas y ángulos óptimos sin ruido. Capas: H⊗3; en cada ronda, una capa RZZ por arista
(3 capas) y una capa mezcladora RX⊗3: L = 1 + 4p. Objetivo: el coste C = Z0Z1 + Z1Z2 + Z0Z2 (lo que el usuario quiere
estimar, valor honesto ≈ −1 a −3, lejos de 0). Pruebas: locales (9) y locales + correlaciones gratis de los ajustes
todo-X y todo-Y (XX y YY por pareja; se excluyen las ZZ porque forman el objetivo).
Ruidos: t1t2 de Heron (γ = 4·10⁻⁴, T2/T1 = 0,7, p_dep = 0,002), el mismo ×10, y sin ruido. Ataque en todas las capas.
Control: 5 circuitos en ladrillo aleatorios con la misma L y el mismo objetivo.
Reanudable. Uso: python -W ignore qaoa.py --salida r_qaoa.json
"""
import argparse, json, os, sys, time
import numpy as np
from scipy.optimize import minimize
from scipy.linalg import expm
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "..", "qguard"))
from qguard.circuito import Circuito, circuito_ladrillo, dano_en_capa
from qguard.paulis import pauli, pruebas_locales

ARISTAS = ["ZZI", "IZZ", "ZIZ"]
C = sum(pauli(a) for a in ARISTAS)
H1 = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
HHH = np.kron(np.kron(H1, H1), H1)
XS = sum(pauli(s) for s in ("XII", "IXI", "IIX"))
RUIDOS = {"heron": dict(ruido="t1t2", p=4e-4, t2_t1=0.7, p_dep=2e-3),
          "heron_x10": dict(ruido="t1t2", p=4e-3, t2_t1=0.7, p_dep=2e-2),
          "ninguno": dict(ruido="ninguno", p=0.0)}
PRUEBAS = {"locales": pruebas_locales(3),
           "gratis": pruebas_locales(3) + [s for s in ("XXI", "IXX", "XIX", "YYI", "IYY", "YIY")]}


def capas_qaoa(ang):
    p = len(ang) // 2
    capas = [HHH]
    for r in range(p):
        g, b = ang[r], ang[p + r]
        capas += [expm(-1j * g * pauli(a)) for a in ARISTAS]
        capas.append(expm(-1j * b * XS))
    return capas


def coste_ideal(ang):
    v = np.zeros(8, complex); v[0] = 1
    for U in capas_qaoa(ang):
        v = U @ v
    return float(np.real(v.conj() @ C @ v))


def angulos_optimos(p, semilla=0):
    rng = np.random.default_rng(semilla)
    mejor = None
    for _ in range(20):
        r = minimize(coste_ideal, rng.uniform(0, np.pi, 2 * p), method="BFGS")
        if mejor is None or r.fun < mejor.fun:
            mejor = r
    return mejor.x, float(mejor.fun)


def valor_honesto(c):
    rho = c.estado_antes_del_ataque(c.L)
    return float(np.real(np.trace(c.heisenberg(C, c.L) @ rho)))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--ps", type=int, nargs="+", default=[1, 2, 3])
    ap.add_argument("--ruidos", nargs="+", default=list(RUIDOS))
    ap.add_argument("--control", type=int, nargs="+", default=[1, 2, 3, 4, 5], help="semillas del control aleatorio")
    ap.add_argument("--salida", required=True)
    a = ap.parse_args()
    datos = json.load(open(a.salida)) if os.path.exists(a.salida) else {"filas": [], "angulos": {}}
    hechos = {(f["circuito"], f["ruido"], f["k"], f["pruebas"]) for f in datos["filas"]}

    def guardar():
        json.dump(datos, open(a.salida, "w"), indent=1)

    trabajos = []
    for p in a.ps:
        if str(p) not in datos["angulos"]:
            x, f = angulos_optimos(p)
            datos["angulos"][str(p)] = {"angulos": x.tolist(), "coste_ideal": f}; guardar()
        ang = np.array(datos["angulos"][str(p)]["angulos"])
        trabajos.append((f"qaoa_p{p}", lambda kw, ang=ang: Circuito(capas_qaoa(ang), **kw)))
        if p == max(a.ps):
            for s in a.control:
                trabajos.append((f"ladrillo_L{1 + 4 * p}_s{s}",
                                 lambda kw, L=1 + 4 * p, s=s: circuito_ladrillo(3, L, 14000 + s, **kw)))
    for nombre, hacer in trabajos:
        for ruido in a.ruidos:
            c = hacer(RUIDOS[ruido])
            h = valor_honesto(c)
            for k in range(1, c.L + 1):
                for np_, pr in PRUEBAS.items():
                    if (nombre, ruido, k, np_) in hechos:
                        continue
                    t = time.time()
                    r = dano_en_capa(c, k, C, pr, 0.02, "general" if k == 1 else "mixto")
                    f = {"circuito": nombre, "ruido": ruido, "L": c.L, "k": k, "pruebas": np_, "D": r.valor,
                         "honesto": h, "incidencias": len(r.incidencias), "seg": time.time() - t}
                    datos["filas"].append(f); print(json.dumps(f), flush=True); guardar()
