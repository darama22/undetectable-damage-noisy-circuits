# Experimento 011 — Ruido mixto T1 + T2 + error despolarizante de puerta (H16)

**Iteración 17, 2026-12-03.** Ruido `t1t2` de qguard con γ = 0,02 por capa, T2/T1 = 0,7 y error despolarizante local de
puerta p_dep = c·γ, c ∈ {0, 1, 2, 5, 10} (IBM Heron: error de 2 cúbits ≈ 0,22 % frente a γ ≈ 4·10⁻⁴ por puerta → c ≈ 5).
n = 3, ladrillo, ataque en la última capa, L ∈ {25, 50, 100, 200}, 5 circuitos (semillas 7010–7050; el de L más corto es
prefijo del más largo). δ = 0,02, pruebas locales, objetivo ZZZ, atacante mixto.

```
python -W ignore mixto.py --c 5 --salida r_c5.json     # (× 5 valores de c, en paralelo, ≈ 2 min)
python analizar.py
```

## Resultados (`salida.txt`)
| p_dep/γ | D(L) medio, L = 25 / 50 / 100 / 200 | relativo a c = 0 (L = 200) | z*/z*(c = 0) |
|---|---|---|---|
| 0 | 0,368 / 0,146 / 0,092 / 0,102 | 1 | 1 |
| 1 | 0,162 / 0,070 / 0,066 / 0,072 | 0,70 | 0,50 |
| 2 | 0,083 / 0,055 / 0,052 / 0,056 | 0,55 | 0,32 |
| 5 | 0,033 / 0,034 / 0,033 / 0,033 | 0,32 | 0,15 |
| 10 | 0,016 / 0,017 / 0,017 / 0,017 | 0,16 | 0,07 |

- **Hay meseta para todas las proporciones**: con c ≥ 1, D(L) no cambia entre L = 50 y 200. El error de puerta unital la
  baja, pero no la anula.
- La meseta baja **más despacio** que la polarización del punto fijo de un cúbit, z* = (1 − p_dep)γ / (1 − (1 − p_dep)(1 − γ)):
  con c = 5 queda en el 32 % (no el 15 % que yo predije).
- **Hallazgo:** sin error de puerta, la meseta con γ = 0,02 (≈ 0,10) es menor que con γ = 0,1 en el exp. 010 (≈ 0,18):
  **la meseta depende de γ**. Con el γ real (≈ 4·10⁻⁴ por capa) podría ser mucho menor → H17, prueba siguiente.

## Límites
n = 3; una sola T2/T1; despolarizante local y no de 2 cúbits; c ≈ 5 es una estimación gruesa para Heron.
