"""Intento de romper el exp. 014: (1) cota del Lema 2 (sin pruebas) en todas las filas; (2) añadir pruebas nunca sube el
daño; (3) sensibilidad a δ en el peor caso de QAOA; (4) ¿el peor ataque gratis escala con δ (∝ δ ⇒ no es un fallo)?;
(5) el resultado no depende de que el atacante sea mixto: lo mismo con el canal general en la peor capa."""
import json, os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
from qaoa import *
from qguard.recomendar import cota_sin_pruebas
D = json.load(open(os.path.join(AQUI, "r_qaoa.json")))
F = D["filas"]
circ = {}
def hacer(nombre, ruido):
    if (nombre, ruido) not in circ:
        if nombre.startswith("qaoa"):
            circ[(nombre, ruido)] = Circuito(capas_qaoa(np.array(D["angulos"][nombre[-1]]["angulos"])), **RUIDOS[ruido])
        else:
            s = int(nombre.split("_s")[1]); circ[(nombre, ruido)] = circuito_ladrillo(3, 13, 14000 + s, **RUIDOS[ruido])
    return circ[(nombre, ruido)]
viol = 0; peor_exceso = -9
for f in F:
    c = hacer(f["circuito"], f["ruido"])
    cota = cota_sin_pruebas(c, C, f["k"], "general" if f["k"] == 1 else "mixto")
    peor_exceso = max(peor_exceso, f["D"] - cota); viol += f["D"] > cota + 1e-5
print(f"(1) Lema 2: {viol}/{len(F)} violaciones; máx D − cota = {peor_exceso:.2e}")
idx = {(f["circuito"], f["ruido"], f["k"], f["pruebas"]): f["D"] for f in F}
sube = [k for k in idx if k[3] == "gratis" and idx[k] > idx[k[:3] + ("locales",)] + 1e-5]
print(f"(2) gratis > locales en {len(sube)}/{len(F)//2} filas")
for p, k in ((1, 5), (3, 13)):
    c = hacer(f"qaoa_p{p}", "heron")
    for dl in (0.005, 0.01, 0.02, 0.05):
        loc = dano_en_capa(c, k, C, PRUEBAS["locales"], dl, "mixto").valor
        gra = dano_en_capa(c, k, C, PRUEBAS["gratis"], dl, "mixto").valor
        print(f"(3,4) qaoa_p{p} heron k={k} δ={dl}: locales {loc:.3f}  gratis {gra:.3f}  gratis/δ {gra/dl:.1f}  reducción {100*(1-gra/loc):.0f} %")
c = hacer("qaoa_p1", "heron")
for k in (3, 5):
    m = dano_en_capa(c, k, C, PRUEBAS["gratis"], 0.02, "mixto").valor
    g = dano_en_capa(c, k, C, PRUEBAS["gratis"], 0.02, "general").valor
    print(f"(5) qaoa_p1 heron k={k}: mixto {m:.3f}  canal general {g:.3f}")
