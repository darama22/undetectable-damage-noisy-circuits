"""Observables de Pauli a partir de cadenas como "ZZ", "XIZ" (cúbit 1 a la izquierda)."""
from functools import reduce

import numpy as np

I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)
_MAPA = {"I": I2, "X": X, "Y": Y, "Z": Z}


def pauli(cadena: str) -> np.ndarray:
    """Matriz de la cadena de Pauli, p. ej. pauli("ZZ") = Z ⊗ Z."""
    cadena = cadena.strip().upper()
    if not cadena or any(c not in _MAPA for c in cadena):
        raise ValueError(f"cadena de Pauli no válida: {cadena!r}")
    return reduce(np.kron, [_MAPA[c] for c in cadena])


def pruebas_locales(n: int) -> list[str]:
    """Las 3n pruebas locales X, Y, Z de cada cúbit (modelo de usuario del proyecto)."""
    out = []
    for q in range(n):
        for P in "XYZ":
            out.append("I" * q + P + "I" * (n - q - 1))
    return out


def pauli_en(P: np.ndarray, q: int, n: int) -> np.ndarray:
    """P actuando sobre el cúbit q (0-indexado) de n."""
    return reduce(np.kron, [P if j == q else I2 for j in range(n)])


def terminos(cadena: str) -> dict:
    """Descompone un observable escrito como suma de Paulis, p. ej. "ZZI+IZZ-0.5*ZIZ", en {cadena: coeficiente}.
    Una cadena sola ("ZZ") da {"ZZ": 1.0}."""
    s = cadena.replace(" ", "").upper()
    if not s:
        raise ValueError("observable vacío")
    out, trozos, actual = {}, [], ""
    for i, ch in enumerate(s):
        if ch in "+-" and i > 0 and s[i - 1] not in "E*":
            trozos.append(actual); actual = ch
        else:
            actual += ch
    trozos.append(actual)
    n = None
    for t in trozos:
        signo = -1.0 if t.startswith("-") else 1.0
        t = t.lstrip("+-")
        coef, _, P = t.rpartition("*")
        c = signo * (float(coef) if coef else 1.0)
        pauli(P)  # valida
        if n is not None and len(P) != n:
            raise ValueError("todas las cadenas deben tener el mismo número de cúbits")
        n = len(P)
        out[P] = out.get(P, 0.0) + c
    return out


def observable(cadena: str) -> np.ndarray:
    """Matriz de un observable escrito como suma de Paulis (ver `terminos`)."""
    return sum(c * pauli(P) for P, c in terminos(cadena).items())
