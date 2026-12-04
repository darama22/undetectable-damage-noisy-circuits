"""Figura 5 del paper (it. 27). (a) Reducción del peor daño con las correlaciones gratis frente a ⟨SWAP⟩ medio de las
aristas en el estado honesto (QAOA sin ruido, valores exactos; exp. 014 y 015). (b) Ventaja de las pruebas gratis sobre el
valor corregido frente a L capas de ruido despolarizante tras el ataque, global frente a local (exp. 016)."""
import json, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
AQUI = os.path.dirname(os.path.abspath(__file__)); EXP = os.path.join(AQUI, "..")
r14 = json.load(open(os.path.join(EXP, "014_qaoa", "resumen.json")))
r15 = json.load(open(os.path.join(EXP, "015_qaoa4", "resumen.json")))
r16 = json.load(open(os.path.join(AQUI, "resumen.json")))
fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4))
x = [1.0 for k in r14 if k.startswith("qaoa") and k.endswith("ninguno")]
y = [100 * r14[k]["reduccion"] for k in r14 if k.startswith("qaoa") and k.endswith("ninguno")]
a.scatter(x, y, color="#4f81bd", label="triángulo (3 cúbits), p = 1–3", zorder=3)
for k, v in r15.items():
    if not k.endswith("ninguno"):
        continue
    gato = k.startswith("ciclo4_p2")
    a.scatter(v["swap_medio"], 100 * v["reduccion"], color="#c0504d" if gato else "#9bbb59", marker="X" if gato else "o",
              s=80 if gato else 40, zorder=3)
    a.annotate(k.replace("_ninguno", "").replace("_", " "), (v["swap_medio"], 100 * v["reduccion"]), fontsize=7,
               xytext=(4, -10) if gato or k.startswith("cuadrado_diag_p2") else (4, 4), textcoords="offset points")
a.scatter([], [], color="#9bbb59", label="grafos de 4 cúbits, p = 1, 2")
a.scatter([], [], color="#c0504d", marker="X", label="estado gato (ciclo de 4, p = 2)")
a.set_xlabel("⟨SWAP⟩ medio de las aristas en el estado honesto"); a.set_ylabel("reducción del peor daño con pruebas gratis (%)")
a.set_title("(a) La defensa gratis depende del estado (QAOA, sin ruido)", fontsize=10); a.grid(alpha=0.3); a.legend(fontsize=8, loc="lower right")
for e, col in (("triangulo_p1", "#4f81bd"), ("cuadrado_diag_p1", "#9bbb59"), ("camino4_p1", "#8064a2"), ("ciclo4_p1", "#f79646")):
    for ru, ls in (("global", "--"), ("local", "-")):
        v = r16[f"{e}|{ru}"]
        b.plot(v["L"], [100 * t for t in v["ventaja_gratis"]], ls, color=col, marker="o", ms=3, label=f"{e.replace('_', ' ')} ({ru})")
b.set_xlabel("capas de ruido tras el ataque (p = 0,01), valor corregido por reescalado")
b.set_ylabel("ventaja de las pruebas gratis (%)"); b.set_title("(b) Con ruido local, la defensa gratis se pierde antes", fontsize=10)
b.grid(alpha=0.3); b.legend(fontsize=7, ncol=2, title="discontinua: global · continua: local", title_fontsize=7)
fig.tight_layout(); fig.savefig(os.path.join(AQUI, "figura5.png"), dpi=150); print("ok")
