"""Pruebas de la capacidad basada en el Lema 3 (R8)."""
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from qguard.__main__ import main  # noqa: E402
from qguard.circuito import analizar, circuito_aleatorio, circuito_ladrillo, dano_en_capa  # noqa: E402
from qguard.informe import informe_markdown  # noqa: E402
from qguard.paulis import pruebas_locales  # noqa: E402
from qguard.recomendar import (cota_lema3_sin_simular, cota_ruido_unital, cota_sin_pruebas,  # noqa: E402
                               profundidad_minima)


@pytest.mark.parametrize("gen,ruido", [(circuito_aleatorio, "local"), (circuito_ladrillo, "local"),
                                       (circuito_aleatorio, "global")])
def test_lema3_acota_en_todas_las_capas(gen, ruido):
    c = gen(2, 6, 7, ruido=ruido, p=0.15)
    B = cota_ruido_unital(c, "ZZ")
    assert B == pytest.approx(cota_lema3_sin_simular(2, 6, 0.15))  # ρ_1 puro y O de Pauli
    for k in range(1, 7):
        assert cota_sin_pruebas(c, "ZZ", k) <= B + 1e-9                  # daño sin pruebas (≥ con pruebas)
    for k in (1, 3, 6):
        r = dano_en_capa(c, k, "ZZ", pruebas_locales(2), 0.02, "general" if k == 1 else "mixto")
        assert r.valor <= B + 1e-6


def test_lema3_rechaza_ruido_no_unital():
    c = circuito_aleatorio(2, 4, 1, ruido="amortiguamiento", p=0.1)
    with pytest.raises(ValueError):
        cota_ruido_unital(c, "ZZ")


def test_profundidad_minima():
    for n, p, eps in ((3, 0.1, 0.05), (20, 0.01, 0.1), (5, 0.3, 1.0)):
        L = profundidad_minima(n, p, eps)
        assert cota_lema3_sin_simular(n, L, p) <= eps + 1e-12
        assert L == 0 or cota_lema3_sin_simular(n, L - 1, p) > eps


def test_avisos_en_informe_y_cli(capsys):
    c = circuito_aleatorio(2, 3, 2, ruido="amortiguamiento", p=0.1)
    inf = informe_markdown(analizar(c, "ZZ", pruebas_locales(2), 0.02))
    assert "no unital" in inf and "√γ" in inf and "recomendar" in inf
    c = circuito_aleatorio(2, 3, 2, ruido="local", p=0.1)
    assert "Lema 3" in informe_markdown(analizar(c, "ZZ", pruebas_locales(2), 0.02))
    res = main(["profundidad", "--n", "20", "--p", "0.01", "--eps", "0.1", "--L", "100"])
    assert res["L_minima"] == profundidad_minima(20, 0.01, 0.1) and res["cota"] > 0.1
