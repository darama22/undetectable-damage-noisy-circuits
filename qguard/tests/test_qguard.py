"""Pruebas de qguard: casos calculados a mano y contraste con los experimentos 001 y 002."""
import json
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from qguard.__main__ import main  # noqa: E402
from qguard.circuito import (Circuito, circuito_aleatorio, dano_en_capa,  # noqa: E402
                             dano_ruido_global, analizar)
from qguard.dano import dano_maximo  # noqa: E402
from qguard.paulis import pauli, pruebas_locales  # noqa: E402

EXP = os.path.join(os.path.dirname(__file__), "..", "..", "investigacion", "experimentos")
I1 = [np.eye(2, dtype=complex)]


# ---------------- casos a mano ----------------
def test_paulis():
    assert np.allclose(pauli("ZZ"), np.diag([1, -1, -1, 1]))
    assert pruebas_locales(2) == ["XI", "YI", "ZI", "IX", "IY", "IZ"]
    with pytest.raises(ValueError):
        pauli("ZQ")


def test_a_mano_un_cubit_sin_prueba_z():
    # |0⟩ con pruebas X, Y: el atacante pasa a |1⟩ (X = Y = 0 no cambian) → |ΔZ| = 2.
    rho = np.diag([1, 0]).astype(complex)
    for a in ("mixto", "general"):
        assert dano_maximo(rho, pauli("Z"), [pauli("X"), pauli("Y")], 0.01, a).valor == pytest.approx(2, abs=1e-6)


def test_a_mano_objetivo_comprobado():
    # Si el propio objetivo es una prueba, el daño es exactamente δ.
    rho = np.diag([1, 0]).astype(complex)
    r = dano_maximo(rho, pauli("Z"), [pauli("X"), pauli("Y"), pauli("Z")], 0.1, "mixto")
    assert r.valor == pytest.approx(0.1, abs=1e-6)


def test_a_mano_lema1_un_cubit():
    # 1 cúbit, L = 3 capas identidad, ruido global p = 0.1, pruebas X, Y: D = 2·0.9³ = 1.458 en todas las capas.
    c = Circuito(I1 * 3, ruido="global", p=0.1)
    assert dano_ruido_global(c, "Z", ["X", "Y"], 0.02).valor == pytest.approx(1.458, abs=1e-6)
    for k in (1, 2, 3):
        assert dano_en_capa(c, k, "Z", ["X", "Y"], 0.02).valor == pytest.approx(1.458, abs=1e-5)


def test_mixto_menor_o_igual_que_general_y_R2():
    c = circuito_aleatorio(2, 4, semilla=5, ruido="amortiguamiento", p=0.1)
    pr = pruebas_locales(2)
    for k in (1, 3):
        m = dano_en_capa(c, k, "ZZ", pr, 0.02, "mixto").valor
        g = dano_en_capa(c, k, "ZZ", pr, 0.02, "general").valor
        assert m <= g + 1e-6
        if k == 1:  # R2: en k = 1 el estado es puro → general = mixto
            assert g == pytest.approx(m, abs=1e-5)


def test_lema1_atajo_igual_a_capa_a_capa_3_cubits():
    c = circuito_aleatorio(3, 3, semilla=11, ruido="global", p=0.2)
    pr = pruebas_locales(3)
    atajo = dano_ruido_global(c, "ZZZ", pr, 0.05).valor
    for k in (1, 3):
        assert dano_en_capa(c, k, "ZZZ", pr, 0.05).valor == pytest.approx(atajo, abs=1e-5)


def test_validaciones():
    with pytest.raises(ValueError):
        Circuito([np.ones((2, 2), dtype=complex)])  # no unitaria
    with pytest.raises(ValueError):
        dano_ruido_global(Circuito(I1, ruido="local", p=0.1), "Z", ["X"], 0.1)


# ---------------- contraste con el experimento 001 ----------------
def _barrido(nombre):
    with open(os.path.join(EXP, "001_dos_cubits", f"barrido_{nombre}.json"), encoding="utf-8") as fh:
        return json.load(fh)


