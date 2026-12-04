"""Cota por la identidad XX + YY + ZZ = 2·SWAP − I (por pareja). Como SWAP ≤ I, ⟨ZZ⟩ ≤ 1 − ⟨XX⟩ − ⟨YY⟩ en cualquier
estado; si las pruebas fijan XX e YY con tolerancia δ, el coste C = Σ ZZ solo puede subir
    ΔC ≤ Σ_aristas [1 − XX_h − YY_h − ZZ_h] + 6δ = Σ_aristas 2(1 − ⟨SWAP⟩_h) + 6δ,
y bajar como mucho hasta λ_min(C) = −1. Aquí ⟨·⟩_h son los valores honestos (con ruido) al final del circuito.
Se compara con el peor daño 'gratis' medido en cada fila de QAOA (sirve para ataques en cualquier capa: la cota solo
usa el estado final atacado)."""
import json, os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
from qaoa import *
D = json.load(open(os.path.join(AQUI, "r_qaoa.json")))
viol = 0; n = 0; out = {}
for p in "123":
    for ruido in RUIDOS:
        c = Circuito(capas_qaoa(np.array(D["angulos"][p]["angulos"])), **RUIDOS[ruido])
        rho = c.estado_antes_del_ataque(c.L)
        hon = lambda s: float(np.real(np.trace(c.heisenberg(pauli(s), c.L) @ rho)))
        pares = [("XXI", "YYI", "ZZI"), ("IXX", "IYY", "IZZ"), ("XIX", "YIY", "ZIZ")]
        holgura = sum(1 - hon(x) - hon(y) - hon(z) for x, y, z in pares)
        Ch = sum(hon(z) for _, _, z in pares)
        cota = max(holgura + 6 * 0.02, Ch + 1)
        Ds = [f["D"] for f in D["filas"] if f["circuito"] == f"qaoa_p{p}" and f["ruido"] == ruido and f["pruebas"] == "gratis"]
        n += len(Ds); viol += sum(d > cota + 1e-5 for d in Ds)
        out[f"p{p}_{ruido}"] = dict(cota=cota, subida=holgura + 0.12, bajada=Ch + 1, peor_D=max(Ds))
        print(f"qaoa_p{p} {ruido:9}: cota {cota:.3f} (subida {holgura + 0.12:.3f}, bajada {Ch + 1:.3f}); peor D gratis {max(Ds):.3f}")
print(f"violaciones: {viol}/{n}")
json.dump(out, open(os.path.join(AQUI, "cota_swap.json"), "w"), indent=1)
