"""Pruebas del modelo de ruido t1t2 (iteración 16)."""
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from qguard.circuito import Circuito, circuito_ladrillo  # noqa: E402
from qguard.paulis import X, Z, pauli  # noqa: E402
from qguard.ruido import aplicar_ruido, prob_desfase  # noqa: E402


def _bloch(rho):
    return [np.real(np.trace(P @ rho)) for P in (X, Z)]


@pytest.mark.parametrize("r", [0.3, 0.7, 1.0, 2.0])
def test_t1_y_t2_correctos(r):
    """Un cúbit en |+⟩: tras una capa, ⟨X⟩ = exp(−t/T2) y la población de |1⟩ decae como exp(−t/T1)."""
    p = 0.1
    a = -np.log(1 - p)                       # t/T1
    plus = np.full((2, 2), 0.5, dtype=complex)
    x, z = _bloch(aplicar_ruido(plus, p, 1, "t1t2", t2_t1=r))
    assert x == pytest.approx(np.exp(-a / r), abs=1e-12)          # t/T2 = a/r
    uno = np.diag([0, 1]).astype(complex)
    _, z1 = _bloch(aplicar_ruido(uno, p, 1, "t1t2", t2_t1=r))
    assert (1 - z1) / 2 == pytest.approx(np.exp(-a), abs=1e-12)


def test_r2_es_amortiguamiento_puro_y_adjunto():
    rng = np.random.default_rng(0)
    A = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)); A = A @ A.conj().T; A /= np.trace(A)
    assert np.allclose(aplicar_ruido(A, 0.1, 2, "t1t2", t2_t1=2.0), aplicar_ruido(A, 0.1, 2, "amortiguamiento"))
    B = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)); B = B + B.conj().T
    for r in (0.5, 1.0):   # Tr(B N(A)) = Tr(N†(B) A)
        lhs = np.trace(B @ aplicar_ruido(A, 0.1, 2, "t1t2", t2_t1=r))
        rhs = np.trace(aplicar_ruido(B, 0.1, 2, "t1t2", adjunto=True, t2_t1=r) @ A)
        assert lhs == pytest.approx(rhs, abs=1e-12)


def test_validacion_y_json():
    with pytest.raises(ValueError):
        prob_desfase(0.1, 2.5)
    c = circuito_ladrillo(2, 3, 1, ruido="t1t2", p=0.1, t2_t1=0.7)
    c2 = Circuito.desde_json(c.a_json())
    assert c2.t2_t1 == 0.7 and np.allclose(c2.estado_antes_del_ataque(3), c.estado_antes_del_ataque(3))


def test_error_de_puerta():
    """Con p_dep: el adjunto sigue siendo correcto; un cúbit en |1⟩ tiene ⟨Z⟩ = (1 − p_dep)((1 − γ)(−1) + γ)."""
    rng = np.random.default_rng(1)
    A = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)); A = A @ A.conj().T; A /= np.trace(A)
    B = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)); B = B + B.conj().T
    lhs = np.trace(B @ aplicar_ruido(A, 0.1, 2, "t1t2", t2_t1=0.7, p_dep=0.05))
    rhs = np.trace(aplicar_ruido(B, 0.1, 2, "t1t2", adjunto=True, t2_t1=0.7, p_dep=0.05) @ A)
    assert lhs == pytest.approx(rhs, abs=1e-12)
    uno = np.diag([0, 1]).astype(complex)
    _, z = _bloch(aplicar_ruido(uno, 0.1, 1, "t1t2", t2_t1=0.7, p_dep=0.05))
    assert z == pytest.approx(0.95 * (0.9 * -1 + 0.1), abs=1e-12)
    c = circuito_ladrillo(2, 2, 1, ruido="t1t2", p=0.1, t2_t1=0.7, p_dep=0.05)
    assert Circuito.desde_json(c.a_json()).p_dep == 0.05
