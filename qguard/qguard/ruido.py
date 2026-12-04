"""Modelos de ruido por capa para n cúbits (mismos que el experimento 001, generalizados a n).

- "global": despolarizante global N(A) = (1-p) A + p Tr(A) I/d (autoadjunto).
- "local": despolarizante de intensidad p en cada cúbit (autoadjunto).
- "amortiguamiento": amortiguamiento de amplitud (T1) de parámetro p en cada cúbit (no unital).
- "t1t2": relajación T1 + desfase T2 realistas en cada cúbit: amortiguamiento de parámetro γ = p seguido de desfase
  puro (Z con probabilidad q) tal que la coherencia total decae como exp(−t/T2). Con a = t/T1 = −ln(1 − p) y
  r = T2/T1 (0 < r ≤ 2): q = (1 − exp(−a·(1/r − 1/2)))/2. r = 2 es amortiguamiento puro. Valores típicos de
  procesadores IBM Heron: r ≈ 0,6–1,1 (BIBLIOGRAFIA, it. 16); ibm_torino 0,81 (it. 31; ver hardware.py). El desfase es unital; el amortiguamiento no.
  Opcional p_dep: error despolarizante local de puerta (unital) aplicado después (it. 17).
- "ninguno": identidad.
"""
import numpy as np

from .paulis import X, Y, Z, pauli_en

MODELOS = ("global", "local", "amortiguamiento", "t1t2", "ninguno")


def prob_desfase(p: float, t2_t1: float) -> float:
    """Probabilidad q del canal de desfase (Z con prob. q) que, junto a un amortiguamiento γ = p, da T2/T1 = t2_t1."""
    if not 0 < t2_t1 <= 2:
        raise ValueError("T2/T1 debe estar en (0, 2] (físicamente T2 ≤ 2·T1)")
    a = -np.log(1 - p)
    return float((1 - np.exp(-a * (1 / t2_t1 - 0.5))) / 2)


def aplicar_ruido(A: np.ndarray, p: float, n: int, modelo: str, adjunto: bool = False,
                  t2_t1: float = 1.0, p_dep: float = 0.0) -> np.ndarray:
    """Aplica una capa de ruido a A (o su adjunto, para la imagen de Heisenberg)."""
    d = 2 ** n
    if modelo == "ninguno" or p == 0:
        return A
    if modelo == "global":
        return (1 - p) * A + p * np.trace(A) * np.eye(d) / d
    if modelo == "local":
        for q in range(n):
            Ps = [pauli_en(P, q, n) for P in (X, Y, Z)]
            A = (1 - p) * A + (p / 4) * (A + sum(P @ A @ P for P in Ps))
        return A
    if modelo == "amortiguamiento":
        K0 = np.array([[1, 0], [0, np.sqrt(1 - p)]], dtype=complex)
        K1 = np.array([[0, np.sqrt(p)], [0, 0]], dtype=complex)
        for q in range(n):
            Ks = [pauli_en(K, q, n) for K in (K0, K1)]
            if adjunto:
                A = sum(K.conj().T @ A @ K for K in Ks)
            else:
                A = sum(K @ A @ K.conj().T for K in Ks)
        return A
    if modelo == "t1t2":
        # canal = despolarizante local (error de puerta, p_dep) ∘ desfase ∘ amortiguamiento; los dos primeros son
        # autoadjuntos, así que el adjunto es amortiguamiento† ∘ desfase ∘ despolarizante.
        q = prob_desfase(p, t2_t1)
        if adjunto:
            A = aplicar_ruido(A, p_dep, n, "local")
            A = aplicar_ruido(A, q, n, "_desfase")
            return aplicar_ruido(A, p, n, "amortiguamiento", adjunto=True)
        A = aplicar_ruido(A, p, n, "amortiguamiento")
        A = aplicar_ruido(A, q, n, "_desfase")
        return aplicar_ruido(A, p_dep, n, "local")
    if modelo == "_desfase":
        for qb in range(n):
            Zq = pauli_en(Z, qb, n)
            A = (1 - p) * A + p * Zq @ A @ Zq
        return A
    raise ValueError(f"modelo de ruido desconocido: {modelo!r} (opciones: {MODELOS})")
