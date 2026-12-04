"""Figura 4 del paper (it. 29): daño sobre el valor corregido por reescalado, D₀(δ/(1−p)^L), frente a L (ruido global
p = 0,1, δ = 0,02), 10 estados ideales de 3 cúbits; línea discontinua = daño sin pruebas de cada estado. Datos:
corolario.json (it. 14)."""
import json, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
AQUI = os.path.dirname(os.path.abspath(__file__))
r = json.load(open(os.path.join(AQUI, "corolario.json")))
fig, ax = plt.subplots(figsize=(6, 4.3))
for s in r["series"]:
    col = "#4f81bd" if s["tipo"] == "haar" else "#c0504d"
    ax.plot(s["L"], s["D_corregido"], "o-", color=col, ms=3, lw=1)
    ax.hlines(s["sin_pruebas"], 0, 40, color=col, lw=0.6, ls="--", alpha=0.6)
ax.plot([], [], "o-", color="#4f81bd", label="capas de Haar (5 estados)")
ax.plot([], [], "o-", color="#c0504d", label="ladrillo (5 estados)")
ax.plot([], [], "--", color="grey", label="daño sin pruebas")
ax.set_xlabel(f"L (capas de ruido global, p = {r['p']})"); ax.set_ylabel("daño sobre el valor corregido")
ax.set_title(f"Corregir el ruido devuelve el daño (δ = {r['delta']}, n = 3, ZZZ)", fontsize=10)
ax.grid(alpha=0.3); ax.legend(fontsize=8, loc="lower right")
fig.tight_layout(); fig.savefig(os.path.join(AQUI, "figura4.png"), dpi=150); print("ok")
