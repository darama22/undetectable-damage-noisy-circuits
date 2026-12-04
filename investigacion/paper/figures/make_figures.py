"""Figuras del paper en inglés (it. 38). Solo relee datos guardados de los experimentos; no recalcula nada.
Uso: python make_figures.py  → fig1.png … fig6.png en esta carpeta."""
import json, math, os
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
AQUI = os.path.dirname(os.path.abspath(__file__)); EXP = os.path.join(AQUI, "..", "..", "experimentos")
J = lambda *p: json.load(open(os.path.join(EXP, *p)))
plt.rcParams.update({"font.size": 9, "axes.titlesize": 10, "font.family": "serif",
                     "font.serif": ["Times New Roman", "DejaVu Serif"], "mathtext.fontset": "stix"})
# Figuras en color (it. 41, a petición de Daniel); los marcadores distintos de la it. 40 se mantienen.
C = {"red": "#c0504d", "blue": "#4f81bd", "green": "#9bbb59", "orange": "#f79646", "purple": "#8064a2", "grey": "#7f7f7f"}
MK = {"triangulo_p1": "o", "cuadrado_diag_p1": "s", "camino4_p1": "^", "ciclo4_p1": "D"}

# Figure 1 — R13
r = J("013_regimen_practico", "resumen.json")
fig, axs = plt.subplots(1, 3, figsize=(10.5, 3.4), sharey=True)
for ax, L in zip(axs, (10, 50, 200)):
    keys = [("ninguno", "no\nnoise"), ("local", "local\ndepol."), ("t1t2", "Heron-like\nT1+T2+gate")]
    x = np.arange(3)
    ax.bar(x - .2, [max(r[f"{k}_{L}"]["locales"]) for k, _ in keys], .4, color=C["red"], label="single-qubit checks")
    ax.bar(x + .2, [max(r[f"{k}_{L}"]["gratis"]) for k, _ in keys], .4, color=C["blue"], label="+ free correlations")
    ax.set_xticks(x); ax.set_xticklabels([t for _, t in keys]); ax.set_title(f"L = {L}"); ax.grid(axis="y", alpha=.3)
axs[0].set_ylabel(r"max. undetectable damage on $\langle$ZZZ$\rangle$" "\n(worst of layers 1, L/2, L; mean of 5)"); axs[2].legend(fontsize=8)
fig.tight_layout(); fig.savefig(os.path.join(AQUI, "fig1.png"), dpi=200); plt.close(fig)

# Figure 2 — depth, exp. 008
r = J("008_profundidad", "resumen.json"); Ls = [8, 16, 24]
fig, axs = plt.subplots(1, 2, figsize=(10, 3.6), sharey=True)
for ax, tipo in zip(axs, ("haar", "ladrillo")):
    for ruido, col, name in (("local", C["blue"], "local depolarizing"), ("amortiguamiento", C["red"], "amplitude damping")):
        ax.plot(Ls, [r[f"{tipo}_{ruido}_{L}"]["DL"] for L in Ls], "o-", color=col, label=f"{name}: attack at last layer")
        ax.plot(Ls, [r[f"{tipo}_{ruido}_{L}"]["D1"] for L in Ls], "s--", color=col, alpha=.6, label=f"{name}: attack at first layer")
    ax.plot(Ls, [2 * 0.9 ** L * math.sqrt(7) for L in Ls], ":", color="k", label="Lemma 3 bound (depolarizing)")
    ax.set_yscale("log"); ax.set_xticks(Ls); ax.set_xlabel("depth L"); ax.grid(alpha=.3)
    ax.set_title("full-register Haar layers" if tipo == "haar" else "brickwork of 1- and 2-qubit gates")
axs[0].set_ylabel("max. undetectable damage (mean of 5)"); axs[1].legend(fontsize=7)
fig.tight_layout(); fig.savefig(os.path.join(AQUI, "fig2.png"), dpi=200); plt.close(fig)

