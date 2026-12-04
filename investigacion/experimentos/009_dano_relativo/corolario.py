"""Corolario del Lema 1 con mitigación (it. 14): con ruido global, si el usuario corrige dividiendo por η^L, el daño
sobre el valor corregido es D₀(δ/η^L), no decreciente en L para el MISMO estado ideal, y tiende al daño sin pruebas.
Se comprueba con 5 estados ideales fijos (circuitos de 3 cúbits, L = 8) variando η^L = 0,9^L con L = 0..40."""
import json, os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "..", "qguard"))
from qguard.circuito import circuito_aleatorio, circuito_ladrillo, dano_ruido_global
from qguard.dano import dano_maximo
from qguard.paulis import pauli, pruebas_locales
from qguard.recomendar import cota_sin_pruebas

O = pauli("ZZZ"); Ms = [pauli(m) for m in pruebas_locales(3)]
Ls = [0, 4, 8, 16, 24, 32, 40]
out, monot, verif = [], 0, []
for tipo, gen in (("haar", circuito_aleatorio), ("ladrillo", circuito_ladrillo)):
    for s in (1, 2, 3, 4, 5):
        c = gen(3, 8, 900 + s)
        psi = c.estado_ideal_final()
        sin_pruebas = float(max(np.linalg.eigvalsh(O)[-1] - np.trace(O @ psi).real, np.trace(O @ psi).real - np.linalg.eigvalsh(O)[0]))
        serie = [dano_maximo(psi, O, Ms, 0.02 / 0.9 ** L, "general").valor for L in Ls]
        monot += all(b >= a - 1e-6 for a, b in zip(serie, serie[1:]))
        # control: con el circuito ruidoso real (ruido global p = 0,1, L = 8), qguard da D = η^8·D₀(δ/η^8)
        cg = gen(3, 8, 900 + s, "global", 0.1)
        verif.append(abs(dano_ruido_global(cg, "ZZZ", pruebas_locales(3), 0.02).valor / 0.9 ** 8 - serie[Ls.index(8)]))
        out.append({"tipo": tipo, "semilla": 900 + s, "L": Ls, "D_corregido": serie, "sin_pruebas": sin_pruebas})
        print(tipo, 900 + s, " ".join(f"{x:.3f}" for x in serie), f"| sin pruebas {sin_pruebas:.3f}")
print(f"series no decrecientes: {monot}/10; error del control con qguard (L = 8): {max(verif):.1e}")
json.dump({"delta": 0.02, "p": 0.1, "series": out, "no_decrecientes": monot, "error_control": max(verif)},
          open(os.path.join(AQUI, "corolario.json"), "w"), indent=1)
