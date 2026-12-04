"""Capacidad 5 (it. 24, hipótesis H20 y resultado R15): buscar ataques de Pauli que mueven mucho el objetivo sin mover
ninguna prueba.

Un ataque de Pauli aplica, justo después de la puerta de la capa k, un producto de X, Y, Z en algunos cúbits (una
"puerta" de Pauli fija, el ataque más barato posible). Para cada una de las 4ⁿ − 1 cadenas se calcula el cambio exacto de
cada valor esperado al final del circuito, sin SDP:

    Δ⟨A⟩ = Tr[A · Φ_k(UρU† − ρ)],

con ρ el estado antes del ataque y Φ_k el resto del circuito (ruido de la capa k, puertas y ruido de las siguientes).
El mejor ataque que pasa las pruebas es una **cota inferior** del daño del atacante unitario (y del mixto); la SDP da el
valor exacto del mixto. Ventaja: cuesta 4ⁿ evaluaciones baratas, así que sirve con más cúbits que la SDP.
Si encuentra un ataque, propone la prueba de Pauli (y su ajuste de medida) que más lo delata.
"""
import itertools

import numpy as np

from .circuito import Circuito, _a_matriz
from .paulis import pauli, terminos
from .ruido import aplicar_ruido


def adelante(c: Circuito, X: np.ndarray, k: int) -> np.ndarray:
    """Φ_k(X): lleva X (justo tras la puerta de la capa k) hasta el final del circuito. Cumple
    Tr[O·Φ_k(X)] = Tr[c.heisenberg(O, k)·X]."""
    X = aplicar_ruido(X, c.p, c.n, c.ruido, t2_t1=c.t2_t1, p_dep=c.p_dep)
    for l in range(k, c.L):
        U = c.puertas[l]
        X = aplicar_ruido(U @ X @ U.conj().T, c.p, c.n, c.ruido, t2_t1=c.t2_t1, p_dep=c.p_dep)
    return X


def cadenas_pauli(n: int, max_peso: int = None):
    for t in itertools.product("IXYZ", repeat=n):
        s = "".join(t)
        w = n - s.count("I")
        if w and (max_peso is None or w <= max_peso):
            yield s


def _valor(A: np.ndarray, X: np.ndarray) -> float:
    return float(np.real(np.sum(A.T * X)))  # Tr(A X)


def buscar_ataques_pauli(c: Circuito, objetivo, pruebas, delta: float, k: int = None, max_peso: int = None,
                         cuantos: int = 5) -> dict:
    """Ataques de Pauli en la capa k (por defecto la última) que pasan todas las pruebas, ordenados por |Δ objetivo|.
    Devuelve {"k", "ataques": [{"pauli", "peso", "delta_objetivo", "max_delta_pruebas"}], "evaluados", "pasan",
    "detector": {"prueba", "ajuste", "delta"} o None}."""
    k = c.L if k is None else k
    if not 1 <= k <= c.L:
        raise ValueError(f"k debe estar entre 1 y {c.L}")
    O = _a_matriz(objetivo)
    Ms = [_a_matriz(M) for M in pruebas]
    rho = c.estado_antes_del_ataque(k)
    pasan, n_eval = [], 0
    for s in cadenas_pauli(c.n, max_peso):
        P = pauli(s)
        Dif = adelante(c, P @ rho @ P - rho, k)
        n_eval += 1
        dm = max((abs(_valor(M, Dif)) for M in Ms), default=0.0)
        if dm <= delta + 1e-12:
            pasan.append({"pauli": s, "peso": c.n - s.count("I"), "delta_objetivo": _valor(O, Dif),
                          "max_delta_pruebas": dm, "_dif": Dif})
    pasan.sort(key=lambda a: -abs(a["delta_objetivo"]))
    detector = None
    if pasan and abs(pasan[0]["delta_objetivo"]) > delta:
        excluir = set(pruebas if all(isinstance(M, str) for M in pruebas) else [])
        if isinstance(objetivo, str):
            excluir |= set(terminos(objetivo))
        Dif = pasan[0]["_dif"]
        mejor = max(((Q, _valor(pauli(Q), Dif)) for Q in cadenas_pauli(c.n) if Q not in excluir),
                    key=lambda t: abs(t[1]))
        if abs(mejor[1]) > delta:
            detector = {"prueba": mejor[0], "ajuste": mejor[0], "delta": mejor[1]}
    for a in pasan:
        a.pop("_dif")
    return {"k": k, "ataques": pasan[:cuantos], "evaluados": n_eval, "pasan": len(pasan), "detector": detector}


def informe_ataques_pauli(r: dict, delta: float) -> str:
    lin = [f"Ataques de Pauli en la capa {r['k']}: {r['evaluados']} probados, {r['pasan']} pasan todas las pruebas (δ = {delta})."]
    if not r["ataques"]:
        return "\n".join(lin)
    lin += ["", "| Pauli | Peso | Δ objetivo | máx. Δ en pruebas |", "|---|---|---|---|"]
    for a in r["ataques"]:
        lin.append(f"| {a['pauli']} | {a['peso']} | {a['delta_objetivo']:+.4f} | {a['max_delta_pruebas']:.2e} |")
    mejor = r["ataques"][0]
    if abs(mejor["delta_objetivo"]) > delta:
        lin += ["", f"**Aviso:** aplicar {mejor['pauli']} (peso {mejor['peso']}) cambia el objetivo en "
                    f"{mejor['delta_objetivo']:+.4f} sin mover ninguna prueba más de δ."]
        if r["detector"]:
            d = r["detector"]
            lin.append(f"Prueba que lo delata: `{d['prueba']}` (cambia {d['delta']:+.4f}); se mide con el ajuste "
                       f"`{d['ajuste']}` (en los cúbits con I, cualquier base).")
    return "\n".join(lin)


def blindar_contra_pauli(c: Circuito, objetivo, pruebas, delta: float, k: int = None, max_nuevas: int = 10) -> dict:
    """Añade, de una en una, la prueba que delata al mejor ataque de Pauli que pasa, hasta que ningún ataque de Pauli
    mueva el objetivo más de δ (o se llegue a max_nuevas). Un solo detector no basta en general: en el gato del exp. 015
    quitar IXIX deja IXIY, que da la misma vuelta. Ojo: blindar contra ataques de Pauli NO acota el daño del atacante
    mixto; compruébalo con la SDP (`analizar`)."""
    pruebas = list(pruebas)
    nuevas, historia = [], []
    for _ in range(max_nuevas + 1):
        r = buscar_ataques_pauli(c, objetivo, pruebas, delta, k)
        peor = abs(r["ataques"][0]["delta_objetivo"]) if r["ataques"] else 0.0
        historia.append({"pruebas_anadidas": list(nuevas), "peor_pauli": peor,
                         "ataque": r["ataques"][0]["pauli"] if r["ataques"] else None})
        if peor <= delta or r["detector"] is None or len(nuevas) == max_nuevas:
            break
        nuevas.append(r["detector"]["prueba"]); pruebas.append(r["detector"]["prueba"])
    return {"nuevas": nuevas, "historia": historia, "peor_pauli_final": historia[-1]["peor_pauli"], "pruebas": pruebas}
