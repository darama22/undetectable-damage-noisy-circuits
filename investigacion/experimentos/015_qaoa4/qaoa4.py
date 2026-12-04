"""
Experimento 015 (iteración 23): H19 — ¿la defensa gratis en QAOA depende de la simetría del estado honesto?
QAOA MaxCut con 4 cúbits en tres grafos: ciclo de 4 (simétrico), camino de 4 nodos y cuadrado con una diagonal (menos
simétricos). p = 1 y 2, ángulos óptimos sin ruido (20 arranques BFGS). Capas: H⊗4; por ronda, una capa RZZ por arista y
una mezcladora RX⊗4. Objetivo: C = Σ_aristas ZZ. Pruebas: locales (12) y + correlaciones gratis de qguard (todas las de
peso 2 de los ajustes todo-X, todo-Y, todo-Z salvo los términos del objetivo: XX, YY de todas las parejas y ZZ de las
parejas que no son aristas). Ruido de Heron y sin ruido; ataque en k = 1, L/2, L (atacante: ver comentario en el bucle). Se guarda ⟨SWAP⟩ honesto por arista y
la cota del Lema 4. Reanudable. Uso: python -W ignore qaoa4.py --salida r_qaoa4.json
"""
import argparse, json, os, sys, time
import numpy as np
from scipy.optimize import minimize
from scipy.linalg import expm
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "..", "qguard"))
from qguard.circuito import Circuito, dano_en_capa
from qguard.paulis import pauli, pruebas_locales, observable
from qguard.recomendar import correlaciones_gratis, cota_lema4

N = 4
GRAFOS = {"ciclo4": [(0, 1), (1, 2), (2, 3), (0, 3)],
          "camino4": [(0, 1), (1, 2), (2, 3)],
          "cuadrado_diag": [(0, 1), (1, 2), (2, 3), (0, 3), (0, 2)]}
RUIDOS = {"heron": dict(ruido="t1t2", p=4e-4, t2_t1=0.7, p_dep=2e-3), "ninguno": dict(ruido="ninguno", p=0.0)}


def cadena(par, letra="Z"):
    s = ["I"] * N
    for q in par:
        s[q] = letra
    return "".join(s)


def objetivo(g):
    return "+".join(cadena(e) for e in GRAFOS[g])


def capas_qaoa(g, ang):
    p = len(ang) // 2
    H1 = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
    H = H1
    for _ in range(N - 1):
        H = np.kron(H, H1)
    XS = sum(pauli(cadena((q,), "X")) for q in range(N))
    capas = [H]
    for r in range(p):
        capas += [expm(-1j * ang[r] * pauli(cadena(e))) for e in GRAFOS[g]]
        capas.append(expm(-1j * ang[p + r] * XS))
    return capas


def coste_ideal(g, ang):
    v = np.zeros(2 ** N, complex); v[0] = 1
    for U in capas_qaoa(g, ang):
        v = U @ v
    return float(np.real(v.conj() @ observable(objetivo(g)) @ v))


def angulos_optimos(g, p, semilla=0):
    rng = np.random.default_rng(semilla)
    mejor = None
    for _ in range(20):
        r = minimize(lambda x: coste_ideal(g, x), rng.uniform(0, np.pi, 2 * p), method="BFGS")
        if mejor is None or r.fun < mejor.fun:
            mejor = r
    return mejor.x, float(mejor.fun)


def honesto(c, P):
    rho = c.estado_antes_del_ataque(c.L)
    O = observable(P)
    return float(np.real(np.trace(c.heisenberg(O, c.L) @ rho)))


PRUEBAS = lambda g: {"locales": pruebas_locales(N), "gratis": pruebas_locales(N) + correlaciones_gratis(N, objetivo(g))}

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--grafos", nargs="+", default=list(GRAFOS))
    ap.add_argument("--ps", type=int, nargs="+", default=[1, 2])
    ap.add_argument("--ruidos", nargs="+", default=list(RUIDOS))
    ap.add_argument("--salida", required=True)
    a = ap.parse_args()
    datos = json.load(open(a.salida)) if os.path.exists(a.salida) else {"filas": [], "angulos": {}, "info": {}}
    hechos = {(f["grafo"], f["p"], f["ruido"], f["k"], f["pruebas"]) for f in datos["filas"]}
    guardar = lambda: json.dump(datos, open(a.salida, "w"), indent=1)
    for g in a.grafos:
        for p in a.ps:
            clave = f"{g}_p{p}"
            if clave not in datos["angulos"]:
                x, f = angulos_optimos(g, p)
                datos["angulos"][clave] = {"angulos": x.tolist(), "coste_ideal": f}; guardar()
            ang = np.array(datos["angulos"][clave]["angulos"])
            for ruido in a.ruidos:
                c = Circuito(capas_qaoa(g, ang), **RUIDOS[ruido])
                ci = f"{clave}_{ruido}"
                if ci not in datos["info"]:
                    pr = PRUEBAS(g)["gratis"]
                    l4 = cota_lema4(c, objetivo(g), pr, 0.02)
                    swap = {cadena(e): (1 + sum(honesto(c, cadena(e, l)) for l in "XYZ")) / 2 for e in GRAFOS[g]}
                    datos["info"][ci] = {"L": c.L, "honesto": l4["honesto"], "swap": swap, "cota4": l4["cota"],
                                         "rango": [float(v) for v in np.linalg.eigvalsh(observable(objetivo(g)))[[0, -1]]]}
                    guardar()
                for k in sorted({1, c.L // 2, c.L}):
                    for np_, pr in PRUEBAS(g).items():
                        if (g, p, ruido, k, np_) in hechos:
                            continue
                        t = time.time()
                        # Estado puro (k = 1 o sin ruido): mixto = general, exacto (R2). Estado mezcla con 4 cúbits: la SDP
                        # mixta tarda ≥ 20 s y su respaldo minutos; se usa el canal general (cota superior, < 1 s) y la
                        # diferencia se mide aparte en romper.py.
                        puro = ruido == "ninguno" or k == 1
                        at = "mixto" if puro else "general"
                        r = dano_en_capa(c, k, objetivo(g), pr, 0.02, at)
                        f = {"grafo": g, "p": p, "ruido": ruido, "L": c.L, "k": k, "pruebas": np_, "D": r.valor, "atacante": at,
                             "incidencias": len(r.incidencias), "seg": time.time() - t}
                        datos["filas"].append(f); print(json.dumps(f), flush=True); guardar()
