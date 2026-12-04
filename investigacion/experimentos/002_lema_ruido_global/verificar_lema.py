"""
Experimento 002: comprobación numérica del Lema 1 (ruido despolarizante global).

Lema 1 (ver investigacion/demostraciones/lema1_ruido_global.md):
con ruido despolarizante global de intensidad p en cada una de las L capas y un atacante
mixto-unitario (o unitario) que actúa tras la puerta de la capa k,

    D(k) = eta^L * D0(delta / eta^L),     eta = 1 - p,

donde D0(eps) es el daño máximo SIN ruido, evaluado sobre el estado ideal final psi_L,
con tolerancia eps. En particular D(k) no depende de k.

Pruebas que hace este script:
  A. Contrasta la fórmula con los 400 valores "mixto" de barrido_global.json (experimento 001).
  B. Prueba independiente con n = 3 cúbits (d = 8), otros circuitos, otras p y delta, y otro
     observable: calcula D(k) directamente con la SDP de mayorización y lo compara con la fórmula.
  C. Control negativo: con ruido despolarizante LOCAL la fórmula NO debe cumplirse
     (si se cumpliera, la prueba no estaría distinguiendo nada).
  D. Atacante unitario (no convexo) en 2 cúbits: D(k) debe ser también constante en k.

Uso:  python verificar_lema.py --salida resultados.json
"""
import argparse
import importlib.util
import json
import os
import time
from functools import reduce

import cvxpy as cp
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
RUTA_001 = os.path.join(AQUI, "..", "001_dos_cubits")

# Reutiliza el código del experimento 001 sin modificarlo.
_spec = importlib.util.spec_from_file_location("max_dano", os.path.join(RUTA_001, "max_dano.py"))
md = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(md)

I2, X, Y, Z = md.I2, md.X, md.Y, md.Z


def kron_lista(ms):
    return reduce(np.kron, ms)


def pauli_en(P, q, n):
    return kron_lista([P if j == q else I2 for j in range(n)])


def locales(n):
    return [pauli_en(P, q, n) for q in range(n) for P in (X, Y, Z)]


def sdp_d(psi, obj, cons, eps, mayorizar_rho=None):
    """max |Tr(obj (s - psi))| s.a. |Tr(C (s - psi))| <= eps, s estado.
    Si mayorizar_rho se da, además s mayorizado por ese rho (y psi es ese rho)."""
    d = psi.shape[0]
    ref_o = np.trace(obj @ psi).real
    ref_c = [np.trace(C @ psi).real for C in cons]
    mejor = 0.0
    for signo in (1, -1):
        s = cp.Variable((d, d), hermitian=True)
        r = [s >> 0, cp.real(cp.trace(s)) == 1]
        for C, c0 in zip(cons, ref_c):
            r.append(cp.abs(cp.real(cp.trace(C @ s)) - c0) <= eps)
        if mayorizar_rho is not None:
            ev = np.sort(np.linalg.eigvalsh(mayorizar_rho))[::-1]
            for m in range(1, d):
                r.append(cp.lambda_sum_largest(s, m) <= ev[:m].sum() + 1e-9)
        prob = cp.Problem(cp.Maximize(signo * (cp.real(cp.trace(obj @ s)) - ref_o)), r)
        mejor = max(mejor, resolver(prob))
    return mejor


INCIDENCIAS = []  # registro de casos en que CLARABEL falla o avisa de inexactitud


def resolver(prob):
    """CLARABEL; si falla o devuelve 'optimal_inaccurate', se repite con SCS de alta precisión."""
    try:
        prob.solve(solver=cp.CLARABEL)
        if prob.status == cp.OPTIMAL:
            return prob.value
        estado = prob.status
    except cp.error.SolverError:
        estado = "fallo"
    prob.solve(solver=cp.SCS, eps=1e-9, max_iters=200000)
    INCIDENCIAS.append({"clarabel": estado, "scs": prob.status, "valor_scs": prob.value})
    return prob.value


def formula(puertas, p, L, delta, obj, cons):
    """eta^L * D0(delta/eta^L) sobre el estado ideal final."""
    d = puertas[0].shape[0]
    v = np.zeros(d, dtype=complex)
    v[0] = 1
    for U in puertas:
        v = U @ v
    psi = np.outer(v, v.conj())
    eta_L = (1 - p) ** L
    return eta_L * sdp_d(psi, obj, cons, delta / eta_L)


# ---------- simulación directa con n cúbits y ruido global o local ----------
def ruido_n(A, p, n, modelo):
    d = 2 ** n
    if modelo == "global":
        return (1 - p) * A + p * np.trace(A) * np.eye(d) / d
    if modelo == "local":
        for q in range(n):
            Ps = [pauli_en(P, q, n) for P in (X, Y, Z)]
            A = (1 - p) * A + (p / 4) * (A + sum(P @ A @ P for P in Ps))
        return A
    raise ValueError(modelo)


