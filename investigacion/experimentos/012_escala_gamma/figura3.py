"""Figura 3 del paper (it. 29): meseta del daño en la última capa frente a γ (amortiguamiento por capa), log-log, con y sin
error despolarizante de puerta (p_dep = 5γ), Haar y ladrillo; recta de pendiente 1/2 como guía y valor de Heron
(γ ≈ 4e-4) extrapolado. Con p_dep = 5γ los puntos γ ≥ 0,03 (error de puerta ≥ 0,15 por capa) van huecos: fuera
del ajuste. Datos: resumen.json (exp. 012)."""
import json, os
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
AQUI = os.path.dirname(os.path.abspath(__file__))
r = json.load(open(os.path.join(AQUI, "resumen.json")))
fig, ax = plt.subplots(figsize=(6, 4.3))
estilo = {"ladrillo_c0": ("#4f81bd", "o", "ladrillo, sin error de puerta"), "haar_c0": ("#9bbb59", "s", "Haar, sin error de puerta"),
          "ladrillo_c5": ("#c0504d", "o", "ladrillo, p_dep = 5γ"), "haar_c5": ("#f79646", "s", "Haar, p_dep = 5γ")}
for k, (col, m, et) in estilo.items():
    v = r[k]
    g, D = v["gammas"], v["D"]
    if k.endswith("c5"):  # γ ≥ 0,03 con p_dep = 5γ: error de puerta ≥ 0,15 por capa, fuera del ajuste (README)
        ax.loglog(g[:3], D[:3], m + ":", color=col, ms=5, mfc="white")
        g, D = g[2:], D[2:]
    ax.loglog(g, D, m + "-", color=col, ms=5, label=f"{et} (α = {v['alfa_bajo']:.2f}, 3 γ menores)")
    ax.scatter([4e-4], [v["extrapolacion_4e-4"]], color=col, marker="*", s=90, zorder=4)
g = np.array([4e-4, 0.1]); ax.loglog(g, 0.0217 * np.sqrt(g / 0.001), ":", color="grey", label="pendiente 1/2 (guía)")
ax.axhline(0.02, color="k", lw=0.8, ls="--"); ax.text(1.1e-3, 0.0215, "δ = 0,02", fontsize=8)
ax.axvline(4e-4, color="grey", lw=0.6); ax.text(4.3e-4, 0.15, "Heron\n(γ ≈ 4·10⁻⁴,\nextrapolado ★)", fontsize=7)
ax.set_xlabel("γ (amortiguamiento por capa)"); ax.set_ylabel("daño de un ataque en la última capa (meseta)")
ax.set_title("La meseta no unital escala como √γ (n = 3, ZZZ)", fontsize=10)
ax.grid(alpha=0.3, which="both"); ax.legend(fontsize=7, loc="lower right")
fig.tight_layout(); fig.savefig(os.path.join(AQUI, "figura3.png"), dpi=150); print("ok")
