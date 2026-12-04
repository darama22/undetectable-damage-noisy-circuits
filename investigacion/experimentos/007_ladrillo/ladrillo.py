"""
Experimento 007 (iteración 11): ¿sobrevive la dicotomía unital / no unital (R4) con circuitos estructurados?
Capas en ladrillo de puertas de Haar de 1 y 2 cúbits entre vecinos (qguard.circuito.circuito_ladrillo), en vez de
una unitaria de Haar sobre todo el registro. Mismo protocolo que el exp. 004: L = 8, δ = 0,02, pruebas locales,
objetivo Z⊗…⊗Z, atacante mixto-unitario (en k = 1, SDP general, exacta por R2).

Reanudable: guarda el JSON tras cada fila y salta las filas ya hechas (el ordenador se apaga a menudo).
Uso: python -W ignore ladrillo.py --n 3 --ruidos local amortiguamiento global --ps 0.05 0.1 --salida r_n3.json
"""
import argparse, json, os, sys, time
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "..", "qguard"))
from qguard.circuito import circuito_ladrillo, dano_en_capa
from qguard.paulis import pruebas_locales

ap = argparse.ArgumentParser()
ap.add_argument("--n", type=int, nargs="+", required=True)
ap.add_argument("--ruidos", nargs="+", default=["local", "amortiguamiento"])
ap.add_argument("--ps", type=float, nargs="+", default=[0.05, 0.1])
ap.add_argument("--semillas", type=int, nargs="+", default=[1, 2, 3])
ap.add_argument("--L", type=int, default=8)
ap.add_argument("--delta", type=float, default=0.02)
ap.add_argument("--ks", type=int, nargs="*", default=None)
ap.add_argument("--salida", required=True)
a = ap.parse_args()
filas = json.load(open(a.salida))["filas"] if os.path.exists(a.salida) else []
hechos = {(f["n"], f["ruido"], f["p"], f["semilla"], f["k"]) for f in filas}
for n in a.n:
    ks = a.ks or list(range(1, a.L + 1))
    for ruido in a.ruidos:
        for p in a.ps:
            for s in a.semillas:
                sem = 100 * n + s
                c = circuito_ladrillo(n, a.L, sem, ruido=ruido, p=p)
                for k in ks:
                    if (n, ruido, p, sem, k) in hechos:
                        continue
                    t = time.time()
                    r = dano_en_capa(c, k, "Z" * n, pruebas_locales(n), a.delta, "general" if k == 1 else "mixto")
                    f = {"n": n, "ruido": ruido, "p": p, "semilla": sem, "k": k, "D_mixto": r.valor,
                         "seg": time.time() - t, "incidencias": len(r.incidencias)}
                    filas.append(f)
                    print(json.dumps(f), flush=True)
                    json.dump({"L": a.L, "delta": a.delta, "tipo": "ladrillo", "filas": filas},
                              open(a.salida, "w"), indent=1)
