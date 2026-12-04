"""Intento de romper el exp. 016: el atajo 'pruebas reescaladas η_M·M sobre el estado ideal' debe coincidir con la
simulación real en qguard (circuito = QAOA compilado en una capa + L capas identidad, ruido en cada capa, ataque en k = 1
antes del primer ruido, D_crudo / η_objetivo). Casos: triángulo y camino de 4, global y local, pruebas gratis, L = 50."""
import json, os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
from mitigacion import *
from qguard.circuito import dano_en_capa
F = json.load(open(os.path.join(AQUI, "r_mitigacion.json")))["filas"]
peor = 0
for nombre in ("triangulo_p1", "camino4_p1"):
    hacer, obj, n = ESTADOS[nombre]
    c0 = hacer(); U = np.eye(2 ** n, dtype=complex)
    for G in c0.puertas:
        U = G @ U
    pr = pruebas_locales(n) + correlaciones_gratis(n, obj)
    for ruido in ("global", "local"):
        c = Circuito([U] + [np.eye(2 ** n)] * 49, ruido=ruido, p=P)  # 50 capas de ruido tras el ataque
        Draw = dano_en_capa(c, 1, obj, pr, DELTA, "mixto").valor
        corr = Draw / eta(obj.split("+")[0], 50, ruido)
        atajo = [f["D_corr"] for f in F if (f["estado"], f["ruido"], f["pruebas"], f["L"]) == (nombre, ruido, "gratis", 50)][0]
        peor = max(peor, abs(corr - atajo))
        print(f"{nombre} {ruido}: simulación D_crudo/η = {corr:.4f}, atajo = {atajo:.4f}")
print(f"máx diferencia: {peor:.1e}")
