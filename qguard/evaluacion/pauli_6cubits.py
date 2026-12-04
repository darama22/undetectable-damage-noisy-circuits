"""¿Escala el buscador de Pauli donde la SDP ya no llega? Gato del MaxCut en el anillo de n = 5, 6 cúbits
(n = 6: (|010101⟩ + |101010⟩)/√2; n = 5, anillo impar: superposición uniforme de los cortes óptimos), circuito de una capa,
sin ruido y con ruido de Heron. Pruebas locales + gratis. Se mide tiempo, mejor ataque y blindaje."""
import os, sys, time
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from qguard.ataques_pauli import blindar_contra_pauli, buscar_ataques_pauli
from qguard.circuito import Circuito
from qguard.paulis import observable, pruebas_locales
from qguard.recomendar import correlaciones_gratis


def circuito_estado(v, **kw):
    d = len(v); M = np.eye(d, dtype=complex); M[:, 0] = v
    q, _ = np.linalg.qr(M); q[:, 0] *= (v @ q[:, 0].conj()) / abs(v @ q[:, 0].conj())
    return Circuito([q], **kw)


for n in (5, 6):
    aristas = [(i, (i + 1) % n) for i in range(n)]
    obj = "+".join("".join("Z" if q in e else "I" for q in range(n)) for e in aristas)
    C = np.real(np.diag(observable(obj)))
    v = (C == C.min()).astype(complex); v /= np.linalg.norm(v)
    for nombre, kw in (("sin ruido", {}), ("Heron", dict(ruido="t1t2", p=4e-4, t2_t1=0.7, p_dep=2e-3))):
        c = circuito_estado(v, **kw)
        pr = pruebas_locales(n) + correlaciones_gratis(n, obj)
        t = time.time(); r = buscar_ataques_pauli(c, obj, pr, 0.02); tb = time.time() - t
        a = r["ataques"][0] if r["ataques"] else None
        t = time.time(); b = blindar_contra_pauli(c, obj, pr, 0.02); tbl = time.time() - t
        print(f"n = {n} ({nombre}): {r['evaluados']} Pauli en {tb:.1f} s; {r['pasan']} pasan; mejor "
              f"{a['pauli'] if a else '—'} Δ = {a['delta_objetivo'] if a else 0:+.3f}; blindaje: {b['nuevas']} "
              f"→ peor Pauli {b['peor_pauli_final']:.3f} ({tbl:.1f} s)", flush=True)
