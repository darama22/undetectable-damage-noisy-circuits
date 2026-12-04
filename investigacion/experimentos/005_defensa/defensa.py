"""
Experimento 005 (iteración 7): defensa H5. ¿Cuánto baja el peor daño max_k D(k) al añadir a las pruebas locales
una prueba de correlación? ¿Cuál es la mejor? ¿Cuánto cuesta en shots?

Conjuntos de pruebas comparados (objetivo O = Z⊗…⊗Z, que nunca se usa como prueba):
  base       : X, Y, Z de cada cúbit (3 ajustes de medida: todo-X, todo-Y, todo-Z)
  gratis     : base + correlaciones del mismo tipo que salen de esos 3 ajustes sin medir nada nuevo
               (XX, YY para n = 2; XXI, XIX, IXX, YY.., ZZI, ZIZ, IZZ para n = 3) → coste 0 shots extra
  base+P     : base + una sola Pauli de peso 2 P (cada candidata)
  base+P (presupuesto fijo): si P necesita un 4.º ajuste, con el mismo total de shots cada ajuste recibe 3/4 de los
               shots y todas las tolerancias crecen ×√(4/3) (δ ∝ 1/√shots).
Uso: python defensa.py --n 2 --ruido amortiguamiento --p 0.1 --semillas 1 2 3 --L 8 --salida r.json
"""
import argparse, itertools, json, os, sys, time
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "..", "qguard"))
from qguard.circuito import circuito_aleatorio, dano_en_capa
from qguard.paulis import pruebas_locales

def peso2(n):
    out = []
    for i, j in itertools.combinations(range(n), 2):
        for a, b in itertools.product("XYZ", repeat=2):
            s = ["I"] * n; s[i] = a; s[j] = b; out.append("".join(s))
    return out

def gratis(n):
    return [P for P in peso2(n) if len(set(P.replace("I", ""))) == 1]

ap = argparse.ArgumentParser()
ap.add_argument("--n", type=int, required=True); ap.add_argument("--ruido", required=True)
ap.add_argument("--p", type=float, default=0.1); ap.add_argument("--semillas", type=int, nargs="+", default=[1])
ap.add_argument("--L", type=int, default=8); ap.add_argument("--delta", type=float, default=0.02)
ap.add_argument("--salida", required=True)
a = ap.parse_args()
n, O = a.n, "Z" * a.n
base = pruebas_locales(n)
cands = [P for P in peso2(n) if P != O]
conj = {"base": (base, a.delta), "gratis": (base + [P for P in gratis(n) if P != O], a.delta)}
for P in cands:
    conj["+" + P] = (base + [P], a.delta)
    if P not in gratis(n):
        conj["+" + P + "|presupuesto"] = (base + [P], a.delta * (4 / 3) ** 0.5)
res = {"n": n, "ruido": a.ruido, "p": a.p, "L": a.L, "delta": a.delta, "por_semilla": {}}
t0 = time.time()
for s in a.semillas:
    c = circuito_aleatorio(n, a.L, s, ruido=a.ruido, p=a.p)
    r = {}
    for nombre, (pr, dl) in conj.items():
        Dk = [dano_en_capa(c, k, O, pr, dl, "general" if k == 1 else "mixto").valor for k in range(1, a.L + 1)]
        r[nombre] = {"D_k": Dk, "max": max(Dk), "capa_peor": Dk.index(max(Dk)) + 1}
    res["por_semilla"][str(s)] = r
    print(f"semilla {s}: base {r['base']['max']:.4f}  gratis {r['gratis']['max']:.4f}  "
          f"mejor única {min((v['max'], k) for k, v in r.items() if k.startswith('+') and '|' not in k)}  ({time.time()-t0:.0f}s)", flush=True)
    json.dump(res, open(a.salida, "w"), indent=1)
