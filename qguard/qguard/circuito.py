"""Circuitos por capas y análisis del daño máximo indetectable en cada capa.

Modelo (CONTEXTO.md §4): estado inicial |0…0⟩; la capa l aplica U_l y luego ruido; el atacante actúa
justo después de U_k y antes del ruido de la capa k.
"""
import json
from dataclasses import dataclass

import numpy as np

from .dano import ResultadoDano, dano_maximo
from .paulis import observable, pauli, pruebas_locales
from .ruido import MODELOS, aplicar_ruido


@dataclass
class Circuito:
    puertas: list          # lista de matrices unitarias d×d, una por capa
    ruido: str = "ninguno"  # uno de MODELOS
    p: float = 0.0
    t2_t1: float = 1.0      # solo para ruido "t1t2": cociente T2/T1
    p_dep: float = 0.0      # solo para ruido "t1t2": error despolarizante local de puerta por capa

    def __post_init__(self):
        if not self.puertas:
            raise ValueError("el circuito necesita al menos una capa")
        d = self.puertas[0].shape[0]
        n = int(round(np.log2(d)))
        if 2 ** n != d:
            raise ValueError("la dimensión de las puertas debe ser potencia de 2")
        for U in self.puertas:
            if U.shape != (d, d) or not np.allclose(U.conj().T @ U, np.eye(d), atol=1e-8):
                raise ValueError("todas las puertas deben ser unitarias d×d")
        if self.ruido not in MODELOS:
            raise ValueError(f"ruido debe ser uno de {MODELOS}")
        if not 0 <= self.p < 1:
            raise ValueError("p debe estar en [0, 1)")
        if not 0 <= self.p_dep < 1:
            raise ValueError("p_dep debe estar en [0, 1)")
        self.n, self.d, self.L = n, d, len(self.puertas)

    # ---------- simulación ----------
    def estado_antes_del_ataque(self, k: int) -> np.ndarray:
        """ρ_k: estado justo después de U_k (k = 1..L), con el ruido de las capas 1..k-1."""
        rho = np.zeros((self.d, self.d), dtype=complex)
        rho[0, 0] = 1
        for l in range(k):
            U = self.puertas[l]
            rho = U @ rho @ U.conj().T
            if l < k - 1:
                rho = aplicar_ruido(rho, self.p, self.n, self.ruido, t2_t1=self.t2_t1, p_dep=self.p_dep)
        return rho

    def heisenberg(self, O: np.ndarray, k: int) -> np.ndarray:
        """Φ_k†(O): el resto del circuito tras un ataque en la capa k, aplicado al observable."""
        for l in range(self.L - 1, k - 1, -1):
            O = aplicar_ruido(O, self.p, self.n, self.ruido, adjunto=True, t2_t1=self.t2_t1, p_dep=self.p_dep)
            U = self.puertas[l]
            O = U.conj().T @ O @ U
        return aplicar_ruido(O, self.p, self.n, self.ruido, adjunto=True, t2_t1=self.t2_t1, p_dep=self.p_dep)

    def estado_ideal_final(self) -> np.ndarray:
        v = np.zeros(self.d, dtype=complex)
        v[0] = 1
        for U in self.puertas:
            v = U @ v
        return np.outer(v, v.conj())

    # ---------- entrada/salida ----------
    def a_json(self) -> dict:
        return {"ruido": self.ruido, "p": self.p, "t2_t1": self.t2_t1, "p_dep": self.p_dep,
                "puertas": [{"re": U.real.tolist(), "im": U.imag.tolist()} for U in self.puertas]}

    @classmethod
    def desde_json(cls, datos: dict) -> "Circuito":
        puertas = [np.array(g["re"], dtype=float) + 1j * np.array(g["im"], dtype=float)
                   for g in datos["puertas"]]
        return cls(puertas=puertas, ruido=datos.get("ruido", "ninguno"), p=float(datos.get("p", 0.0)),
                   t2_t1=float(datos.get("t2_t1", 1.0)), p_dep=float(datos.get("p_dep", 0.0)))

    @classmethod
    def cargar(cls, ruta: str) -> "Circuito":
        with open(ruta, encoding="utf-8") as fh:
            return cls.desde_json(json.load(fh))


def haar_unitaria(d: int, rng: np.random.Generator) -> np.ndarray:
    """Unitaria de Haar; mismo algoritmo y orden de llamadas que experimentos/001/max_dano.py."""
    zr = (rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))) / np.sqrt(2)
    q, r = np.linalg.qr(zr)
    return q * (np.diag(r) / np.abs(np.diag(r)))


