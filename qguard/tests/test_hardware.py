"""Pruebas de qguard.hardware y de las opciones --perfil / --t1-us (it. 32)."""
import math
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from qguard.__main__ import main
from qguard.circuito import circuito_ladrillo, dano_en_capa
from qguard.hardware import gamma_por_capa, meseta_estimada, parametros, parametros_perfil
from qguard.paulis import pruebas_locales


def test_gamma_y_perfil_heron():
    assert gamma_por_capa(160, 68) == pytest.approx(1 - math.exp(-68e-3 / 160))
    q = parametros_perfil("heron")
    assert q["p"] == pytest.approx(4.249e-4, rel=1e-3) and q["t2_t1"] == pytest.approx(130 / 160) and q["p_dep"] == 0.0023
    assert parametros_perfil("heron", capa_ns=136)["p"] == pytest.approx(8.496e-4, rel=1e-3)


def test_errores():
    with pytest.raises(ValueError):
        parametros(100, 250, 50)          # T2 > 2·T1
    with pytest.raises(ValueError):
        parametros_perfil("eagle")
    with pytest.raises(ValueError):
        gamma_por_capa(0, 68)


def test_meseta_estimada_como_en_it31():
    # extrapolación de la it. 31 (salida_heron.txt): 0,0056 (68 ns, p_dep 0,0023) y 0,0104 (136 ns)
    assert meseta_estimada(parametros_perfil("heron")["p"], 0.0023) == pytest.approx(0.0056, abs=5e-5)
    assert meseta_estimada(parametros_perfil("heron", 136)["p"], 0.0023) == pytest.approx(0.0104, abs=5e-5)
    assert meseta_estimada(0.0) == 0.0


def test_perfil_reproduce_el_calculo_directo_de_la_it31():
    # r_heron.json: ladrillo, semilla 8001, 68 ns, p_dep 0,0023, L = 1835 → D(L) = 0,006791
    q = parametros_perfil("heron")
    c = circuito_ladrillo(3, 1835, 8001, ruido="t1t2", p=q["p"], t2_t1=q["t2_t1"], p_dep=q["p_dep"])
    r = dano_en_capa(c, 1835, "ZZZ", pruebas_locales(3), 0.02, "mixto")
    assert r.valor == pytest.approx(0.006791, abs=2e-5)


def test_cli_perfil(capsys):
    res = main(["analizar", "--aleatorio", "2", "3", "--semilla", "1", "--perfil", "heron", "--objetivo", "ZZ"])
    out = capsys.readouterr().out
    assert res["ruido"] == "t1t2" and res["p"] == pytest.approx(4.249e-4, rel=1e-3) and res["p_dep"] == 0.0023
    assert "Perfil heron" in out and "meseta estimada" in out


def test_cli_tiempos_y_errores(capsys):
    res = main(["analizar", "--aleatorio", "2", "3", "--t1-us", "200", "--t2-us", "150", "--capa-ns", "100",
                "--objetivo", "ZZ"])
    assert res["p"] == pytest.approx(1 - math.exp(-0.1 / 200)) and res["t2_t1"] == pytest.approx(0.75)
    with pytest.raises(SystemExit):
        main(["analizar", "--aleatorio", "2", "3", "--perfil", "heron", "--ruido", "local"])
    with pytest.raises(SystemExit):
        main(["analizar", "--aleatorio", "2", "3", "--t1-us", "200"])
    with pytest.raises(SystemExit):   # no se pisa en silencio un --p del usuario
        main(["analizar", "--aleatorio", "2", "3", "--perfil", "heron", "--p", "0.01"])
