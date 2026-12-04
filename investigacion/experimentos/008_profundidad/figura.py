"""Figura del exp. 008: D(1) y D(L) medios frente a la profundidad L (n = 3, p = 0,1), escala logarítmica, con la cota del Lema 3."""
import json, math, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
AQUI = os.path.dirname(os.path.abspath(__file__))
r = json.load(open(os.path.join(AQUI, "resumen.json")))
Ls = [8, 16, 24]
fig, axs = plt.subplots(1, 2, figsize=(10, 4), sharey=True)
for ax, tipo in zip(axs, ("haar", "ladrillo")):
    for ruido, col in (("local", "#1f5fbf"), ("amortiguamiento", "#c0392b")):
        ax.plot(Ls, [r[f"{tipo}_{ruido}_{L}"]["DL"] for L in Ls], "o-", color=col, label=f"{ruido}: ataque en la última capa")
        ax.plot(Ls, [r[f"{tipo}_{ruido}_{L}"]["D1"] for L in Ls], "s--", color=col, alpha=.6, label=f"{ruido}: ataque en la primera capa")
    ax.plot(Ls, [2 * 0.9 ** L * math.sqrt(7) for L in Ls], ":", color="k", label="cota del Lema 3 (ruido local)")
    ax.set_yscale("log"); ax.set_xticks(Ls); ax.set_xlabel("profundidad L"); ax.grid(alpha=.3)
    ax.set_title("capas de Haar sobre todo el registro" if tipo == "haar" else "ladrillo de puertas de 1 y 2 cúbits", fontsize=10)
axs[0].set_ylabel("daño máximo indetectable (media de 5 circuitos)"); axs[1].legend(fontsize=7)
fig.suptitle("Con ruido local el daño se apaga con la profundidad; con amortiguamiento, atacando al final, no (n = 3, p = 0,1)", fontsize=10)
fig.tight_layout(); fig.savefig(os.path.join(AQUI, "figura_profundidad.png"), dpi=150)
