# Experimento 002 — Comprobación numérica del Lema 1 (ruido global)

**Iteración 1, 2026-12-03.** Demostración en `../../demostraciones/lema1_ruido_global.md`.

## Qué comprueba
Que con ruido despolarizante global D(k) = η^L · D₀(δ/η^L) para todo k (η = 1 − p).

- **A.** Los 400 valores `mixto` de `../001_dos_cubits/barrido_global.json` (regenera las mismas puertas
  de Haar con las mismas semillas, en el mismo orden que `max_dano.py`).
- **B.** Caso nuevo: 3 cúbits, L = 6, observable Z₁Z₂Z₃, 9 pruebas locales X/Y/Z, semillas 11 y 12,
  p ∈ {0,05; 0,2}, δ ∈ {0,01; 0,05}. D(k) calculado directamente con la SDP de mayorización.
- **C.** Control negativo: lo mismo con ruido despolarizante local; la fórmula debe fallar.
- **D.** Atacante unitario (optimización local, no convexa), 2 cúbits, L = 8, semilla 1, k ∈ {1, 4, 8}.

## Cómo reproducir
```
python -W ignore verificar_lema.py        # ~4 min; escribe resultados.json
python figura.py                          # escribe figura_lema1.png
```
Requiere `numpy scipy matplotlib cvxpy` (CLARABEL y SCS). Importa `max_dano.py` del experimento 001 sin modificarlo.

## Resultados (`resultados.json`, `salida.txt`, `figura_lema1.png`)
| Prueba | Error máximo |fórmula − directo| |
|---|---|
| A | 9,1·10⁻⁸ |
| B | 2,3·10⁻⁸ |
| C (control) | 0,20 – 0,23 → la fórmula NO vale con ruido local, como se esperaba |
| D | D_u igual en k = 1, 4, 8 (< 10⁻¹¹); D_u = 0,660 / 0,450 < D_mu = 0,683 / 0,457 (p = 0,05 / 0,1) |

**Incidencias del solucionador:** CLARABEL devolvió `optimal_inaccurate` 87 veces y falló 1 vez (todas en
SDP con restricciones de mayorización de 3 cúbits, donde ρ_k tiene 7 autovalores casi iguales). En
esos casos se repitió con SCS (eps = 10⁻⁹), que devolvió `optimal` en los 88. Primera ejecución (sin
respaldo SCS) abortó por el fallo; también mostró un error de 1,2·10⁻⁴ en A (semilla 4, p = 0,01) que
desaparece al resolver con SCS: era imprecisión de CLARABEL en la SDP de la fórmula.

**Hallazgo lateral (pista):** con ruido local y 3 cúbits, D(k) tiende a crecer con k (no siempre de forma
monótona; la semilla 12 alcanza el máximo en k = 4): máx/mín = 1,08–1,17 con p = 0,05 y 1,35–1,52 con
p = 0,2 (con 2 cúbits y L = 20 era ≤ 1,15). Solo 2 semillas: no concluyente. Ver H6 en HIPOTESIS.md.
