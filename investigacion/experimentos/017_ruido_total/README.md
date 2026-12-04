# Experimento 017 — ¿La defensa gratis se pierde antes de que se acabe la señal?

**Iteración 34, 2026-12-03.** Ruido de Heron con fuente, caso ruidoso (T1 = 160 µs, T2/T1 = 0,81, capa de 136 ns,
p_dep = 0,0051); n = 3, ladrillo, ZZZ, δ = 0,02; L de 10 a 300 con los mismos 5 circuitos (prefijos); capas 1, L/2, L;
pruebas locales o + correlaciones gratis; señal honesta ideal y ruidosa. 240 SDP.
```
python -u -W ignore barrido.py      # reanudable, ≈ 4 min
python analizar.py                  # salida.txt, resumen.json
```
## Resultado (`salida.txt`, medias de 5 circuitos)
| L | p_dep·L | reducción del peor daño con gratis | señal que queda η = ruidosa/ideal | daño corregido D/η (locales / gratis) |
|---|---|---|---|---|
| 10 | 0,05 | 51 % | 0,87 | 1,02 / 0,40 |
| 50 | 0,26 | 45 % | 0,51 | 1,34 / 0,76 |
| 75 | 0,38 | 43 % | 0,34 | 1,26 / 0,75 |
| 100 | 0,51 | 28 % | 0,25 | 1,51 / 1,04 |
| 150 | 0,77 | 17 % | 0,12 | 1,95 / 1,70 |
| 200 | 1,02 | 1 % | 0,06 | 1,54 / 1,52 |
| 300 | 1,53 | 0 % | 0,01 | 2,92 / 2,92 |

**La defensa gratis empieza a perderse cuando aún queda un 25 % de la señal (p_dep·L ≈ 0,5) y desaparece hacia
p_dep·L ≈ 1 (6 % de señal).** Mientras, el daño sobre el valor corregido crece (R9, R17). Ya con L = 50 el daño en bruto
con pruebas gratis es 1,8 veces la señal ruidosa (mediana): el tramposo puede cambiar el signo del resultado.

## Intento de romperlo (`salida_romper.txt`)
0/240 por encima de la cota del Lema 2; gratis > locales en 8/120 pero por ≤ 5·10⁻⁹ (ruido numérico); 63 filas con
incidencias resueltas por el respaldo del solucionador. L = 10 coincide con el exp. 013 (51 %, otros circuitos).
**Matiz:** con D/η > 2 (L = 300) el valor corregido saldría del rango físico [−1, 1]: un usuario que vigile eso detectaría
parte del ataque; el daño "útil" está acotado por 1 + |⟨ZZZ⟩ ideal|. Y η se estima con el circuito honesto (no lo sabe un
usuario real sin calibrar). Límites: n = 3, circuitos aleatorios, un solo modelo de ruido.

**Corrección (it. 36):** en L = 300 la semilla 9102 tiene η = −0,0035 (la señal cambia de signo); sin ella el daño
corregido medio con pruebas locales es 1,82, no 2,92. Con ruido t1t2 (no unital) el reescalado es solo orientativo.
