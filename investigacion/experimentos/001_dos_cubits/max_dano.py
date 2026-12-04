"""
Máximo daño indetectable de una puerta maliciosa en un circuito cuántico ruidoso.
Caso de 2 cúbits.

Modelo
------
- Estado inicial |00>.
- L capas. Cada capa: puerta de 2 cúbits U_l (Haar, semilla fija) y después ruido
  despolarizante local de intensidad p en cada cúbit.
- El atacante actúa justo después de U_k (antes del ruido de esa capa).
- El usuario comprueba los 6 valores esperados locales <X1>,<Y1>,<Z1>,<X2>,<Y2>,<Z2> y
  acepta si ninguno se desvía más de delta del valor honesto.
- Daño: |cambio en <Z1 Z2>|.

Observación clave
-----------------
Si rho_k es el estado justo antes del ataque y Phi_k el resto del circuito (lineal),
el resultado solo depende de sigma = V rho_k V^dagger. Pasando los observables a imagen
de Heisenberg, O_k = Phi_k^dagger(O), el problema queda

    D(k) = max_sigma |Tr(ZZ_k (sigma - rho_k))|
           s.a.     |Tr(P_k (sigma - rho_k))| <= delta   para las 6 Paulis locales.

Tres atacantes:
  * unitario      : sigma en la órbita unitaria de rho_k       -> optimización local (cota inferior)
  * mixto-unitario: sigma mayorizado por rho_k (sigma < rho_k) -> SDP, valor EXACTO
  * canal general : sigma cualquier estado                     -> SDP, cota superior
Siempre se cumple: unitario <= mixto-unitario <= canal general.
"""
import argparse
import json

import cvxpy as cp
import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize

I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)

LOCALES = [np.kron(P, I2) for P in (X, Y, Z)] + [np.kron(I2, P) for P in (X, Y, Z)]
ZZ = np.kron(Z, Z)
BASE = [np.kron(A, B) for A in (I2, X, Y, Z) for B in (I2, X, Y, Z)][1:]  # 15 generadores
PAULIS_Q = [[np.kron(P, I2) for P in (X, Y, Z)], [np.kron(I2, P) for P in (X, Y, Z)]]


def haar_unitaria(n, rng):
    zr = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) / np.sqrt(2)
    q, r = np.linalg.qr(zr)
    return q * (np.diag(r) / np.abs(np.diag(r)))


MODELO = "local"


def _kraus_amort(g):
    K0 = np.array([[1, 0], [0, np.sqrt(1 - g)]], dtype=complex)
    K1 = np.array([[0, np.sqrt(g)], [0, 0]], dtype=complex)
    return [[np.kron(K, I2) for K in (K0, K1)], [np.kron(I2, K) for K in (K0, K1)]]


def ruido(A, p, adj=False):
    """Ruido de una capa. adj=True aplica el canal adjunto (imagen de Heisenberg)."""
    if MODELO == "local":  # despolarizante local, autoadjunto
        for paulis in PAULIS_Q:
            A = (1 - p) * A + (p / 4) * (A + sum(P @ A @ P for P in paulis))
        return A
    if MODELO == "global":  # despolarizante global de 2 cúbits (también autoadjunto)
        return (1 - p) * A + p * np.trace(A) * np.eye(4) / 4
    if MODELO == "amortiguamiento":  # T1 en cada cúbit, no unital
        for Ks in _kraus_amort(p):
            A = sum((K.conj().T @ A @ K) if adj else (K @ A @ K.conj().T) for K in Ks)
        return A
    raise ValueError(MODELO)


def estado_antes(puertas, p, k):
    rho = np.zeros((4, 4), dtype=complex)
    rho[0, 0] = 1
    for l in range(k):
        U = puertas[l]
        rho = U @ rho @ U.conj().T
        if l < k - 1:
            rho = ruido(rho, p)
    return rho


