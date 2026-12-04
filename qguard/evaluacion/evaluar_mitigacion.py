"""Evaluación de la capacidad 6 (it. 28). (1) Reproduce cifras del exp. 016 con la orden de qguard. (2) Caso nuevo: QAOA
con ruido de Heron ×10 durante TODO el circuito (antes y después del ataque, ruido no unital), mitigación calibrada:
¿cuánto sube el daño al corregir, frente al crudo? Pruebas locales + gratis; ataque en k = 1 y k = L."""
import json, os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); EXP = os.path.join(AQUI, "..", "..", "investigacion", "experimentos")
sys.path.insert(0, os.path.join(AQUI, ".."))
for d in ("014_qaoa", "015_qaoa4", "016_mitigacion_qaoa"):
    sys.path.insert(0, os.path.join(EXP, d))
import mitigacion as m16
from qguard.circuito import Circuito
from qguard.mitigacion import analizar_mitigado
from qguard.paulis import pruebas_locales
from qguard.recomendar import correlaciones_gratis

F16 = json.load(open(os.path.join(EXP, "016_mitigacion_qaoa", "r_mitigacion.json")))["filas"]
out = {"reproduccion": [], "heron_x10": []}
print("(1) Reproducción del exp. 016 (gratis, L = 50) con analizar_mitigado (modo calibrado):")
for nombre in ("triangulo_p1", "camino4_p1"):
    hacer, obj, n = m16.ESTADOS[nombre]
    U = np.eye(2 ** n, dtype=complex)
    for G in hacer().puertas:
        U = G @ U
    pr = pruebas_locales(n) + correlaciones_gratis(n, obj)
    for ruido in ("global", "local"):
        c = Circuito([U] + [np.eye(2 ** n)] * 49, ruido=ruido, p=0.01)
        if n == 3:  # la orden completa (todas las capas); con 4 cúbits y estado mezcla es lenta (ver README)
            q = analizar_mitigado(c, obj, pr, 0.02, "calibrado")["capas"][0]["mixto_corregido"]
        else:       # misma cuenta solo en k = 1: D(1)/|η|
            from qguard.circuito import dano_en_capa
            from qguard.mitigacion import factor_mitigacion
            q = dano_en_capa(c, 1, obj, pr, 0.02, "mixto").valor / abs(factor_mitigacion(c, obj, "calibrado"))
        ref = [f["D_corr"] for f in F16 if (f["estado"], f["ruido"], f["pruebas"], f["L"]) == (nombre, ruido, "gratis", 50)][0]
        out["reproduccion"].append({"estado": nombre, "ruido": ruido, "qguard": q, "exp016": ref})
        print(f"  {nombre} {ruido}: qguard {q:.4f}  exp. 016 {ref:.4f}")
print("(2) QAOA con Heron ×10 en todo el circuito, mitigación calibrada (peor de k = 1 y k = L):")
import qaoa, qaoa4
HX10 = dict(ruido="t1t2", p=4e-3, t2_t1=0.7, p_dep=2e-2)
A3 = json.load(open(os.path.join(EXP, "014_qaoa", "r_qaoa.json")))["angulos"]
A4 = json.load(open(os.path.join(EXP, "015_qaoa4", "r_qaoa4.json")))["angulos"]
casos = [(f"triangulo_p{p}", Circuito(qaoa.capas_qaoa(np.array(A3[str(p)]["angulos"])), **HX10), "ZZI+IZZ+ZIZ", 3) for p in (1, 2, 3)]
casos += [(f"{g}_p1", Circuito(qaoa4.capas_qaoa(g, np.array(A4[f"{g}_p1"]["angulos"])), **HX10), qaoa4.objetivo(g), 4)
          for g in ("camino4", "ciclo4", "cuadrado_diag")]
for nombre, c, obj, n in casos:
    pr = pruebas_locales(n) + correlaciones_gratis(n, obj)
    import qguard.circuito as qc
    filas = []
    for k in (1, c.L):
        at = "mixto" if (k == 1 or n == 3) else "general"  # con 4 cúbits y estado mezcla, cota superior
        filas.append(qc.dano_en_capa(c, k, obj, pr, 0.02, at).valor)
    from qguard.mitigacion import factor_mitigacion, valores_honestos
    eta = factor_mitigacion(c, obj, "calibrado"); ideal, ruidoso = valores_honestos(c, obj)
    D = max(filas)
    out["heron_x10"].append({"caso": nombre, "atacante_kL": "mixto" if n == 3 else "general", "D_k1": filas[0], "D_kL": filas[1], "L": c.L, "eta": eta, "D_crudo": D, "D_corregido": D / abs(eta), "ideal": ideal})
    print(f"  {nombre:18} L = {c.L:2}: η = {eta:.3f}; D crudo {D:.3f} → corregido {D/abs(eta):.3f} (+{100*(1/abs(eta)-1):.0f} %); señal ideal {ideal:+.2f}; k=1 {filas[0]:.3f}, k=L ({'mixto' if n == 3 else 'general'}) {filas[1]:.3f}")
json.dump(out, open(os.path.join(AQUI, "mitigacion.json"), "w"), indent=1)
