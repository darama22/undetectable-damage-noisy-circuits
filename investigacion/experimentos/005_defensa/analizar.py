"""Resume los JSON de defensa.py: reducción del peor daño por conjunto de pruebas; figura."""
import glob, json, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

AQUI = os.path.dirname(os.path.abspath(__file__))
resumen = {}
for f in sorted(glob.glob(os.path.join(AQUI, "r_*.json"))):
    d = json.load(open(f))
    clave = f"n{d['n']}_{d['ruido']}_p{d['p']}"
    base = [v["base"]["max"] for v in d["por_semilla"].values()]
    grat = [v["gratis"]["max"] for v in d["por_semilla"].values()]
    nombres = [k for k in next(iter(d["por_semilla"].values())) if k.startswith("+")]
    medias = {k: float(np.mean([v[k]["max"] for v in d["por_semilla"].values()])) for k in nombres}
    unicas = {k: m for k, m in medias.items() if "|" not in k}
    mejor = min(unicas, key=unicas.get)
    mejor_por_sem = [min((v[k]["max"], k) for k in nombres if "|" not in k)[1] for v in d["por_semilla"].values()]
    pres = {k: m for k, m in medias.items() if "|" in k}
    mejor_pres = min(pres, key=pres.get) if pres else None
    resumen[clave] = {
        "base_max_medio": float(np.mean(base)), "gratis_max_medio": float(np.mean(grat)),
        "reduccion_gratis_%": 100 * (1 - np.mean(grat) / np.mean(base)),
        "mejor_unica": mejor, "mejor_unica_max_medio": unicas[mejor],
        "reduccion_mejor_unica_%": 100 * (1 - unicas[mejor] / np.mean(base)),
        "mejor_unica_por_semilla": mejor_por_sem,
        "peor_unica": max(unicas, key=unicas.get), "reduccion_peor_unica_%": 100 * (1 - max(unicas.values()) / np.mean(base)),
        "mejor_presupuesto_fijo": mejor_pres,
        "reduccion_mejor_presupuesto_fijo_%": 100 * (1 - pres[mejor_pres] / np.mean(base)) if pres else None,
        "semillas": len(base)}
    r = resumen[clave]
    print(f"{clave:28s} base {r['base_max_medio']:.3f} | gratis {r['gratis_max_medio']:.3f} (-{r['reduccion_gratis_%']:.0f}%) | "
          f"mejor única {mejor} {r['mejor_unica_max_medio']:.3f} (-{r['reduccion_mejor_unica_%']:.0f}%) por semilla {mejor_por_sem} | "
          f"peor única -{r['reduccion_peor_unica_%']:.0f}% | presup. fijo {mejor_pres} -{r['reduccion_mejor_presupuesto_fijo_%'] or 0:.0f}%")
json.dump(resumen, open(os.path.join(AQUI, "resumen.json"), "w"), indent=2)

claves = [k for k in resumen if k.startswith("n2")] + [k for k in resumen if k.startswith("n3")]
x = np.arange(len(claves)); w = 0.27
fig, ax = plt.subplots(figsize=(12, 4.5))
ax.bar(x - w, [resumen[k]["base_max_medio"] for k in claves], w, label="solo pruebas locales", color="#9aa5b1")
ax.bar(x, [resumen[k]["mejor_unica_max_medio"] for k in claves], w, label="+ la mejor correlación (1 prueba)", color="#1b64be")
ax.bar(x + w, [resumen[k]["gratis_max_medio"] for k in claves], w, label="+ correlaciones gratis (mismos ajustes)", color="#2e8b57")
ax.set_xticks(x); ax.set_xticklabels([k.replace("_", "\n") for k in claves], fontsize=8)
ax.set_ylabel("peor daño indetectable  max_k D(k)"); ax.grid(axis="y", alpha=0.25); ax.legend(frameon=False, fontsize=9)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_title("Defensa: cuánto reduce el peor daño añadir pruebas de correlación (δ = 0,02)", fontsize=11)
fig.tight_layout(); fig.savefig(os.path.join(AQUI, "figura_defensa.png"), dpi=150)
