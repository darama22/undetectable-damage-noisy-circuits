"""
Experimento 017 (iteración 34): ¿la defensa gratis se pierde antes de que se acabe la señal?
Ruido de Heron con fuente, caso ruidoso (it. 31–33): T1 = 160 µs, T2/T1 = 0,81, capa de 136 ns (γ = 8,5·10⁻⁴), p_dep = 0,0051.
n = 3, ladrillo, objetivo ZZZ, δ = 0,02; L ∈ {10, 25, 50, 75, 100, 150, 200, 300}; mismas 5 semillas para todas las L
(los circuitos son prefijos unos de otros); ataque en k ∈ {1, L/2, L} (k = 1: canal general, que es exacto allí; resto:
mixto). Pruebas: locales (9) o locales + correlaciones gratis de peso 2. Se guarda también la señal honesta ⟨ZZZ⟩ ideal y
ruidosa. Reanudable (una fila por SDP). Uso: python -u -W ignore barrido.py
"""
import json, os, sys, time
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "..", "qguard"))
from qguard.circuito import circuito_ladrillo, dano_en_capa
from qguard.hardware import parametros
from qguard.mitigacion import valores_honestos
from qguard.paulis import pruebas_locales
from qguard.recomendar import correlaciones_gratis

Q = parametros(160, 130, 136, 0.0051)
LS = (10, 25, 50, 75, 100, 150, 200, 300)
SEMILLAS = (9101, 9102, 9103, 9104, 9105)
P = {"locales": pruebas_locales(3), "gratis": pruebas_locales(3) + correlaciones_gratis(3, "ZZZ")}
SALIDA = os.path.join(AQUI, "r_barrido.json")
datos = json.load(open(SALIDA)) if os.path.exists(SALIDA) else {"filas": [], "senal": {}}
hechos = {(f["L"], f["semilla"], f["k"], f["pruebas"]) for f in datos["filas"]}
for L in LS:
    for s in SEMILLAS:
        c = circuito_ladrillo(3, L, s, ruido="t1t2", **Q)
        clave = f"{L}_{s}"
        if clave not in datos["senal"]:
            ideal, ruidoso = valores_honestos(c, "ZZZ")
            datos["senal"][clave] = {"ideal": ideal, "ruidoso": ruidoso}
        for k in (1, L // 2, L):
            for nombre, pr in P.items():
                if (L, s, k, nombre) in hechos:
                    continue
                t = time.time()
                r = dano_en_capa(c, k, "ZZZ", pr, 0.02, "general" if k == 1 else "mixto")
                f = {"L": L, "semilla": s, "k": k, "pruebas": nombre, "D": r.valor, "incidencias": len(r.incidencias),
                     "seg": time.time() - t}
                datos["filas"].append(f); print(json.dumps(f), flush=True)
                json.dump(datos, open(SALIDA, "w"), indent=1)
json.dump(datos, open(SALIDA, "w"), indent=1)
print("hecho")
