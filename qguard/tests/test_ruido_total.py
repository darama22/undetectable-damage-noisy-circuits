"""Capacidad 8 (it. 36): aviso de ruido total alto (R18), η fuera de (0, 1] y rango físico del valor corregido."""
import json
import os

import pytest

from qguard.__main__ import main
from qguard.circuito import circuito_aleatorio, circuito_ladrillo
from qguard.hardware import parametros
from qguard.mitigacion import analizar_mitigado, aviso_ruido_total, margen_fisico, senal_restante

R017 = os.path.join(os.path.dirname(__file__), "..", "..", "investigacion", "experimentos", "017_ruido_total", "r_barrido.json")


def test_aviso_umbral():
    assert aviso_ruido_total(None) == "" and aviso_ruido_total(0.5) == ""
    assert "pierden buena parte" in aviso_ruido_total(0.2)
    assert "casi no reducen" in aviso_ruido_total(0.05)
    assert "no se encoge" in aviso_ruido_total(-0.4) and "no se encoge" in aviso_ruido_total(1.5)


def test_margen_fisico():
    assert margen_fisico("ZZZ", 0.3) == pytest.approx(1.3)
    assert margen_fisico("ZZ+ZI", 0.0) == pytest.approx(2.0)


def test_senal_restante_sin_ruido_y_exp017():
    assert senal_restante(circuito_aleatorio(2, 3, 1), "ZZ") == pytest.approx(1.0)
    d = json.load(open(R017))["senal"]["150_9101"]
    c = circuito_ladrillo(3, 150, 9101, ruido="t1t2", **parametros(160, 130, 136, 0.0051))
    eta = senal_restante(c, "ZZZ")
    assert eta == pytest.approx(d["ruidoso"] / d["ideal"], rel=1e-9)
    assert aviso_ruido_total(eta) != ""


def test_rango_fisico_y_ruido_no_unital():
    # ruido local fuerte: el daño corregido supera el margen físico (búsqueda de la it. 36: semilla 1, p = 0,2)
    m = analizar_mitigado(circuito_aleatorio(2, 6, 1, ruido="local", p=0.2), "ZZ")["mitigacion"]
    assert m["fuera_de_rango"] and m["dano_corregido_util"] == pytest.approx(m["margen_fisico"])
    # amortiguamiento: η fuera de (0, 1] (semilla 3: η ≈ −4)
    r = analizar_mitigado(circuito_aleatorio(2, 6, 3, ruido="amortiguamiento", p=0.2), "ZZ")
    assert not 0 < r["mitigacion"]["factor"] <= 1


def test_cli_avisos(capsys):
    main(["analizar", "--aleatorio", "2", "6", "--semilla", "1", "--ruido", "local", "--p", "0.2", "--objetivo", "ZZ",
          "--mitigacion", "calibrado"])
    out = capsys.readouterr().out
    assert "ruido total alto" in out and "Rango físico" in out
    main(["analizar", "--aleatorio", "2", "6", "--semilla", "3", "--ruido", "amortiguamiento", "--p", "0.2",
          "--objetivo", "ZZ", "--mitigacion", "calibrado"])
    out = capsys.readouterr().out
    assert "no unital" in out
    main(["analizar", "--aleatorio", "2", "3", "--semilla", "1", "--ruido", "local", "--p", "0.01", "--objetivo", "ZZ"])
    assert "ruido total alto" not in capsys.readouterr().out
