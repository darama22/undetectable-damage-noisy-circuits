"""Evaluación honesta de la capacidad 3 (iteración 8): reducción del peor daño con la recomendación de qguard
frente a (a) no hacer nada y (b) añadir una prueba de peso 2 elegida al azar (media sobre todas las candidatas,
datos del experimento 005). 18 circuitos de 2 cúbits (3 ruidos × 2 p × 3 semillas), L = 8, δ = 0,02."""
import json, os, sys, time
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, ".."))
from qguard.circuito import circuito_aleatorio
from qguard.recomendar import recomendar
EXP5 = os.path.join(AQUI, "..", "..", "investigacion", "experimentos", "005_defensa")
filas = []; t0 = time.time()
for ruido in ("global", "local", "amortiguamiento"):
    for p in (0.05, 0.1):
        d = json.load(open(os.path.join(EXP5, f"r_n2_{ruido}_{p}.json")))["por_semilla"]
        for s in ("1", "2", "3"):
            base = d[s]["base"]["max"]
            azar = np.mean([v["max"] for k, v in d[s].items() if k.startswith("+") and "|" not in k])
            mejor_unica = min(v["max"] for k, v in d[s].items() if k.startswith("+") and "|" not in k)
            r = recomendar(circuito_aleatorio(2, 8, int(s), ruido=ruido, p=p), "ZZ", delta=0.02, max_extra=1)
            filas.append({"ruido": ruido, "p": p, "semilla": int(s), "base": base, "azar_1_prueba": float(azar),
                          "mejor_1_prueba": mejor_unica, "gratis": r["pasos"][1]["peor_dano"],
                          "qguard_gratis_mas_1": r["peor_dano_final"], "prueba_extra": r["pasos"][-1]["pruebas_anadidas"],
                          "shots_qguard": r["pasos"][-1]["shots_totales"], "shots_base": r["pasos"][0]["shots_totales"]})
red = lambda k: 100 * np.mean([1 - f[k] / f["base"] for f in filas])
res = {"filas": filas, "reduccion_media_%": {k: red(k) for k in ("azar_1_prueba", "mejor_1_prueba", "gratis", "qguard_gratis_mas_1")},
       "seg": time.time() - t0}
json.dump(res, open(os.path.join(AQUI, "capacidad3.json"), "w"), indent=2, default=float)
print({k: round(v, 1) for k, v in res["reduccion_media_%"].items()}, f"{res['seg']:.0f}s")