# Figure 3 — √γ scaling, exp. 012
r = J("012_escala_gamma", "resumen.json")
fig, ax = plt.subplots(figsize=(5.6, 4))
est = {"ladrillo_c0": (C["blue"], "o", "brickwork, no gate error"), "haar_c0": (C["green"], "s", "Haar, no gate error"),
       "ladrillo_c5": (C["red"], "o", "brickwork, p_dep = 5γ"), "haar_c5": (C["orange"], "s", "Haar, p_dep = 5γ")}
for k, (col, m, lab) in est.items():
    g, D = r[k]["gammas"], r[k]["D"]
    if k.endswith("c5"):
        ax.loglog(g[:3], D[:3], m + ":", color=col, mfc="white", ms=5); g, D = g[2:], D[2:]
    ax.loglog(g, D, m + "-", color=col, ms=5, mfc="white" if k.endswith("c5") else col, label=f"{lab} (α = {r[k]['alfa_bajo']:.2f})")
h = J("012_escala_gamma", "r_heron.json")["filas"]
for t, pd, mk in ((68, 0.0023, "*"), (136, 0.0051, "P")):
    v = [f for f in h if f["t_ns"] == t and f["p_dep"] == pd and f["mult"] == 5]
    ax.scatter([v[0]["gamma"]], [np.mean([f["D_L"] for f in v])], marker=mk, s=90, color="k", zorder=5,
               label=f"Heron, sourced ({t} ns layer, p_dep = {pd})")
g = np.array([4e-4, .1]); ax.loglog(g, .0217 * np.sqrt(g / 1e-3), ":", color=C["grey"], label="slope 1/2")
ax.axhline(.02, color="k", lw=.8, ls="--"); ax.text(1.2e-3, .0215, "δ = 0.02", fontsize=8)
ax.set_xlabel("γ (amplitude damping per layer)"); ax.set_ylabel("last-layer damage plateau")
ax.grid(alpha=.3, which="both"); ax.legend(fontsize=6.5, loc="lower right")
fig.tight_layout(); fig.savefig(os.path.join(AQUI, "fig3.png"), dpi=200); plt.close(fig)

# Figure 4 — Corollary, exp. 009
r = J("009_dano_relativo", "corolario.json")
fig, ax = plt.subplots(figsize=(5.6, 4))
for s in r["series"]:
    col = C["blue"] if s["tipo"] == "haar" else C["red"]
    ax.plot(s["L"], s["D_corregido"], ("s-" if s["tipo"] == "haar" else "o-"), color=col, ms=3, lw=1)
    ax.hlines(s["sin_pruebas"], 0, 40, color=col, lw=.6, ls="--", alpha=.6)
ax.plot([], [], "s-", color=C["blue"], label="Haar layers (5 states)"); ax.plot([], [], "o-", color=C["red"], label="brickwork (5 states)")
ax.plot([], [], "--", color=C["grey"], label="test-free damage")
ax.set_xlabel(f"L (global depolarizing layers, p = {r['p']})"); ax.set_ylabel("damage on the rescaled (corrected) value")
ax.grid(alpha=.3); ax.legend(fontsize=8, loc="lower right")
fig.tight_layout(); fig.savefig(os.path.join(AQUI, "fig4.png"), dpi=200); plt.close(fig)

# Figure 5 — QAOA, exps. 014–016
r14 = J("014_qaoa", "resumen.json"); r15 = J("015_qaoa4", "resumen.json"); r16 = J("016_mitigacion_qaoa", "resumen.json")
fig, (a, b) = plt.subplots(1, 2, figsize=(10.5, 3.8))
a.scatter([1.0 for k in r14 if k.startswith("qaoa") and k.endswith("ninguno")],
          [100 * r14[k]["reduccion"] for k in r14 if k.startswith("qaoa") and k.endswith("ninguno")], color=C["blue"], marker="^", label="triangle (3 qubits), p = 1–3", zorder=3)
