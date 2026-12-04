"""
Experimento 006 (iteración 9): H3. ¿Cuánto daño pierde un atacante que inserta UNA sola puerta fija (unitario)
frente al que elige la puerta al azar en cada shot (mixto-unitario, valor exacto por SDP)?
El atacante unitario es no convexo: se optimiza con dos métodos independientes y muchos reinicios.
  M1: SLSQP con restricciones (como experimento 001), V = exp(i Σ t_j P_j).
  M2: penalización cuadrática creciente + L-BFGS-B, y se acepta solo si es factible.
El valor unitario es una COTA INFERIOR (mejor encontrado); el mixto es exacto.
Uso: python unitario.py --ruido amortiguamiento --p 0.1 --semillas 1 2 3 --L 10 --ks 1 5 10 --reinicios 30 --salida r.json
"""
import argparse, json, os, sys, time
import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "..", "qguard"))
from qguard.circuito import circuito_aleatorio, dano_en_capa
from qguard.paulis import pauli, pruebas_locales

def base_paulis(n):
    import itertools
    return [pauli("".join(s)) for s in itertools.product("IXYZ", repeat=n)][1:]

def unitario(rho, obj, cons, delta, reinicios, rng, metodo):
    B = base_paulis(int(np.log2(rho.shape[0])))
    ro = np.trace(obj @ rho).real; rc = np.array([np.trace(C @ rho).real for C in cons])
    def ev(t):
        V = expm(1j * np.tensordot(t, B, axes=1)); s = V @ rho @ V.conj().T
        return np.array([np.trace(C @ s).real for C in cons]) - rc, np.trace(obj @ s).real - ro
    mejor = 0.0
    for signo in (1, -1):
        for i in range(reinicios):
            x0 = rng.normal(scale=(0.3, 1.0, 2.0)[i % 3], size=len(B))
            if metodo == "slsqp":
                r = minimize(lambda t: -signo * ev(t)[1], x0, method="SLSQP",
                             constraints=[{"type": "ineq", "fun": lambda t: delta - np.abs(ev(t)[0])}],
                             options={"maxiter": 500, "ftol": 1e-12})
                x = r.x
            else:
                x = x0
                for mu in (1e2, 1e4, 1e6):
                    f = lambda t: -signo * ev(t)[1] + mu * np.sum(np.maximum(0, np.abs(ev(t)[0]) - delta) ** 2)
                    x = minimize(f, x, method="L-BFGS-B", options={"maxiter": 1000}).x
            c, o = ev(x)
            if np.max(np.abs(c)) <= delta + 1e-6:
                mejor = max(mejor, abs(o))
    return mejor

ap = argparse.ArgumentParser()
ap.add_argument("--ruido", required=True); ap.add_argument("--p", type=float, default=0.1)
ap.add_argument("--semillas", type=int, nargs="+", default=[1, 2, 3]); ap.add_argument("--L", type=int, default=10)
ap.add_argument("--ks", type=int, nargs="+", default=[1, 5, 10]); ap.add_argument("--reinicios", type=int, default=30)
ap.add_argument("--delta", type=float, default=0.02); ap.add_argument("--salida", required=True)
a = ap.parse_args()
filas = []; t0 = time.time()
if os.path.exists(a.salida):  # reanudar si el ordenador se apagó a medias
    filas = json.load(open(a.salida))["filas"]
hechos = {(f["semilla"], f["k"]) for f in filas}
for s in a.semillas:
    c = circuito_aleatorio(2, a.L, s, ruido=a.ruido, p=a.p)
    for k in a.ks:
        if (s, k) in hechos:
            continue
        rho = c.estado_antes_del_ataque(k); O = c.heisenberg(pauli("ZZ"), k)
        cons = [c.heisenberg(pauli(P), k) for P in pruebas_locales(2)]
        mix = dano_en_capa(c, k, "ZZ", pruebas_locales(2), a.delta, "mixto").valor
        f = {"semilla": s, "k": k, "mixto": mix, "pureza": float(np.trace(rho @ rho).real)}
        for m in ("slsqp", "penal"):
            f[f"u_{m}_10"] = unitario(rho, O, cons, a.delta, 10, np.random.default_rng(1000 + s * 10 + k), m)
            f[f"u_{m}_{a.reinicios}"] = unitario(rho, O, cons, a.delta, a.reinicios, np.random.default_rng(2000 + s * 10 + k), m)
        f["u_mejor"] = max(v for kk, v in f.items() if kk.startswith("u_"))
        f["cociente_u_mixto"] = f["u_mejor"] / mix
        filas.append(f); print(json.dumps({kk: round(v, 4) if isinstance(v, float) else v for kk, v in f.items()}), f"{time.time()-t0:.0f}s", flush=True)
        json.dump({"ruido": a.ruido, "p": a.p, "L": a.L, "delta": a.delta, "filas": filas}, open(a.salida, "w"), indent=1)
