"""Intento de romper el exp. 007: (a) ¿respeta cada D la cota sin pruebas del Lema 2? (b) mecanismo: palanca amp(O_k)
y pureza de ρ_k en k = 1 y k = L, ladrillo frente a Haar (mismas semillas que exp. 004), p = 0,1."""
import glob, json, os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "..", "qguard"))
from qguard.circuito import circuito_ladrillo, circuito_aleatorio
from qguard.paulis import pauli
from qguard.recomendar import cota_sin_pruebas

filas = []
for f in glob.glob(os.path.join(AQUI, "r_*.json")):
    filas += json.load(open(f))["filas"]
viol = 0
for r in filas:
    if r["k"] not in (1, 8):
        continue
    c = circuito_ladrillo(r["n"], 8, r["semilla"], r["ruido"], r["p"])
    T = cota_sin_pruebas(c, "Z" * r["n"], r["k"], "general" if r["k"] == 1 else "mixto")
    if r["D_mixto"] > T + 1e-5:
        viol += 1; print("VIOLA", r, T)
print(f"(a) violaciones de la cota del Lema 2: {viol} de {sum(r['k'] in (1, 8) for r in filas)}")

out = []
print("(b) n ruido semilla tipo | amp(O_1) amp(O_8) | pureza ρ_1 ρ_8 | T_mu(1) T_mu(8)")
for n in (3, 4):
    for ruido in ("local", "amortiguamiento"):
        for s in (1, 2, 3):
            for tipo, gen in (("ladrillo", circuito_ladrillo), ("haar", circuito_aleatorio)):
                c = gen(n, 8, 100 * n + s, ruido, 0.1)
                O = pauli("Z" * n)
                fila = {"n": n, "ruido": ruido, "semilla": 100 * n + s, "tipo": tipo}
                for k in (1, 8):
                    Ok = c.heisenberg(O, k); ev = np.linalg.eigvalsh(Ok); rho = c.estado_antes_del_ataque(k)
                    fila[f"amp{k}"] = float(ev[-1] - ev[0]); fila[f"pur{k}"] = float(np.trace(rho @ rho).real)
                    fila[f"T{k}"] = cota_sin_pruebas(c, O, k, "mixto")
                out.append(fila)
                print(n, ruido, 100 * n + s, tipo, "|", f"{fila['amp1']:.3f} {fila['amp8']:.3f}", "|",
                      f"{fila['pur1']:.3f} {fila['pur8']:.3f}", "|", f"{fila['T1']:.3f} {fila['T8']:.3f}")
json.dump({"violaciones": viol, "mecanismo": out}, open(os.path.join(AQUI, "romper.json"), "w"), indent=1)
