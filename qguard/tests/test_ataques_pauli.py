"""Capacidad 5 (it. 24): buscador de ataques de Pauli (H20, R15)."""
import json
import numpy as np

from qguard.__main__ import main
from qguard.ataques_pauli import adelante, blindar_contra_pauli, buscar_ataques_pauli
from qguard.circuito import Circuito, circuito_ladrillo, dano_en_capa
from qguard.paulis import pauli, pruebas_locales
from qguard.recomendar import correlaciones_gratis

C4 = "ZZII+IZZI+IIZZ+ZIIZ"


def _gato():
    v = np.zeros(16, complex); v[0b0101] = v[0b1010] = 1 / np.sqrt(2)
    M = np.eye(16, dtype=complex); M[:, 0] = v
    q, _ = np.linalg.qr(M)
    q[:, 0] *= (v @ q[:, 0].conj()) / abs(v @ q[:, 0].conj())
    return Circuito([q])


def test_adelante_es_el_dual_de_heisenberg():
    c = circuito_ladrillo(3, 5, 3, ruido="t1t2", p=0.01, t2_t1=0.7, p_dep=0.005)
    X = np.random.default_rng(0).normal(size=(8, 8)); X = X + X.T
    for k in (1, 3, 5):
        assert np.isclose(np.trace(pauli("ZXY") @ adelante(c, X, k)), np.trace(c.heisenberg(pauli("ZXY"), k) @ X))


def test_gato_dos_puertas_dan_la_vuelta():
    c = _gato()
    pr = pruebas_locales(4) + correlaciones_gratis(4, C4)
    r = buscar_ataques_pauli(c, C4, pr, 0.02)
    a = r["ataques"][0]
    assert np.isclose(a["delta_objetivo"], 8.0) and a["peso"] == 2 and a["max_delta_pruebas"] < 1e-9
    assert r["detector"] is not None and abs(r["detector"]["delta"]) > 1
    # un solo detector no basta (otro Pauli da la misma vuelta); blindando de uno en uno, sí
    r2 = buscar_ataques_pauli(c, C4, pr + [r["detector"]["prueba"]], 0.02)
    assert np.isclose(abs(r2["ataques"][0]["delta_objetivo"]), 8.0)
    b = blindar_contra_pauli(c, C4, pr, 0.02)
    assert b["peor_pauli_final"] <= 0.02 and 1 <= len(b["nuevas"]) <= 10


def test_es_cota_inferior_de_la_sdp():
    for sem in (1, 2):
        c = circuito_ladrillo(3, 4, sem, ruido="local", p=0.02)
        pr = pruebas_locales(3)
        for k in (1, 4):
            r = buscar_ataques_pauli(c, "ZZZ", pr, 0.02, k=k)
            if r["ataques"]:
                assert abs(r["ataques"][0]["delta_objetivo"]) <= dano_en_capa(c, k, "ZZZ", pr, 0.02, "mixto").valor + 1e-5


def test_cli_pauli(capsys, tmp_path):
    ruta = tmp_path / "gato.json"
    ruta.write_text(json.dumps(_gato().a_json()))
    res = main(["pauli", "--circuito", str(ruta), "--objetivo", C4, "--gratis"])
    out = capsys.readouterr().out
    assert "Aviso" in out and "delata" in out and res["pasan"] > 0
