"""
Experimento 004 (iteración 6): ¿se mantiene con 4 cúbits que el amortiguamiento favorezca atacar tarde (H2)
y que lo haga más que el ruido local (H9)? Mismo L para todos los n.

Uso:  python escalado.py --n 2 3 --ruidos local amortiguamiento --ps 0.05 0.1 --semillas 1 2 3 --L 8 --salida r.json
      (k = 1..L por defecto; --ks 1 4 8 para 4 cúbits, por coste)
En k = 1 el estado es puro y, por R2, mixto = general: se usa la SDP "general" (más rápida y estable), exacta.
"""
import argparse, json, os, sys, time
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "..", "qguard"))
from qguard.circuito import circuito_aleatorio, dano_en_capa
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
filas = []
for n in a.n:
    ks = a.ks or list(range(1, a.L + 1))
    for ruido in a.ruidos:
        for p in a.ps:
            for s in a.semillas:
                c = circuito_aleatorio(n, a.L, 100 * n + s, ruido=ruido, p=p)
                for k in ks:
                    t = time.time()
                    r = dano_en_capa(c, k, "Z" * n, pruebas_locales(n), a.delta, "general" if k == 1 else "mixto")
                    f = {"n": n, "ruido": ruido, "p": p, "semilla": 100 * n + s, "k": k, "D_mixto": r.valor,
                         "seg": time.time() - t, "incidencias": len(r.incidencias)}
                    filas.append(f)
                    print(json.dumps(f), flush=True)
                    json.dump({"L": a.L, "delta": a.delta, "filas": filas}, open(a.salida, "w"), indent=1)
