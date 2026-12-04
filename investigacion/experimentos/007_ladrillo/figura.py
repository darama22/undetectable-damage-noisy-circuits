"""Figura del exp. 007: D(8)/D(1) con p = 0,1, circuitos en ladrillo frente a Haar (exp. 004)."""
import json, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
AQUI = os.path.dirname(os.path.abspath(__file__))
r = json.load(open(os.path.join(AQUI, "resumen.json")))
fig, axs = plt.subplots(1, 2, figsize=(10, 4), sharey=True)
for ax, tipo, clave in ((axs[0], "Haar sobre todo el registro (exp. 004)", "media_haar"), (axs[1], "ladrillo de puertas de 1 y 2 cúbits (exp. 007)", "media")):
    for ruido, col in (("local", "#1f5fbf"), ("amortiguamiento", "#c0392b"), ("global", "#888888")):
        xs, ys = [], []
        for n in (2, 3, 4):
            e = r.get(str((n, ruido, 0.1)))
            v = (e or {}).get(clave) if ruido != "global" else (1.0 if e or n == 4 else None)
            if v is not None:
                xs.append(n); ys.append(v)
        ax.plot(xs, ys, "o-" if ruido != "global" else "--", color=col, label=ruido)
    ax.set_title(tipo, fontsize=10); ax.set_xticks([2, 3, 4]); ax.set_xlabel("número de cúbits n"); ax.grid(alpha=.3)
axs[0].set_ylabel("D(8)/D(1), media de 3 circuitos, p = 0,1"); axs[1].legend()
fig.suptitle("¿Cuánto más daño indetectable atacando en la última capa? Depende de la estructura del circuito")
fig.tight_layout(); fig.savefig(os.path.join(AQUI, "figura_ladrillo.png"), dpi=150)
