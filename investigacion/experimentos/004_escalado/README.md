# Experimento 004 — Escalado a 4 cúbits (criterio de abandono 3, H2, H9)

**Iteración 6, 2026-12-03.** Mismo L = 8 para n = 2, 3, 4; δ = 0,02; pruebas locales X/Y/Z; objetivo Z⊗…⊗Z;
p ∈ {0,05; 0,1}; 3 circuitos de Haar por n (semillas 100n+1..3), **los mismos** para ruido local y amortiguamiento.
Atacante mixto-unitario (en k = 1 se usa la SDP general, exacta por R2). Con n = 4 solo k ∈ {1, 4, 8} (cada SDP de
4 cúbits tarda 40–350 s; CLARABEL suele dar "inexacto" y se repite con SCS).

```
python -W ignore escalado.py --n 2 3 --salida r_n23.json
python -W ignore escalado.py --n 4 --ruidos amortiguamiento --ps 0.1 --ks 1 4 8 --salida r_n4_amortiguamiento_0.1.json   # (y las otras 3 combinaciones, en paralelo)
python analizar.py        # resumen.json y figura_escalado.png
```

## D(8)/D(1) (3 circuitos)
| n | local p=0,05 | amort. p=0,05 | local p=0,1 | amort. p=0,1 |
|---|---|---|---|---|
| 2 | 1,23 / 1,12 / 1,03 (media 1,13) | 1,90 / 1,30 / 0,95 (1,38) | 1,50 / 1,21 / 1,04 (1,25) | 3,37 / 1,62 / 1,35 (2,11) |
| 3 | 1,02 / 1,17 / 1,11 (1,10) | 1,09 / 1,27 / 1,18 (1,18) | 1,04 / 1,26 / 1,19 (1,16) | 1,30 / 1,62 / 1,52 (1,48) |
| 4 | 1,13 / 1,29 / 1,21 (1,21) | 1,25 / 1,43 / 1,24 (1,30) | 1,19 / 1,47 / 1,33 (1,33) | 1,61 / 2,06 / 1,56 (1,74) |

- Comparación emparejada (mismo circuito, misma p): amortiguamiento > local en **11 de 12** casos (la excepción:
  n = 2, p = 0,05, semilla 203).
- La diferencia de medias (amort. − local) no se reduce de 3 a 4 cúbits: 0,08 → 0,09 (p = 0,05) y 0,32 → 0,42 (p = 0,1).
- Daño absoluto con n = 4, p = 0,1, k = 8: amortiguamiento 0,39–0,40; local 0,14–0,15.
- **Capa más vulnerable** (n = 2, 3, todas las capas, `capa_peor_n23.txt`): con amortiguamiento la última o penúltima en
  9 de 12 casos; con ruido local **una capa intermedia** (3–7) en los 12 casos, nunca la 8.
- No monotonía en k = 1, 4, 8: 11 de 48 series (8 de ruido local), con el máximo en k = 4.
- Incidencias del solucionador: 34 de 228 SDP resueltas con SCS tras aviso de CLARABEL.