def heisenberg(O, puertas, p, k):
    """Phi_k^dagger(O): resto del circuito tras el ataque en la capa k."""
    for l in range(len(puertas) - 1, k - 1, -1):
        O = ruido(O, p, adj=True)
        U = puertas[l]
        O = U.conj().T @ O @ U
    return ruido(O, p, adj=True)  # ruido de la propia capa k


def sdp(rho, obj, cons, delta, mayorizar):
    ref_o = np.trace(obj @ rho).real
    ref_c = [np.trace(C @ rho).real for C in cons]
    mejor = 0.0
    for signo in (1, -1):
        s = cp.Variable((4, 4), hermitian=True)
        r = [s >> 0, cp.real(cp.trace(s)) == 1]
        for C, c0 in zip(cons, ref_c):
            r.append(cp.abs(cp.real(cp.trace(C @ s)) - c0) <= delta)
        if mayorizar:
            ev = np.sort(np.linalg.eigvalsh(rho))[::-1]
            for m in range(1, 4):
                r.append(cp.lambda_sum_largest(s, m) <= ev[:m].sum() + 1e-9)
        prob = cp.Problem(cp.Maximize(signo * (cp.real(cp.trace(obj @ s)) - ref_o)), r)
        prob.solve(solver=cp.CLARABEL)
        mejor = max(mejor, prob.value)
    return mejor


def unitario(rho, obj, cons, delta, reinicios, rng):
    ref_o = np.trace(obj @ rho).real
    ref_c = np.array([np.trace(C @ rho).real for C in cons])

    def ev(t):
        V = expm(1j * sum(a * B for a, B in zip(t, BASE)))
        s = V @ rho @ V.conj().T
        return (np.array([np.trace(C @ s).real for C in cons]) - ref_c,
                np.trace(obj @ s).real - ref_o)

    mejor = 0.0
    for signo in (1, -1):
        for i in range(reinicios):
            x0 = rng.normal(scale=0.3 if i % 2 == 0 else 1.5, size=15)
            res = minimize(lambda t: -signo * ev(t)[1], x0, method="SLSQP",
                           constraints=[{"type": "ineq", "fun": lambda t: delta - np.abs(ev(t)[0])}],
                           options={"maxiter": 400, "ftol": 1e-11})
            c, o = ev(res.x)
            if np.max(np.abs(c)) <= delta + 1e-6:
                mejor = max(mejor, abs(o))
    return mejor


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--L", type=int, default=12)
    ap.add_argument("--ps", type=float, nargs="+", default=[0.0, 0.01, 0.03, 0.05, 0.1])
    ap.add_argument("--delta", type=float, default=0.02)
    ap.add_argument("--semillas", type=int, nargs="+", default=[7])
    ap.add_argument("--reinicios", type=int, default=8)
    ap.add_argument("--sin_unitario", action="store_true")
    ap.add_argument("--ruido", default="local", choices=["local", "global", "amortiguamiento"])
    ap.add_argument("--salida", default="resultados.json")
    a = ap.parse_args()
    global MODELO
    MODELO = a.ruido

    out = {"L": a.L, "delta": a.delta, "ruido": a.ruido, "datos": []}
    for semilla in a.semillas:
        rng = np.random.default_rng(semilla)
        puertas = [haar_unitaria(4, rng) for _ in range(a.L)]
        for p in a.ps:
            for k in range(1, a.L + 1):
                rho = estado_antes(puertas, p, k)
                obj = heisenberg(ZZ, puertas, p, k)
                cons = [heisenberg(P, puertas, p, k) for P in LOCALES]
                fila = {"semilla": semilla, "p": p, "k": k,
                        "general": sdp(rho, obj, cons, a.delta, False),
                        "mixto": sdp(rho, obj, cons, a.delta, True)}
                if not a.sin_unitario:
                    fila["unitario"] = unitario(rho, obj, cons, a.delta, a.reinicios, rng)
                out["datos"].append(fila)
                print(" ".join(f"{c}={v:.4f}" if isinstance(v, float) else f"{c}={v}"
                               for c, v in fila.items()), flush=True)
    with open(a.salida, "w") as f:
        json.dump(out, f, indent=2)


if __name__ == "__main__":
    main()
