"""
Iteración 31: la meseta de R12 calculada directamente (sin extrapolar) con valores de Heron sacados de fuentes:
T1 = 160 µs y T2 = 130 µs (ibm_torino, mediana; arXiv:2407.17405, apéndice D, fig. 11) ⇒ T2/T1 = 0,81;
CZ = 68 ns y error 0,0023 (ejemplo de una arista en la documentación de IBM, qpu-information) y error 2Q mediano 0,0051
(ibm_torino). Capa = 1 CZ (68 ns) o CZ + puerta de 1 cúbit (≈ 136 ns) ⇒ γ = 1 − e^{−t/T1}.
n = 3, ataque en k = L, L = 5/((1+c)γ) y 10/((1+c)γ), 5 circuitos, ladrillo y Haar. Reanudable.
Uso: python -W ignore heron.py
"""
import json, math, os, sys, time
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "..", "qguard"))
from qguard.circuito import circuito_aleatorio, circuito_ladrillo, dano_en_capa
from qguard.paulis import pruebas_locales
T1, T2_T1 = 160e-6, 130 / 160
ESCENARIOS = [(t, pd) for t in (68e-9, 136e-9) for pd in (0.0023, 0.0051)]
SALIDA = os.path.join(AQUI, "r_heron.json")
filas = json.load(open(SALIDA))["filas"] if os.path.exists(SALIDA) else []
hechos = {(f["t_ns"], f["p_dep"], f["tipo"], f["L"], f["semilla"]) for f in filas}
for t, pd in ESCENARIOS:
    g = 1 - math.exp(-t / T1); c = pd / g
    for tipo, gen in (("ladrillo", circuito_ladrillo), ("haar", circuito_aleatorio)):
        for mult in (5, 10):
            L = int(round(mult / ((1 + c) * g)))
            for s in (1, 2, 3, 4, 5):
                sem = 8000 + s
                if (round(t * 1e9), pd, tipo, L, sem) in hechos:
                    continue
                cir = gen(3, L, sem, ruido="t1t2", p=g, t2_t1=T2_T1, p_dep=pd)
                t0 = time.time()
                r = dano_en_capa(cir, L, "ZZZ", pruebas_locales(3), 0.02, "mixto")
                rho = cir.estado_antes_del_ataque(L); d = rho.shape[0]
                f = {"t_ns": round(t * 1e9), "gamma": g, "p_dep": pd, "c": c, "tipo": tipo, "L": L, "mult": mult,
                     "semilla": sem, "D_L": r.valor, "dist_I": float(np.abs(np.linalg.eigvalsh(rho - np.eye(d) / d)).sum()),
                     "incidencias": len(r.incidencias), "seg": time.time() - t0}
                filas.append(f); print(json.dumps(f), flush=True)
                json.dump({"filas": filas}, open(SALIDA, "w"), indent=1)
# resumen
print("\nescenario                    tipo      L(5x)  D media (5x)  D media (10x)  predicción extrapolada")
for t, pd in ESCENARIOS:
    g = 1 - math.exp(-t / T1); c = pd / g
    for tipo in ("ladrillo", "haar"):
        D = {m: [f["D_L"] for f in filas if f["t_ns"] == round(t*1e9) and f["p_dep"] == pd and f["tipo"] == tipo and f["mult"] == m] for m in (5, 10)}
        L5 = int(round(5 / ((1 + c) * g)))
        pred = 0.0217 * math.sqrt(g / 1e-3) / math.sqrt(1 + c)
        print(f"t={t*1e9:.0f} ns γ={g:.2e} p_dep={pd} c={c:4.1f}  {tipo:9s} {L5:5d}  {np.mean(D[5]):.4f} ({min(D[5]):.4f}–{max(D[5]):.4f})  {np.mean(D[10]):.4f}  {pred:.4f}")
