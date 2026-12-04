"""Capacidad 6 (it. 28): daño sobre el valor corregido con mitigación por reescalado (R9, R17)."""
import numpy as np
import pytest

from qguard.__main__ import main
from qguard.circuito import Circuito, circuito_aleatorio, circuito_ladrillo, haar_unitaria
from qguard.dano import dano_maximo
from qguard.mitigacion import analizar_mitigado, factor_mitigacion
from qguard.paulis import pauli, pruebas_locales


def test_calibrado_igual_a_global():
    c = circuito_aleatorio(3, 6, 2, ruido="global", p=0.05)
    assert np.isclose(factor_mitigacion(c, "ZZZ", "calibrado"), 0.95 ** 6)
    assert np.isclose(factor_mitigacion(c, "ZZZ", "global"), 0.95 ** 6)


def test_corolario_del_lema1():
    """Ruido global: D sobre el valor corregido = D₀(δ/η^L) en el estado ideal final (R9)."""
    c = circuito_aleatorio(3, 6, 2, ruido="global", p=0.05)
    r = analizar_mitigado(c, "ZZZ", None, 0.02, "global")
    D0 = dano_maximo(c.estado_ideal_final(), pauli("ZZZ"), [pauli(m) for m in pruebas_locales(3)],
                     0.02 / 0.95 ** 6, "general").valor
    for f in r["capas"]:
        assert abs(f["mixto_corregido"] - D0) < 1e-4


def test_ruido_local_pruebas_de_peso_2_pierden_fuerza():
    """Ruido local tras el ataque (capas identidad): igual que el atajo del exp. 016 con pruebas reescaladas."""
    rng = np.random.default_rng(3)
    U = haar_unitaria(4, rng)
    m = 30
    c = Circuito([U] + [np.eye(4)] * (m - 1), ruido="local", p=0.01)
    pr = ["XI", "YI", "ZI", "IX", "IY", "IZ", "XX", "YY"]
    r = analizar_mitigado(c, "ZZ", pr, 0.02, "calibrado")
    eta = lambda s: 0.99 ** ((len(s) - s.count("I")) * m)
    assert np.isclose(r["mitigacion"]["factor"], eta("ZZ"))
    psi = c.estado_antes_del_ataque(1)
    atajo = dano_maximo(psi, pauli("ZZ"), [eta(s) * pauli(s) for s in pr], 0.02, "mixto").valor
    assert abs(r["capas"][0]["mixto_corregido"] - atajo) < 1e-4


def test_errores():
    c = circuito_ladrillo(3, 4, 1, ruido="local", p=0.02)
    with pytest.raises(ValueError):
        factor_mitigacion(c, "ZZZ", "global")
    v = np.zeros(8, complex); v[0] = 1
    c0 = Circuito([np.eye(8)], ruido="local", p=0.02)  # ⟨XXX⟩ ideal = 0
    with pytest.raises(ValueError):
        factor_mitigacion(c0, "XXX", "calibrado")


def test_cli_mitigacion(capsys):
    res = main(["analizar", "--aleatorio", "2", "4", "--semilla", "1", "--ruido", "global", "--p", "0.05",
                "--objetivo", "ZZ", "--mitigacion", "global"])
    out = capsys.readouterr().out
    assert "valor corregido" in out and "R9" in out
    assert res["mitigacion"]["dano_corregido_maximo"] >= res["dano_maximo"]
