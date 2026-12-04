"""Pruebas de la capacidad 3 (recomendar) y de la cota del Lema 2: casos a mano y contraste con el experimento 005."""
import json
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from qguard.circuito import circuito_aleatorio, dano_en_capa  # noqa: E402
from qguard.dano import dano_maximo  # noqa: E402
from qguard.paulis import pauli, pruebas_locales  # noqa: E402
from qguard.recomendar import (ajustes_necesarios, correlaciones_gratis, cota_sin_pruebas,  # noqa: E402
                               cubre, recomendar, shots_por_ajuste)

EXP5 = os.path.join(os.path.dirname(__file__), "..", "..", "investigacion", "experimentos", "005_defensa")


def test_ajustes_a_mano():
    assert ajustes_necesarios(pruebas_locales(2)) == ["XX", "YY", "ZZ"]
    assert ajustes_necesarios(pruebas_locales(3)) == ["XXX", "YYY", "ZZZ"]
    assert cubre("XX", "XI") and cubre("XX", "XX") and not cubre("XX", "XZ")
    assert ajustes_necesarios(["XZ"], ["XX", "YY", "ZZ"]) == ["XX", "YY", "ZZ", "XZ"]
    assert correlaciones_gratis(2, "ZZ") == ["XX", "YY"]
    assert len(correlaciones_gratis(3, "ZZZ")) == 9


def test_shots_a_mano():
    assert shots_por_ajuste(0.02, 3.0) == 22500   # (3/0.02)^2
    assert shots_por_ajuste(0.1, 2.0) == 400


def _exp5(nombre="r_n2_amortiguamiento_0.1.json", semilla="1"):
    with open(os.path.join(EXP5, nombre), encoding="utf-8") as fh:
        return json.load(fh)["por_semilla"][semilla]


def test_recomendar_reproduce_exp005_gratis():
    d = _exp5()
    c = circuito_aleatorio(2, 8, 1, ruido="amortiguamiento", p=0.1)
    r = recomendar(c, "ZZ", delta=0.02, max_extra=0)
    assert r["peor_dano_inicial"] == pytest.approx(d["base"]["max"], abs=1e-5)
    assert r["peor_dano_final"] == pytest.approx(d["gratis"]["max"], abs=1e-5)


def test_recomendar_elige_la_mejor_unica_de_exp005():
    d = _exp5()
    unicas = {k[1:]: v["max"] for k, v in d.items() if k.startswith("+") and "|" not in k}
    mejor = min(unicas, key=unicas.get)
    c = circuito_aleatorio(2, 8, 1, ruido="amortiguamiento", p=0.1)
    r = recomendar(c, "ZZ", delta=0.02, max_extra=1, usar_gratis=False)
    assert r["pasos"][-1]["pruebas_anadidas"] == [mejor]
    assert r["peor_dano_final"] == pytest.approx(unicas[mejor], abs=1e-5)
    assert r["peor_dano_final"] <= r["peor_dano_inicial"]


def test_cota_lema2_exacta_y_superior():
    c = circuito_aleatorio(2, 4, 3, ruido="amortiguamiento", p=0.1)
    for k in (1, 3):
        rho, Ok = c.estado_antes_del_ataque(k), c.heisenberg(pauli("ZZ"), k)
        for a in ("mixto", "general"):
            T = cota_sin_pruebas(c, "ZZ", k, a)
            assert T == pytest.approx(dano_maximo(rho, Ok, [], 0.0, a).valor, abs=1e-6)
            assert dano_en_capa(c, k, "ZZ", pruebas_locales(2), 0.02, a).valor <= T + 1e-6