def directo(puertas, p, k, n, modelo, obj, cons, delta):
    """D(k) del atacante mixto-unitario por SDP (mismo modelo que max_dano.py)."""
    d = 2 ** n
    rho = np.zeros((d, d), dtype=complex)
    rho[0, 0] = 1
    for l in range(k):
        rho = puertas[l] @ rho @ puertas[l].conj().T
        if l < k - 1:
            rho = ruido_n(rho, p, n, modelo)

    def heis(O):
        for l in range(len(puertas) - 1, k - 1, -1):
            O = ruido_n(O, p, n, modelo)  # ambos ruidos son autoadjuntos
            O = puertas[l].conj().T @ O @ puertas[l]
        return ruido_n(O, p, n, modelo)

    return sdp_d(rho, heis(obj), [heis(C) for C in cons], delta, mayorizar_rho=rho)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--salida", default=os.path.join(AQUI, "resultados.json"))
    ap.add_argument("--n3_L", type=int, default=6)
    ap.add_argument("--n3_semillas", type=int, nargs="+", default=[11, 12])
    ap.add_argument("--n3_ps", type=float, nargs="+", default=[0.05, 0.2])
    ap.add_argument("--n3_deltas", type=float, nargs="+", default=[0.01, 0.05])
    ap.add_argument("--unit_L", type=int, default=8)
    ap.add_argument("--unit_reinicios", type=int, default=10)
    a = ap.parse_args()
    out = {}

    # ---------------- A: datos del experimento 001 ----------------
    t0 = time.time()
    datos = json.load(open(os.path.join(RUTA_001, "barrido_global.json")))
    L, delta = datos["L"], datos["delta"]
    md.MODELO = "global"
    obj2, cons2 = md.ZZ, md.LOCALES
    errores = []
    filasA = []
    for semilla in sorted(set(x["semilla"] for x in datos["datos"])):
        rng = np.random.default_rng(semilla)
        puertas = [md.haar_unitaria(4, rng) for _ in range(L)]  # mismo orden que max_dano.py
        for p in sorted(set(x["p"] for x in datos["datos"])):
            f = formula(puertas, p, L, delta, obj2, cons2)
            vals = [x["mixto"] for x in datos["datos"] if x["semilla"] == semilla and x["p"] == p]
            err = max(abs(v - f) for v in vals)
            errores.append(err)
            filasA.append({"semilla": semilla, "p": p, "formula": f,
                           "min_k": min(vals), "max_k": max(vals), "err_max": err})
            print(f"A semilla={semilla} p={p}: formula={f:.6f}  datos en [{min(vals):.6f},{max(vals):.6f}]  err={err:.2e}")
    out["A_barrido_001"] = {"filas": filasA, "err_max_global": max(errores), "seg": time.time() - t0}
    print(f"A: error máximo |formula - datos| = {max(errores):.2e}  ({time.time()-t0:.1f}s)\n")

    # ---------------- B y C: 3 cúbits, global vs local ----------------
    n = 3
    obj3 = kron_lista([Z, Z, Z])
    cons3 = locales(n)
    for modelo, clave in (("global", "B_3cubits_global"), ("local", "C_3cubits_local_control")):
        t0 = time.time()
        filas = []
        for semilla in a.n3_semillas:
            rng = np.random.default_rng(semilla)
            puertas = [md.haar_unitaria(8, rng) for _ in range(a.n3_L)]
            for p in a.n3_ps:
                for dl in a.n3_deltas:
                    f = formula(puertas, p, a.n3_L, dl, obj3, cons3)
                    Ds = [directo(puertas, p, k, n, modelo, obj3, cons3, dl) for k in range(1, a.n3_L + 1)]
                    err = max(abs(v - f) for v in Ds)
                    filas.append({"semilla": semilla, "p": p, "delta": dl, "formula_global": f,
                                  "D_k": Ds, "err_max": err,
                                  "max_sobre_min": max(Ds) / min(Ds) if min(Ds) > 0 else None})
                    print(f"{clave[0]} {modelo} s={semilla} p={p} delta={dl}: formula={f:.5f} "
                          f"D(k)={np.round(Ds, 5).tolist()} err={err:.2e}")
        out[clave] = {"n": n, "L": a.n3_L, "observable": "Z1Z2Z3", "pruebas": "X,Y,Z locales",
                      "filas": filas, "err_max": max(x["err_max"] for x in filas), "seg": time.time() - t0}
        print(f"{clave}: error máximo = {out[clave]['err_max']:.2e} ({time.time()-t0:.1f}s)\n")

    # ---------------- D: atacante unitario, 2 cúbits ----------------
    t0 = time.time()
    md.MODELO = "global"
    rng = np.random.default_rng(1)
    puertas = [md.haar_unitaria(4, rng) for _ in range(a.unit_L)]
    filasD = []
    for p in (0.05, 0.1):
        res = {}
        for k in (1, a.unit_L // 2, a.unit_L):
            rho = md.estado_antes(puertas, p, k)
            obj = md.heisenberg(md.ZZ, puertas, p, k)
            cons = [md.heisenberg(P, puertas, p, k) for P in md.LOCALES]
            res[k] = md.unitario(rho, obj, cons, delta, a.unit_reinicios, np.random.default_rng(100 + k))
        mix = formula(puertas, p, a.unit_L, delta, md.ZZ, md.LOCALES)
        filasD.append({"p": p, "unitario_por_k": res, "mixto_formula": mix})
        print(f"D p={p}: unitario por k = {res}, mixto (fórmula) = {mix:.5f}")
    out["D_unitario_2cubits"] = {"L": a.unit_L, "filas": filasD, "seg": time.time() - t0}

    out["incidencias_solver"] = INCIDENCIAS
    print(f"incidencias del solucionador: {len(INCIDENCIAS)}")
    with open(a.salida, "w") as fh:
        json.dump(out, fh, indent=2, default=float)
    print("guardado en", a.salida)


if __name__ == "__main__":
    main()