def circuito_aleatorio(n: int, L: int, semilla: int, ruido: str = "ninguno", p: float = 0.0, t2_t1: float = 1.0,
        p_dep: float = 0.0) -> Circuito:
    rng = np.random.default_rng(semilla)
    return Circuito([haar_unitaria(2 ** n, rng) for _ in range(L)], ruido=ruido, p=p, t2_t1=t2_t1, p_dep=p_dep)


def capa_ladrillo(n: int, par: bool, rng: np.random.Generator) -> np.ndarray:
    """Una capa en ladrillo: puertas de Haar de 2 cúbits en los pares (0,1),(2,3)… (par) o (1,2),(3,4)… (impar);
    los cúbits que quedan sueltos reciben una puerta de Haar de 1 cúbit. El cúbit 0 es el de más a la izquierda
    en el producto tensorial (mismo convenio que `pauli`)."""
    bloques, q = [], 0 if par else 1
    if not par:
        bloques.append(haar_unitaria(2, rng))
    while q < n:
        if q + 1 < n:
            bloques.append(haar_unitaria(4, rng)); q += 2
        else:
            bloques.append(haar_unitaria(2, rng)); q += 1
    U = bloques[0]
    for B in bloques[1:]:
        U = np.kron(U, B)
    return U


def circuito_ladrillo(n: int, L: int, semilla: int, ruido: str = "ninguno", p: float = 0.0, t2_t1: float = 1.0,
        p_dep: float = 0.0) -> Circuito:
    """Circuito estructurado: L capas en ladrillo alternando pares e impares (más realista que una unitaria de Haar
    sobre todo el registro: solo puertas de 1 y 2 cúbits entre vecinos de una cadena)."""
    if n < 2:
        raise ValueError("el circuito en ladrillo necesita n >= 2")
    rng = np.random.default_rng(semilla)
    return Circuito([capa_ladrillo(n, l % 2 == 0, rng) for l in range(L)], ruido=ruido, p=p, t2_t1=t2_t1, p_dep=p_dep)


def _a_matriz(O):
    return observable(O) if isinstance(O, str) else np.asarray(O, dtype=complex)


def dano_en_capa(c: Circuito, k: int, objetivo, pruebas, delta: float, atacante: str = "mixto") -> ResultadoDano:
    """D(k): daño máximo indetectable si el ataque ocurre en la capa k (1..L)."""
    if not 1 <= k <= c.L:
        raise ValueError(f"k debe estar entre 1 y {c.L}")
    O = _a_matriz(objetivo)
    Ms = [_a_matriz(M) for M in pruebas]
    rho = c.estado_antes_del_ataque(k)
    return dano_maximo(rho, c.heisenberg(O, k), [c.heisenberg(M, k) for M in Ms], delta, atacante)


def dano_ruido_global(c: Circuito, objetivo, pruebas, delta: float) -> ResultadoDano:
    """Atajo exacto del Lema 1 (RESULTADOS.md, R1) para ruido despolarizante global y atacante mixto-unitario:

        D(k) = η^L · D₀(δ/η^L)  para todo k,  η = 1 − p,

    con D₀ el daño sin ruido sobre el estado ideal final. Una sola SDP en lugar de L.
    """
    if c.ruido not in ("global", "ninguno"):
        raise ValueError("el atajo del Lema 1 solo vale para ruido 'global' (o sin ruido)")
    eta_L = (1 - c.p) ** c.L if c.ruido == "global" else 1.0
    O = _a_matriz(objetivo)
    Ms = [_a_matriz(M) for M in pruebas]
    r = dano_maximo(c.estado_ideal_final(), O, Ms, delta / eta_L, atacante="general")
    # Desde un estado puro, "general" = "mixto" (R2), y la SDP sin mayorización es más estable.
    return ResultadoDano(valor=eta_L * r.valor, atacante="mixto", incidencias=r.incidencias)


def analizar(c: Circuito, objetivo="ZZ", pruebas=None, delta: float = 0.02, atacantes=("mixto",)) -> dict:
    """Análisis capa a capa (capacidad 1 de qguard). Devuelve un diccionario serializable."""
    if pruebas is None:
        pruebas = pruebas_locales(c.n)
    filas = []
    for k in range(1, c.L + 1):
        fila = {"k": k}
        for a in atacantes:
            fila[a] = dano_en_capa(c, k, objetivo, pruebas, delta, a).valor
        filas.append(fila)
    peor = max(filas, key=lambda f: f[atacantes[0]])
    return {"n": c.n, "L": c.L, "ruido": c.ruido, "p": c.p, "t2_t1": c.t2_t1, "p_dep": c.p_dep, "delta": delta,
            "objetivo": objetivo if isinstance(objetivo, str) else "matriz",
            "pruebas": [M if isinstance(M, str) else "matriz" for M in pruebas],
            "capas": filas, "capa_mas_vulnerable": peor["k"], "dano_maximo": peor[atacantes[0]]}
