"""Figura del exp. 013: daño medio en la capa más dañina (de 1, L/2, L) con pruebas locales y con correlaciones gratis."""
import json, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
r = json.load(open(os.path.join(AQUI, "resumen.json")))
ruidos = [("ninguno", "sin ruido"), ("local", "despolarizante local"), ("t1t2", "tipo IBM Heron (T1+T2+puerta)")]
Ls = [10, 50, 200]
fig, axs = plt.subplots(1, 3, figsize=(11, 3.6), sharey=True)
for ax, L in zip(axs, Ls):
    x = np.arange(len(ruidos))
    loc = [max(r[f"{c}_{L}"]["locales"]) for c, _ in ruidos]
    gra = [max(r[f"{c}_{L}"]["gratis"]) for c, _ in ruidos]
    ax.bar(x - 0.2, loc, 0.4, label="solo pruebas locales", color="#c0504d")
    ax.bar(x + 0.2, gra, 0.4, label="+ correlaciones gratis", color="#4f81bd")
    ax.set_xticks(x); ax.set_xticklabels(["sin\nruido", "despol.\nlocal", "Heron\nT1+T2"])
    ax.set_title(f"L = {L} capas"); ax.grid(axis="y", alpha=0.3)
axs[0].set_ylabel("máximo daño indetectable en ⟨ZZZ⟩\n(capa peor, media de 5 circuitos)")
axs[2].legend(loc="upper right", fontsize=8)
fig.suptitle("3 cúbits, circuitos en ladrillo, δ = 0,02: las pruebas pesan más que la capa o el tipo de ruido", fontsize=10)
fig.tight_layout()
fig.savefig(os.path.join(AQUI, "figura_r13.png"), dpi=150)
print("ok")
