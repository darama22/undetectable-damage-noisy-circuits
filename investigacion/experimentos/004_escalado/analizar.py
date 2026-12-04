"""Resume los JSON de escalado.py: D(L)/D(1) por n, ruido y p; figura."""
import glob, json, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

AQUI = os.path.dirname(os.path.abspath(__file__))
filas = []
for f in glob.glob(os.path.join(AQUI, "r_*.json")):
    d = json.load(open(f)); L = d["L"]; filas += d["filas"]
res = {}
for n in sorted({f["n"] for f in filas}):
    for ruido in ("local", "amortiguamiento"):
        for p in (0.05, 0.1):
            cs = []
            for s in sorted({f["semilla"] for f in filas if f["n"] == n}):
                D = {f["k"]: f["D_mixto"] for f in filas if (f["n"], f["ruido"], f["p"], f["semilla"]) == (n, ruido, p, s)}
                if 1 in D and L in D:
                    cs.append(D[L] / D[1])
            if cs:
                res[f"n{n}_{ruido}_p{p}"] = {"cocientes": cs, "media": float(np.mean(cs)), "min": min(cs), "max": max(cs)}
                print(f"n={n} {ruido:15s} p={p}: D({L})/D(1) = {np.round(cs, 3).tolist()}  media {np.mean(cs):.3f}")
json.dump(res, open(os.path.join(AQUI, "resumen.json"), "w"), indent=2)

fig, axs = plt.subplots(1, 2, figsize=(10, 4), sharey=True)
for ax, p in zip(axs, (0.05, 0.1)):
    for ruido, col in (("local", "#1b64be"), ("amortiguamiento", "#c0392b")):
        ns = [n for n in (2, 3, 4) if f"n{n}_{ruido}_p{p}" in res]
        m = [res[f"n{n}_{ruido}_p{p}"]["media"] for n in ns]
        lo = [res[f"n{n}_{ruido}_p{p}"]["min"] for n in ns]; hi = [res[f"n{n}_{ruido}_p{p}"]["max"] for n in ns]
        ax.errorbar(ns, m, yerr=[np.array(m) - lo, np.array(hi) - m], marker="o", color=col, capsize=4, lw=2, label=ruido)
    ax.axhline(1, color="gray", ls="--", lw=1, label="global (Lema 1)")
    ax.set_title(f"p = {p}"); ax.set_xlabel("número de cúbits n"); ax.set_xticks([2, 3, 4]); ax.grid(alpha=0.25)
axs[0].set_ylabel(f"D(L)/D(1), L = {L}  (media, rango de 3 circuitos)")
axs[0].legend(frameon=False, fontsize=9)
fig.suptitle("¿Cuánto más daño indetectable si se ataca en la última capa que en la primera?", fontsize=11)
fig.tight_layout(); fig.savefig(os.path.join(AQUI, "figura_escalado.png"), dpi=150)
