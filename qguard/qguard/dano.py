"""Daño máximo indetectable para un estado y unos observables dados (SDP).

Base: formulación de CONTEXTO.md §4 y experimento 001; respaldo de solucionador del experimento 002.
Problema (σ = estado tras el ataque, ρ = estado justo antes):

    D = max_σ |Tr(O (σ − ρ))|   s.a.  |Tr(M_i (σ − ρ))| ≤ δ  ∀i,  σ ⪰ 0, Tr σ = 1
        + (solo atacante "mixto") σ mayorizado por ρ.

- atacante "mixto" (mezcla aleatoria de puertas): valor exacto (teorema de Uhlmann: lo alcanzable desde ρ
  son exactamente los σ mayorizados por ρ).
- atacante "general" (cualquier canal, con cúbits auxiliares): σ libre; es una cota superior para todo atacante.
Siempre: mixto ≤ general. Resultado R2 (RESULTADOS.md): si ρ es puro, mixto = general.
"""
from dataclasses import dataclass, field

import cvxpy as cp
import numpy as np


@dataclass
class ResultadoDano:
    valor: float
    atacante: str
    incidencias: list = field(default_factory=list)  # avisos del solucionador


def _resolver(prob: cp.Problem, incidencias: list) -> float:
    """CLARABEL; si falla o es inexacto, respaldo con SCS (lección del experimento 002).

    Respaldo en dos pasos (it. 23): primero SCS con eps = 1e-7, que es rápido; si CLARABEL dio un valor (aunque fuera
    "inexacto") y los dos coinciden en 1e-5, se acepta el de SCS. Si no coinciden o no hay valor de CLARABEL, SCS de
    alta precisión (eps = 1e-9), como antes. Con 4 cúbits el paso de alta precisión podía tardar decenas de minutos."""
    v_cl = None
    try:
        prob.solve(solver=cp.CLARABEL)
        if prob.status == cp.OPTIMAL:
            return float(prob.value)
        estado = prob.status
        if prob.status == cp.OPTIMAL_INACCURATE and prob.value is not None:
            v_cl = float(prob.value)
    except cp.error.SolverError:
        estado = "fallo"
    if v_cl is not None:
        prob.solve(solver=cp.SCS, eps=1e-7, max_iters=100000)
        if prob.status == cp.OPTIMAL and abs(float(prob.value) - v_cl) <= 1e-5:
            incidencias.append({"clarabel": estado, "scs": prob.status, "verificado": "SCS 1e-7 = CLARABEL ± 1e-5"})
            return float(prob.value)
    prob.solve(solver=cp.SCS, eps=1e-9, max_iters=200000)
    incidencias.append({"clarabel": estado, "scs": prob.status})
    if prob.status not in (cp.OPTIMAL, cp.OPTIMAL_INACCURATE):
        raise RuntimeError(f"ningún solucionador resolvió la SDP (CLARABEL: {estado}, SCS: {prob.status})")
    return float(prob.value)


def dano_maximo(rho, objetivo, pruebas, delta: float, atacante: str = "mixto") -> ResultadoDano:
    """Daño máximo indetectable |Δ⟨objetivo⟩| con las pruebas a tolerancia delta.

    rho, objetivo y cada prueba son matrices d×d (objetivo y pruebas ya en imagen de Heisenberg si hay
    circuito detrás). Devuelve ResultadoDano con el valor y las incidencias del solucionador.
    """
    if atacante not in ("mixto", "general"):
        raise ValueError("atacante debe ser 'mixto' o 'general'")
    if delta < 0:
        raise ValueError("delta debe ser ≥ 0")
    rho = np.asarray(rho, dtype=complex)
    d = rho.shape[0]
    ref_o = np.trace(objetivo @ rho).real
    ref_c = [np.trace(M @ rho).real for M in pruebas]
    inc: list = []
    mejor = 0.0
    for signo in (1, -1):
        s = cp.Variable((d, d), hermitian=True)
        r = [s >> 0, cp.real(cp.trace(s)) == 1]
        for M, c0 in zip(pruebas, ref_c):
            r.append(cp.abs(cp.real(cp.trace(M @ s)) - c0) <= delta)
        # Estado puro (p. ej. k = 1): la mayorización no restringe nada y mixto = general (R2); se omite (it. 23).
        if atacante == "mixto" and np.sort(np.linalg.eigvalsh(rho))[-2] > 1e-10:
            ev = np.sort(np.linalg.eigvalsh(rho))[::-1]
            for m in range(1, d):
                r.append(cp.lambda_sum_largest(s, m) <= ev[:m].sum() + 1e-9)
        prob = cp.Problem(cp.Maximize(signo * (cp.real(cp.trace(objetivo @ s)) - ref_o)), r)
        mejor = max(mejor, _resolver(prob, inc))
    return ResultadoDano(valor=mejor, atacante=atacante, incidencias=inc)