@pytest.mark.parametrize("ruido,p,k", [("global", 0.05, 1), ("amortiguamiento", 0.1, 1),
                                       ("amortiguamiento", 0.1, 20), ("local", 0.05, 10)])
def test_reproduce_experimento_001(ruido, p, k):
    datos = _barrido(ruido)
    fila = next(x for x in datos["datos"] if x["semilla"] == 1 and x["p"] == p and x["k"] == k)
    c = circuito_aleatorio(2, datos["L"], semilla=1, ruido=ruido, p=p)
    for a in ("mixto", "general"):
        v = dano_en_capa(c, k, "ZZ", pruebas_locales(2), datos["delta"], a).valor
        assert v == pytest.approx(fila[a], abs=1e-5)


def test_atajo_reproduce_barrido_global_001():
    datos = _barrido("global")
    for p in (0.01, 0.1):
        vals = [x["mixto"] for x in datos["datos"] if x["semilla"] == 2 and x["p"] == p]
        c = circuito_aleatorio(2, datos["L"], semilla=2, ruido="global", p=p)
        assert dano_ruido_global(c, "ZZ", pruebas_locales(2), datos["delta"]).valor == pytest.approx(
            np.mean(vals), abs=1e-5)


# ---------------- contraste con el experimento 002 ----------------
def test_reproduce_experimento_002_tres_cubits():
    with open(os.path.join(EXP, "002_lema_ruido_global", "resultados.json"), encoding="utf-8") as fh:
        r = json.load(fh)
    fila = next(f for f in r["B_3cubits_global"]["filas"] if f["semilla"] == 12 and f["p"] == 0.2
                and f["delta"] == 0.05)
    c = circuito_aleatorio(3, r["B_3cubits_global"]["L"], semilla=12, ruido="global", p=0.2)
    assert dano_ruido_global(c, "ZZZ", pruebas_locales(3), 0.05).valor == pytest.approx(fila["formula_global"], abs=1e-5)


# ---------------- interfaz ----------------
def test_cli(tmp_path, capsys):
    salida = tmp_path / "r.json"
    res = main(["analizar", "--aleatorio", "2", "3", "--semilla", "1", "--ruido", "amortiguamiento",
                "--p", "0.1", "--objetivo", "ZZ", "--json", str(salida)])
    assert len(res["capas"]) == 3 and salida.exists()
    assert "Capa más vulnerable" in capsys.readouterr().out
    c = circuito_aleatorio(2, 3, semilla=1)
    ruta = tmp_path / "c.json"
    ruta.write_text(json.dumps(c.a_json()))
    res2 = main(["global", "--circuito", str(ruta), "--ruido", "global", "--p", "0.05"])
    assert res2["dano_maximo_todas_las_capas"] > 0
    assert analizar(Circuito.cargar(str(ruta)), "ZZ")["L"] == 3


def test_circuito_ladrillo_es_local():
    """Una capa par de 4 cúbits no entrelaza el par (0,1) con el (2,3): ⟨Z0 Z2⟩ = ⟨Z0⟩⟨Z2⟩ tras una sola capa."""
    from qguard.circuito import circuito_ladrillo
    c = circuito_ladrillo(4, 1, semilla=3)
    rho = c.estado_antes_del_ataque(1)
    e = lambda s: np.real(np.trace(pauli(s) @ rho))
    assert abs(e("ZIZI") - e("ZIII") * e("IIZI")) < 1e-10
    c2 = circuito_ladrillo(4, 2, semilla=3)          # tras la capa impar (1,2) ya hay correlación
    rho2 = c2.estado_antes_del_ataque(2)
    e2 = lambda s: np.real(np.trace(pauli(s) @ rho2))
    assert abs(e2("ZIZI") - e2("ZIII") * e2("IIZI")) > 1e-4
    assert circuito_ladrillo(3, 5, 1).L == 5
