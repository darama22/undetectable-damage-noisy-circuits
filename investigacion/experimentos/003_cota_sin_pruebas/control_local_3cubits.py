"""Control de (f): mismos circuitos de 3 cúbits, mismas p y δ, con ruido despolarizante LOCAL y GLOBAL."""
import json, os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "..", "qguard"))
from qguard.circuito import circuito_aleatorio, dano_en_capa
from qguard.paulis import pruebas_locales
out = []
for ruido in ("local", "global"):
    for s in (11, 12):
        for p in (0.05, 0.1):
            c = circuito_aleatorio(3, 6, s, ruido=ruido, p=p)
            Dk = [dano_en_capa(c, k, "ZZZ", pruebas_locales(3), 0.02, "mixto").valor for k in range(1, 7)]
            out.append({"ruido": ruido, "semilla": s, "p": p, "D_k": Dk, "D6/D1": Dk[-1] / Dk[0]})
            print(f"{ruido} s={s} p={p}: D(k)={np.round(Dk,4).tolist()} D6/D1={Dk[-1]/Dk[0]:.2f}")
json.dump(out, open(os.path.join(AQUI, "control_local_3cubits.json"), "w"), indent=2)
