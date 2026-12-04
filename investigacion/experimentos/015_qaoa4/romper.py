"""Intento de romper el exp. 015.
(1) Lema 2 (cota sin pruebas, canal general) en todas las filas; (2) cota del Lema 4 ≥ daño con gratis;
(3) hueco mixto/general: SDP mixta exacta en las filas con estado mezcla y pruebas gratis de p = 1 (Heron);
(4) ciclo de 4, p = 2: ¿el estado honesto es un 'gato' (|0101⟩ + |1010⟩)/√2? ¿Lo distinguen TODAS las correlaciones
gratis (cualquier peso, de los tres ajustes) del estado (|0000⟩ + |1111⟩)/√2, que tiene C = +4?"""
import itertools, json, os, sys, time
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
from qaoa4 import *
from qguard.recomendar import cota_sin_pruebas
D = json.load(open(os.path.join(AQUI, "r_qaoa4.json")))
circ = lambda g, p, r: Circuito(capas_qaoa(g, np.array(D["angulos"][f"{g}_p{p}"]["angulos"])), **RUIDOS[r])
cache = {}
v2 = 0
for f in D["filas"]:
    key = (f["grafo"], f["p"], f["ruido"])
    if key not in cache:
        cache[key] = circ(*key)
    c = cache[key]
    v2 += f["D"] > cota_sin_pruebas(c, objetivo(f["grafo"]), f["k"], "general") + 1e-5
print(f"(1) Lema 2: {v2}/{len(D['filas'])} violaciones")
v4 = sum(f["D"] > D["info"][f"{f['grafo']}_p{f['p']}_{f['ruido']}"]["cota4"] + 1e-5 for f in D["filas"] if f["pruebas"] == "gratis")
print(f"(2) Lema 4: {v4}/{len(D['filas'])//2} violaciones")
if "--hueco" in sys.argv:  # la SDP mixta con 4 cúbits y estado mezcla es lenta: solo CLARABEL, sin respaldo
    import cvxpy as cp
    from qguard.dano import dano_maximo
    import qguard.dano as qd
    def solo_clarabel(prob, inc):
        prob.solve(solver=cp.CLARABEL); inc.append({"clarabel": prob.status}); return float(prob.value)
    qd._resolver = solo_clarabel
    for g in GRAFOS:
        c = cache[(g, 1, "heron")]
        for k in (c.L // 2, c.L):
            t = time.time()
            r = dano_en_capa(c, k, objetivo(g), PRUEBAS(g)["gratis"], 0.02, "mixto")
            gen = [f["D"] for f in D["filas"] if (f["grafo"], f["p"], f["ruido"], f["k"], f["pruebas"]) == (g, 1, "heron", k, "gratis")][0]
            print(f"(3) {g} p=1 heron k={k}: mixto {r.valor:.4f} {[x['clarabel'] for x in r.incidencias]}  general {gen:.4f}  "
                  f"hueco {gen - r.valor:.4f} ({time.time()-t:.0f} s)", flush=True)
c = cache[("ciclo4", 2, "ninguno")]
psi = c.estado_ideal_final()
gato = np.zeros(16); gato[0b0101] = gato[0b1010] = 1 / np.sqrt(2)
print(f"(4) fidelidad con (|0101⟩+|1010⟩)/√2: {np.real(gato @ psi @ gato):.4f}")
v = np.zeros(16); v[0] = v[15] = 1 / np.sqrt(2); sig = np.outer(v, v)
todas = []
for letra in "XYZ":
    for sop in itertools.product([0, 1], repeat=4):
        if any(sop):
            todas.append("".join(letra if b else "I" for b in sop))
obj = objetivo("ciclo4")
todas = [P for P in todas if P not in obj.split("+")]
dif = max(abs(np.trace(pauli(P) @ (sig - psi)).real) for P in todas)
print(f"    {len(todas)} correlaciones gratis de cualquier peso: máx |diferencia| = {dif:.2e}; "
      f"⟨C⟩ pasa de {np.trace(observable(obj) @ psi).real:+.3f} a {np.trace(observable(obj) @ sig).real:+.3f}")