nombres = {"ciclo4": "4-cycle", "camino4": "4-path", "cuadrado_diag": "4-cycle + diagonal"}
for k, v in r15.items():
    if not k.endswith("ninguno"):
        continue
    gato = k.startswith("ciclo4_p2")
    a.scatter(v["swap_medio"], 100 * v["reduccion"], color=C["red"] if gato else C["green"], marker="X" if gato else "o", s=80 if gato else 40, zorder=3)
    base, p = k.replace("_ninguno", "").rsplit("_", 1)
    a.annotate(f"{nombres[base]} {p}", (v["swap_medio"], 100 * v["reduccion"]), fontsize=7,
               xytext=(4, -10) if gato or k.startswith("cuadrado_diag_p2") else (4, 4), textcoords="offset points")
a.scatter([], [], color=C["green"], label="4-qubit graphs, p = 1, 2"); a.scatter([], [], color=C["red"], marker="X", label="cat state (4-cycle, p = 2)")
a.set_xlabel(r"mean honest $\langle$SWAP$\rangle$ over the edges"); a.set_ylabel("worst-case reduction by free checks (%)")
a.set_title("(a) The free defence depends on the state (noiseless)"); a.grid(alpha=.3); a.legend(fontsize=7, loc="lower right")
nom = {"triangulo_p1": "triangle", "cuadrado_diag_p1": "4-cycle + diag.", "camino4_p1": "4-path", "ciclo4_p1": "4-cycle"}
for e, col in (("triangulo_p1", C["blue"]), ("cuadrado_diag_p1", C["green"]), ("camino4_p1", C["purple"]), ("ciclo4_p1", C["orange"])):
    for ru, ls in (("global", "--"), ("local", "-")):
        v = r16[f"{e}|{ru}"]
        b.plot(v["L"], [100 * t for t in v["ventaja_gratis"]], ls, color=col, marker=MK[e], ms=3, mfc="white" if ru == "global" else col, label=f"{nom[e]} ({ru})")
b.set_xlabel("noise layers after the attack (p = 0.01); value corrected by rescaling"); b.set_ylabel("advantage of free checks (%)")
b.set_title("(b) Under local noise the free defence is lost sooner"); b.grid(alpha=.3)
b.legend(fontsize=6.5, ncol=2, title="dashed: global · solid: local", title_fontsize=7)
fig.tight_layout(); fig.savefig(os.path.join(AQUI, "fig5.png"), dpi=200); plt.close(fig)

# Figure 6 — R18, exp. 017 vs QAOA (exp. 016)
r17 = J("017_ruido_total", "resumen.json"); rq = J("016_mitigacion_qaoa", "r18_qaoa.json")
fig, ax = plt.subplots(figsize=(5.6, 4))
Ls = sorted(r17, key=int)
ax.plot([r17[L]["eta"] for L in Ls], [100 * r17[L]["reduccion"] for L in Ls], "o-", color=C["red"], lw=2,
        label="random brickwork, ZZZ, sourced Heron noise\n(136 ns layer; mean of 5)")
for k, col in (("triangulo_p1|local", C["blue"]), ("cuadrado_diag_p1|local", C["green"]), ("camino4_p1|local", C["purple"]), ("ciclo4_p1|local", C["orange"])):
    v = rq[k]; ax.plot(v["eta"], [100 * x for x in v["reduccion"]], "--", marker=MK[k.split("|")[0]], color=col, ms=4, label=f"QAOA {nom[k.split('|')[0]]}, C = ΣZZ, local depol.")
ax.set_xscale("log"); ax.invert_xaxis(); ax.set_ylim(-5, 100)
ax.set_xlabel("fraction of the target signal left by the noise, η"); ax.set_ylabel("worst-case reduction by free checks (%)")
ax.grid(alpha=.3, which="both"); ax.legend(fontsize=6.5, loc="lower left")
fig.tight_layout(); fig.savefig(os.path.join(AQUI, "fig6.png"), dpi=200); plt.close(fig)
print("ok")
