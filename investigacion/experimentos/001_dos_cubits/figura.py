import json, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
colores = {0.01: "#84b9f3", 0.03: "#338ced", 0.05: "#1b64be", 0.1: "#0e3d7e"}
titulos = {"global": "Ruido despolarizante global", "local": "Ruido despolarizante local",
           "amortiguamiento": "Amortiguamiento (T1, no unital)"}
fig, axs = plt.subplots(1, 3, figsize=(14, 4.4), sharey=True)
for ax, r in zip(axs, ["global", "local", "amortiguamiento"]):
    d = json.load(open(f"barrido_{r}.json"))["datos"]
    k = np.arange(1, 21)
    for p, c in colores.items():
        M = np.array([[x["mixto"] for x in d if x["p"] == p and x["semilla"] == s] for s in range(1, 6)])
        ax.plot(k, M.mean(0), color=c, lw=2, marker="o", ms=4, label=f"p = {p}")
        ax.text(20.4, M.mean(0)[-1], f"p={p}", va="center", fontsize=8, color="#333")
    G = np.array([[x["general"] for x in d if x["p"] == 0.05 and x["semilla"] == s] for s in range(1, 6)])
    ax.plot(k, G.mean(0), color="#1b64be", lw=1.5, ls="--", label="canal general, p = 0.05")
    ax.set_title(titulos[r], fontsize=11)
    ax.set_xlabel("Capa del ataque k")
    ax.set_xticks([1, 5, 10, 15, 20]); ax.grid(alpha=0.25); ax.set_xlim(0.5, 22.5)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
axs[0].set_ylabel("Daño máximo indetectable  |Δ⟨Z₁Z₂⟩|")
h, l = axs[0].get_legend_handles_labels()
fig.legend(h, l, loc="lower center", ncol=5, fontsize=9, frameon=False)
fig.suptitle("2 cúbits, L = 20 capas, tolerancia δ = 0,02 en las 6 pruebas locales (media de 5 circuitos)", fontsize=11)
fig.tight_layout(rect=(0, 0.07, 1, 1))
fig.savefig("figura_dano_por_capa.png", dpi=160)
