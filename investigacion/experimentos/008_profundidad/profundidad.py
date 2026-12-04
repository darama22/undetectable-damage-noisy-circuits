"""
Experimento 008 (iteración 12): prueba de H13. ¿Baja D(L)/D(1) con ruido local cuando el circuito en ladrillo se hace
más profundo (mezcla más)? Referencia: capas de Haar sobre todo el registro con los mismos L.
n = 3, p = 0,1, δ = 0,02, pruebas locales, objetivo ZZZ, atacante mixto (k = 1: SDP general, exacta por R2).
Reanudable (guarda tras cada fila y salta lo hecho).
Uso: python -W ignore profundidad.py --tipo ladrillo --ruido local --Ls 8 16 24 --salida r_ladrillo_local.json
"""
import argparse, json, os, sys, time
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "..", "qguard"))
from qguard.circuito import circuito_ladrillo, circuito_aleatorio, dano_en_capa
from qguard.paulis import pruebas_locales
from qguard.recomendar import cota_sin_pruebas

ap = argparse.ArgumentParser()
ap.add_argument("--tipo", choices=["ladrillo", "haar"], required=True)
ap.add_argument("--ruido", required=True)
ap.add_argument("--Ls", type=int, nargs="+", default=[8, 16, 24])
ap.add_argument("--n", type=int, default=3)
ap.add_argument("--p", type=float, default=0.1)
ap.add_argument("--semillas", type=int, nargs="+", default=[1, 2, 3, 4, 5])
ap.add_argument("--delta", type=float, default=0.02)
ap.add_argument("--salida", required=True)
a = ap.parse_args()
gen = circuito_ladrillo if a.tipo == "ladrillo" else circuito_aleatorio
filas = json.load(open(a.salida))["filas"] if os.path.exists(a.salida) else []
hechos = {(f["L"], f["semilla"], f["k"]) for f in filas}
for L in a.Ls:
    for s in a.semillas:
        sem = 1000 * L + 100 * a.n + s
        c = gen(a.n, L, sem, ruido=a.ruido, p=a.p)
        for k in (1, L // 2, L):
            if (L, sem, k) in hechos:
                continue
            t = time.time()
            r = dano_en_capa(c, k, "Z" * a.n, pruebas_locales(a.n), a.delta, "general" if k == 1 else "mixto")
            f = {"tipo": a.tipo, "ruido": a.ruido, "n": a.n, "p": a.p, "L": L, "semilla": sem, "k": k,
                 "D_mixto": r.valor, "T_mu": cota_sin_pruebas(c, "Z" * a.n, k), "seg": time.time() - t,
                 "incidencias": len(r.incidencias)}
            filas.append(f)
            print(json.dumps(f), flush=True)
            json.dump({"delta": a.delta, "filas": filas}, open(a.salida, "w"), indent=1)
