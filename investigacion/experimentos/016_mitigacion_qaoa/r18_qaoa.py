"""Iteración 37: R18 con QAOA, a partir de los datos del exp. 016 (sin recalcular). Con ruido despolarizante local (unital,
el reescalado es válido) la señal del objetivo C = Σ ZZ (peso 2) que queda tras L capas es η_C = (1−p)^{2L}, p = 0,01.
La reducción del peor daño con las correlaciones gratis ("ventaja_gratis") es la misma en crudo y corregida (las dos
cantidades se dividen por el mismo η_C). Se compara con el exp. 017 (circuitos aleatorios, 3 cúbits)."""
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
r = json.load(open(os.path.join(AQUI, "resumen.json")))
out = {}
print("estado (ruido local)   " + "  ".join(f"L={L:<3d}" for L in r["triangulo_p1|local"]["L"]))
print("señal que queda η_C    " + "  ".join(f"{(0.99) ** (2 * L):.3f}" for L in r["triangulo_p1|local"]["L"]))
for k, v in r.items():
    if not k.endswith("|local"):
        continue
    out[k] = {"L": v["L"], "eta": [0.99 ** (2 * L) for L in v["L"]], "reduccion": v["ventaja_gratis"]}
    print(f"{k.replace('|local',''):22s} " + "  ".join(f"{100*x:5.0f}%" for x in v["ventaja_gratis"]))
json.dump(out, open(os.path.join(AQUI, "r18_qaoa.json"), "w"), indent=1)
