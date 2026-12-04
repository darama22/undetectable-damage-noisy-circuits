"""Figura del experimento 002: D(k) con 3 cúbits, ruido global (constante = fórmula) frente a local."""
import json
import os

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt

AQUI = os.path.dirname(os.path.abspath(__file__))
r = json.load(open(os.path.join(AQUI, "resultados.json")))
fig, axs = plt.subplots(1, 2, figsize=(11, 4.2), sharey=True)
colores = {0.05: "#1b64be", 0.2: "#c0392b"}
for ax, clave, tit in ((axs[0], "B_3cubits_global", "Ruido despolarizante global"),
                       (axs[1], "C_3cubits_local_control", "Ruido despolarizante local (control)")):
    for f in r[clave]["filas"]:
        if f["semilla"] != 11 or f["delta"] != 0.01:
            continue
        k = np.arange(1, len(f["D_k"]) + 1)
        c = colores[f["p"]]
        ax.plot(k, f["D_k"], marker="o", color=c, lw=2, label=f"SDP directa, p = {f['p']}")
        ax.axhline(f["formula_global"], color=c, ls="--", lw=1.2,
                   label=f"Lema 1: η^L·D0(δ/η^L), p = {f['p']}")
    ax.set_title(tit, fontsize=11)
    ax.set_xlabel("Capa del ataque k")
    ax.grid(alpha=0.25)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
axs[0].set_ylabel("Daño máximo indetectable |Δ⟨Z₁Z₂Z₃⟩|")
axs[0].legend(fontsize=8, frameon=False)
fig.suptitle("3 cúbits, L = 6, δ = 0,01, atacante mixto-unitario, semilla 11", fontsize=11)
fig.tight_layout()
fig.savefig(os.path.join(AQUI, "figura_lema1.png"), dpi=150)
print("ok")
