# Experimento 012 — Escala de la meseta con γ (H17)

**Iteración 18, 2026-12-03.** Ruido `t1t2` (T2/T1 = 0,7) con γ ∈ {0,1; 0,03; 0,01; 0,003; 0,001} y error de puerta
p_dep = c·γ, c ∈ {0, 5}; n = 3; ladrillo y Haar sobre todo el registro; ataque en la última capa; L = 5/((1 + c)γ) y
10/((1 + c)γ) (hasta 10 000 capas) para comprobar que se ha llegado a la meseta; 5 circuitos; δ = 0,02, pruebas locales,
objetivo ZZZ, atacante mixto. 200 SDP, 4 procesos, ≈ 20 min, reanudable.

```
python -W ignore escala.py --tipo ladrillo --c 0 --salida r_ladrillo_c0.json   # (× 4)
python analizar.py          # salida.txt, resumen.json
```
`salida_romper.txt` tiene la salida del intento de romperlo. El script se ejecutó en línea y no se guardó como archivo;
las tres comprobaciones están descritas en la bitácora (it. 18).

## Resultados (meseta con L = 10/((1 + c)γ); media de 5 circuitos)
| γ | ladrillo c = 0 | Haar c = 0 | ladrillo c = 5 | Haar c = 5 |
|---|---|---|---|---|
| 0,1 | 0,185 | 0,183 | 0,008* | 0,008* |
| 0,03 | 0,117 | 0,122 | 0,031 | 0,029 |
| 0,01 | 0,067 | 0,071 | 0,027 | 0,027 |
| 0,003 | 0,038 | 0,038 | 0,017 | 0,016 |
| 0,001 | 0,022 | 0,022 | 0,0095 | 0,0088 |
| **α (D ∝ γ^α)** | 0,47 (0,49 con γ ≤ 0,01) | 0,47 (0,52) | 0,45 (γ ≤ 0,01) | 0,48 (γ ≤ 0,01) |
| **extrapolación a γ = 4·10⁻⁴** | **0,014** | **0,014** | **0,0065** | **0,0059** |

\* con c = 5 y γ = 0,1 el error de puerta es 0,5 por capa: régimen fuera de lo físico, excluido del ajuste.

- **La meseta escala como √γ** en las dos estructuras; ‖ρ_L − I/d‖₁ también (β ≈ 0,49–0,55).
- Meseta alcanzada: la diferencia entre L/2 y L va de −12 % a +14 %, sin tendencia (ruido entre circuitos).
- Intento de romperlo: D/‖ρ_L − I/d‖₁ = 0,85–1,32 con γ ≤ 0,01; D(c = 5)/D(c = 0) = 0,37–0,45 frente a 1/√6 = 0,41
  de la heurística del paseo aleatorio (H18); en la meseta el daño supera a la señal honesta |⟨ZZZ⟩| en 20/20 casos.
- Incidencias del solucionador: 12/200 resueltas con SCS.

## Lectura
Con el γ de un IBM Heron (≈ 4·10⁻⁴ por capa) y error de puerta c ≈ 5, el daño residual de la última capa en un circuito
muy profundo sería ≈ 0,006, por debajo de la tolerancia δ = 0,02: **pequeño en términos absolutos**, aunque del tamaño de
toda la señal que queda. La meseta de R8/R10/R11 existe, pero en un chip real importa poco en valor absoluto.
