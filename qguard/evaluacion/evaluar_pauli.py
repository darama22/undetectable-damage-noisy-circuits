"""Evaluación honesta de la capacidad 5 (it. 24): ¿cuánto del daño de la SDP captura el mejor ataque de Pauli, cuánto
tarda, y blindar contra ataques de Pauli reduce el daño real (SDP)? Ataque en la última capa; pruebas locales + gratis.
Casos: QAOA de 4 cúbits (exp. 015: 3 grafos × p = 1, 2 × sin ruido / Heron), QAOA del triángulo (exp. 014: p = 1–3,
sin ruido / Heron) y 5 circuitos en ladrillo de 3 cúbits con objetivo ZZZ y ruido de Heron (como el exp. 013, L = 10).
SDP: atacante mixto si el estado es puro (sin ruido), canal general (cota superior) si es mezcla. Reanudable.
Uso: python -W ignore evaluacion/evaluar_pauli.py"""
import json, os, sys, time
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.join(AQUI, "..", "..", "investigacion", "experimentos")
sys.path.insert(0, os.path.join(AQUI, ".."))
from qguard.ataques_pauli import blindar_contra_pauli, buscar_ataques_pauli
from qguard.circuito import Circuito, circuito_ladrillo, dano_en_capa
from qguard.paulis import pruebas_locales
from qguard.recomendar import correlaciones_gratis

HERON = dict(ruido="t1t2", p=4e-4, t2_t1=0.7, p_dep=2e-3)
casos = []
sys.path.insert(0, os.path.join(RAIZ, "015_qaoa4")); import qaoa4
A4 = json.load(open(os.path.join(RAIZ, "015_qaoa4", "r_qaoa4.json")))["angulos"]
for g in qaoa4.GRAFOS:
    for p in (1, 2):
        for nr, kw in (("ninguno", {}), ("heron", HERON)):
            casos.append((f"qaoa4_{g}_p{p}_{nr}", lambda g=g, p=p, kw=kw: Circuito(qaoa4.capas_qaoa(g, np.array(A4[f"{g}_p{p}"]["angulos"])), **kw),
                          qaoa4.objetivo(g), 4, nr))
sys.path.insert(0, os.path.join(RAIZ, "014_qaoa")); import qaoa
A3 = json.load(open(os.path.join(RAIZ, "014_qaoa", "r_qaoa.json")))["angulos"]
for p in (1, 2, 3):
    for nr, kw in (("ninguno", {}), ("heron", HERON)):
        casos.append((f"qaoa3_triangulo_p{p}_{nr}", lambda p=p, kw=kw: Circuito(qaoa.capas_qaoa(np.array(A3[str(p)]["angulos"])), **kw),
                      "ZZI+IZZ+ZIZ", 3, nr))
for s in range(1, 6):
    casos.append((f"ladrillo3_s{s}_heron", lambda s=s: circuito_ladrillo(3, 10, 9100 + s, **HERON), "ZZZ", 3, "heron"))

SAL = os.path.join(AQUI, "pauli.json")
filas = json.load(open(SAL)) if os.path.exists(SAL) else []
hechos = {f["caso"] for f in filas}
for nombre, hacer, obj, n, nr in casos:
    if nombre in hechos:
        continue
    c = hacer(); at = "mixto" if nr == "ninguno" else "general"
    pr = pruebas_locales(n) + correlaciones_gratis(n, obj)
    t = time.time(); r = buscar_ataques_pauli(c, obj, pr, 0.02); tp = time.time() - t
    pauli_mejor = abs(r["ataques"][0]["delta_objetivo"]) if r["ataques"] else 0.0
    t = time.time(); D = dano_en_capa(c, c.L, obj, pr, 0.02, at).valor; ts = time.time() - t
    b = blindar_contra_pauli(c, obj, pr, 0.02)
    D_bl = dano_en_capa(c, c.L, obj, b["pruebas"], 0.02, at).valor if b["nuevas"] else D
    f = {"caso": nombre, "atacante_sdp": at, "D_sdp": D, "pauli": pauli_mejor, "ataque": r["ataques"][0]["pauli"] if r["ataques"] else None,
         "fraccion": pauli_mejor / D if D > 0 else None, "seg_pauli": tp, "seg_sdp": ts,
         "nuevas": b["nuevas"], "D_sdp_blindado": D_bl, "pauli_blindado": b["peor_pauli_final"]}
    filas.append(f); print(json.dumps(f), flush=True); json.dump(filas, open(SAL, "w"), indent=1)
print("\ncaso | D SDP | mejor Pauli (fracción) | t Pauli / t SDP | pruebas nuevas | D SDP tras blindar")
for f in filas:
    print(f"{f['caso']:32} | {f['D_sdp']:.3f} | {f['pauli']:.3f} ({100*(f['fraccion'] or 0):3.0f} %) | {f['seg_pauli']:.1f} / {f['seg_sdp']:.1f} s | "
          f"{','.join(f['nuevas']) or '—'} | {f['D_sdp_blindado']:.3f}")
