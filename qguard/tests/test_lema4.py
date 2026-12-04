"""Lema 4 (R14): identidad del SWAP como garantía instantánea, y objetivos escritos como suma de Paulis."""
import itertools
import numpy as np
import pytest

from qguard.__main__ import main
from qguard.circuito import Circuito, circuito_ladrillo, dano_en_capa
from qguard.paulis import observable, pauli, pruebas_locales, terminos
from qguard.recomendar import correlaciones_gratis, cota_lema4


def test_terminos_y_observable():
    assert terminos("ZZI+IZZ-0.5*ZIZ") == {"ZZI": 1.0, "IZZ": 1.0, "ZIZ": -0.5}
    assert terminos("zz") == {"ZZ": 1.0}
    assert np.allclose(observable("ZZ - XX"), pauli("ZZ") - pauli("XX"))
    with pytest.raises(ValueError):
        terminos("ZZ+ZZZ")


def test_desigualdad_de_operadores_con_signos():
    """s_X XX + s_Y YY + s_Z ZZ ≤ I si s_X s_Y s_Z = +1; con producto −1 puede valer 3."""
    for s in itertools.product((1, -1), repeat=3):
        A = s[0] * pauli("XX") + s[1] * pauli("YY") + s[2] * pauli("ZZ")
        lmax = np.linalg.eigvalsh(A).max()
        assert np.isclose(lmax, 1.0 if np.prod(s) == 1 else 3.0)


def _circuito_estado(v, **kw):
    """Circuito de una capa cuya primera columna es v (completada a unitaria por QR)."""
    d = len(v)
    M = np.eye(d, dtype=complex); M[:, 0] = v
    q, r = np.linalg.qr(M)
    q[:, 0] *= (v @ q[:, 0].conj()) / abs(v @ q[:, 0].conj())  # fase para que la columna 0 sea v
    return Circuito([q], **kw)


def test_qaoa_triangulo_exacto():
    """Estado uniforme sobre los 6 cortes del triángulo: D = 6δ con XX, YY gratis (cota y SDP coinciden)."""
    v = np.zeros(8, complex)
    for i in range(1, 7):
        v[i] = 1 / np.sqrt(6)
    c = _circuito_estado(v)
    C = "ZZI+IZZ+ZIZ"
    pr = pruebas_locales(3) + ["XXI", "IXX", "XIX", "YYI", "IYY", "YIY"]
    l4 = cota_lema4(c, C, pr, 0.02)
    assert np.isclose(l4["cota"], 0.12, atol=1e-9) and np.isclose(l4["honesto"], -1)
    assert sorted(l4["cubiertos"]) == ["IZZ", "ZIZ", "ZZI"]
    assert abs(dano_en_capa(c, 1, C, pr, 0.02, "general").valor - 0.12) < 1e-4
    # sin las correlaciones gratis el tramposo da la vuelta al resultado
    assert dano_en_capa(c, 1, C, pruebas_locales(3), 0.02, "general").valor > 2.9
    assert cota_lema4(c, C, pruebas_locales(3), 0.02)["cota"] is None


@pytest.mark.parametrize("sem,ruido", [(1, "ninguno"), (2, "t1t2"), (3, "local")])
def test_cota_por_encima_de_la_sdp(sem, ruido):
    c = circuito_ladrillo(3, 4, sem, ruido=ruido, p=0.02, t2_t1=0.7, p_dep=0.01)
    for obj in ("ZZI+IZZ", "XXI-0.5*IYY", "ZZI"):
        pr = pruebas_locales(3) + correlaciones_gratis(3, obj)
        l4 = cota_lema4(c, obj, pr, 0.02)
        assert l4["cota"] is not None
        for k in (1, 3, 4):
            D = dano_en_capa(c, k, obj, pr, 0.02, "general").valor
            assert D <= l4["cota"] + 1e-5


def test_cli_cota_lema4(capsys, tmp_path):
    v = np.zeros(8, complex); v[1:7] = 1 / np.sqrt(6)
    ruta = tmp_path / "qaoa.json"
    import json
    ruta.write_text(json.dumps(_circuito_estado(v).a_json()))
    main(["cota", "--circuito", str(ruta), "--objetivo", "ZZI+IZZ+ZIZ"])
    out = capsys.readouterr().out
    assert "si añades las correlaciones gratis" in out and "0.1200" in out
    res = main(["cota", "--circuito", str(ruta), "--objetivo", "ZZI+IZZ+ZIZ",
                "--pruebas", "XXI", "IXX", "XIX", "YYI", "IYY", "YIY"])
    assert np.isclose(res["lema4"]["cota"], 0.12)
