# Experimento 010 — Ruido T1 + T2 realista: ¿sigue sin apagarse el daño de la última capa? (H14, R8)

**Iteración 16, 2026-12-03.** Ruido `t1t2` de qguard (amortiguamiento γ = 0,1 por capa + desfase puro tal que la
coherencia decae como exp(−t/T2)), T2/T1 = r ∈ {0,2; 0,5; 0,7; 1,0; 2,0} (IBM Heron: r ≈ 0,6–1,1; ver BIBLIOGRAFIA it. 16;
r = 2 es amortiguamiento puro). n = 3, ladrillo, mismas semillas que el exp. 008, δ = 0,02, pruebas locales, objetivo
ZZZ, atacante mixto (k = 1: SDP general). L ∈ {8, 16, 24} (5 circuitos) y L ∈ {40, 56} para r = 0,2 y 0,7.

```
python -W ignore t1t2.py --r 0.7 --salida r_0.7.json      # (× 5 valores de r, en paralelo, ≈ 2 min)
python -W ignore t1t2.py --r 0.7 --Ls 40 56 --salida r_largo_0.7.json
python analizar.py
```

## Resultados (`salida.txt`)
| T2/T1 | D(L) medio, L = 8 / 16 / 24 / 40 / 56 | D(1) medio, L = 8 / 24 |
|---|---|---|
| 0,2 | 0,159 / 0,141 / 0,125 / 0,149 / 0,130 | 0,012 / 0,00001 |
| 0,5 | 0,233 / 0,164 / 0,167 | 0,076 / 0,0005 |
| 0,7 | 0,292 / 0,179 / 0,187 / 0,187 / 0,175 | 0,124 / 0,002 |
| 1,0 | 0,365 / 0,204 / 0,207 | 0,183 / 0,008 |
| 2,0 (= amortiguamiento, exp. 008) | 0,504 / 0,277 / 0,250 | 0,302 / 0,040 |
| ruido local (exp. 008, referencia) | 0,291 / 0,052 / 0,009 | — |

- **El daño atacando en la última capa no se apaga con ningún T2/T1**: se estanca en ≈ 0,13–0,15 (r = 0,2) o
  ≈ 0,17–0,21 (r = 0,7–1) hasta L = 56; ‖ρ_L − I/d‖₁ también se estanca (0,17–0,26).
- El desfase **sí** apaga el ataque temprano muy deprisa (D(1) ~ 10⁻⁵ con r = 0,2 y L = 24), así que la diferencia entre
  atacar al principio y al final es aún mayor que con amortiguamiento puro. Los cocientes D(L)/D(1) enormes no son
  fiables (D(1) está cerca de la precisión del solucionador), por eso se informa de D(L).
- Control: r = 2 reproduce el exp. 008 (ladrillo, amortiguamiento): mismas cifras (0,2502 con L = 24).
- Mecanismo coherente con R8: el desfase deja fija la población de |0…0⟩ hacia la que empuja el amortiguamiento, así que
  el estado no llega a I/d.

## Límites
- γ = 0,1 por capa es mucho mayor que en un chip real (puerta de 2 cúbits ≈ 70–90 ns frente a T1 ≈ 160–250 µs:
  γ ≈ 4·10⁻⁴); L·γ es lo que cuenta, así que L = 24 aquí equivale a miles de capas reales. No se ha probado con γ pequeño.
- Falta el error despolarizante de las puertas (unital), que en un chip real se suma al T1 + T2: siguiente paso.
- Solo n = 3.
