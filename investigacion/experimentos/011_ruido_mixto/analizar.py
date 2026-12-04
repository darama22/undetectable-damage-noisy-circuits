"""Resumen del exp. 011: D(L) medio por p_dep/γ y L; comparación de la meseta con z* = punto fijo de un cúbit."""
import glob, json, os
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
filas = []
for f in glob.glob(os.path.join(AQUI, "r_c*.json")):
    filas += json.load(open(f))["filas"]
res = {}
print("p_dep/γ | D(L) medio, L = 25 / 50 / 100 / 200 | ‖ρ_L−I/d‖₁ (L = 200) | z* | D(200)/D(200, c=0) | z*/z*(c=0)")
base = None
for c in sorted({f["c"] for f in filas}):
    g, pd = 0.02, c * 0.02
    z = (1 - pd) * g / (1 - (1 - pd) * (1 - g))      # punto fijo de ⟨Z⟩ de un cúbit con amortiguamiento + despolarizante
    m = {L: np.mean([f["D_L"] for f in filas if f["c"] == c and f["L"] == L]) for L in (25, 50, 100, 200)}
    rng = {L: (min(f["D_L"] for f in filas if f["c"] == c and f["L"] == L), max(f["D_L"] for f in filas if f["c"] == c and f["L"] == L)) for L in (25, 50, 100, 200)}
    di = np.mean([f["dist_I"] for f in filas if f["c"] == c and f["L"] == 200])
    if c == 0:
        base = (m[200], z)
    res[str(c)] = {"D_L": {str(L): float(v) for L, v in m.items()}, "rango": {str(L): v for L, v in rng.items()},
                   "dist_I_200": float(di), "z_fijo": float(z)}
    print(f"{c:4} | " + " / ".join(f"{m[L]:.4f}" for L in m) + f" | {di:.3f} | {z:.3f} | {m[200]/base[0]:.3f} | {z/base[1]:.3f}")
json.dump(res, open(os.path.join(AQUI, "resumen.json"), "w"), indent=1)
