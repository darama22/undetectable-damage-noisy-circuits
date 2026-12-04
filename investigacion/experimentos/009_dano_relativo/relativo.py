"""
Experimento 009 (iteración 14): H15, daño relativo a la señal honesta.
(a) Con los circuitos y daños del exp. 008 (n = 3, p = 0,1, L = 8/16/24): señal honesta s = |Tr(O ρ_final)| y
    peor daño D* = max_k D(k) sobre k ∈ {1, L/2, L}; razón D*/s.
(b) Ruido global (Lema 1): si el usuario corrige el ruido dividiendo por η^L (mitigación por reescalado, exacta con
    ruido global), el daño sobre el valor corregido es D/η^L = D₀(δ/η^L): se calcula con una SDP sin ruido.
"""
import glob, json, os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "..", "qguard"))
from qguard.circuito import circuito_aleatorio, circuito_ladrillo, dano_ruido_global
from qguard.paulis import pauli, pruebas_locales

res = {"a": [], "b": []}
filas = []
for f in glob.glob(os.path.join(AQUI, "..", "008_profundidad", "r_*.json")):
    filas += json.load(open(f))["filas"]
grupos = {}
for r in filas:
    grupos.setdefault((r["tipo"], r["ruido"], r["L"], r["semilla"]), []).append(r["D_mixto"])
O = pauli("ZZZ")
for (tipo, ruido, L, sem), ds in sorted(grupos.items()):
    gen = circuito_ladrillo if tipo == "ladrillo" else circuito_aleatorio
    c = gen(3, L, sem, ruido, 0.1)
    from qguard.ruido import aplicar_ruido
    rho = c.estado_antes_del_ataque(L)
    rho = aplicar_ruido(rho, c.p, c.n, c.ruido)              # estado final honesto (con el ruido de la capa L)
    s = abs(float(np.trace(O @ rho).real))
    ideal = float(np.trace(O @ c.estado_ideal_final()).real)
    res["a"].append({"tipo": tipo, "ruido": ruido, "L": L, "semilla": sem, "D_peor": max(ds), "senal": s,
                     "ideal": ideal, "relativo": max(ds) / s if s > 0 else None})
print("(a) tipo ruido L | mediana D*/|⟨O⟩| | señal |⟨O⟩| media | D* medio | circuitos con |⟨O⟩| < D*")
for tipo in ("haar", "ladrillo"):
    for ruido in ("local", "amortiguamiento"):
        for L in (8, 16, 24):
            g = [x for x in res["a"] if (x["tipo"], x["ruido"], x["L"]) == (tipo, ruido, L)]
            rel = [x["relativo"] for x in g]
            print(tipo, ruido, L, "|", f"{np.median(rel):.2f}", "|", f"{np.mean([x['senal'] for x in g]):.4f}", "|",
                  f"{np.mean([x['D_peor'] for x in g]):.4f}", "|", sum(x["senal"] < x["D_peor"] for x in g), "/", len(g))
print("(b) ruido global, mitigación por reescalado: daño sobre el valor corregido D₀(δ/η^L)")
for sem in (1, 2, 3, 4, 5):
    fila = {"semilla": sem}
    for L in (8, 16, 24, 40):
        c = circuito_aleatorio(3, L, 1000 * L + 300 + sem, "global", 0.1)
        r = dano_ruido_global(c, "ZZZ", pruebas_locales(3), 0.02)
        eta = 0.9 ** L
        fila[L] = {"D": r.valor, "D_corregido": r.valor / eta, "delta_efectiva": 0.02 / eta,
                   "ideal": float(np.trace(O @ c.estado_ideal_final()).real)}
    res["b"].append(fila)
    print(f"  semilla {sem}: " + "; ".join(f"L={L}: δ/η^L={fila[L]['delta_efectiva']:.3f} → D={fila[L]['D']:.4f}, corregido {fila[L]['D_corregido']:.3f}"
                                       for L in (8, 16, 24, 40)))
json.dump(res, open(os.path.join(AQUI, "resultados.json"), "w"), indent=1)
