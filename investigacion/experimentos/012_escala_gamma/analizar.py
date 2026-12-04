"""Resumen del exp. 012: meseta D(L) media por tipo, c y γ; ¿se alcanzó la meseta (L = 5/… frente a 10/…)?;
ajuste log-log D ∝ γ^α y ‖ρ_L − I/d‖₁ ∝ γ^β; extrapolación a γ = 4·10⁻⁴ (IBM Heron)."""
import glob, json, os
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
filas = []
for f in glob.glob(os.path.join(AQUI, "r_*.json")):
    filas += json.load(open(f))["filas"]
res = {}
for tipo in ("ladrillo", "haar"):
    for c in (0.0, 5.0):
        print(f"--- {tipo}, p_dep/γ = {c:g}")
        gs, ds, di = [], [], []
        for g in sorted({f["gamma"] for f in filas}, reverse=True):
            m = {mult: [f for f in filas if (f["tipo"], f["c"], f["gamma"], f["mult"]) == (tipo, c, g, mult)] for mult in (5, 10)}
            if not m[5] or not m[10]:
                continue
            d5, d10 = np.mean([f["D_L"] for f in m[5]]), np.mean([f["D_L"] for f in m[10]])
            dist = np.mean([f["dist_I"] for f in m[10]])
            gs.append(g); ds.append(d10); di.append(dist)
            print(f"  γ = {g:<6} L = {m[10][0]['L']:>5}: D = {d10:.4f} (con L/2: {d5:.4f}; cambio {100*(d10-d5)/d5:+.0f} %)  ‖ρ−I/d‖₁ = {dist:.4f}")
        a, b = np.polyfit(np.log(gs), np.log(ds), 1)
        a2, _ = np.polyfit(np.log(gs), np.log(di), 1)
        a_bajo, b_bajo = np.polyfit(np.log(gs[-3:]), np.log(ds[-3:]), 1)      # solo los 3 γ más pequeños
        ext = float(np.exp(b_bajo) * 4e-4 ** a_bajo)
        print(f"  ajuste D ∝ γ^α: α = {a:.2f} (todos), {a_bajo:.2f} (3 γ más pequeños); ‖ρ−I/d‖₁ ∝ γ^{a2:.2f}; "
              f"extrapolación a γ = 4e-4: D ≈ {ext:.4f}")
        res[f"{tipo}_c{c:g}"] = {"gammas": gs, "D": ds, "dist_I": di, "alfa": float(a), "alfa_bajo": float(a_bajo),
                                 "beta": float(a2), "extrapolacion_4e-4": ext}
json.dump(res, open(os.path.join(AQUI, "resumen.json"), "w"), indent=1)
