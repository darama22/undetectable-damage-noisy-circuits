# Experimento 007 — Circuitos estructurados (ladrillo): ¿sobrevive la dicotomía de R4?

**Iteración 11, 2026-12-03.** Mismo protocolo que el exp. 004 (L = 8, δ = 0,02, pruebas locales, objetivo Z⊗…⊗Z,
atacante mixto-unitario; en k = 1 SDP general, exacta por R2), pero cada capa es un **ladrillo** de puertas de Haar de
2 cúbits entre vecinos (pares (0,1),(2,3)… en capas impares; (1,2),(3,4)… en pares) y de 1 cúbit en los sueltos
(`qguard.circuito.circuito_ladrillo`). n = 2, 3 con todas las capas y p ∈ {0,05; 0,1}; n = 4 con k ∈ {1, 4, 8} y p = 0,1.
Semillas 100n+1..3 (no son los mismos circuitos que el exp. 004: allí eran unitarias de Haar sobre todo el registro).

```
python -W ignore ladrillo.py --n 2 3 --ruidos local --salida r_n23_local.json        # (y amortiguamiento, global)
python -W ignore ladrillo.py --n 4 --ruidos local --ps 0.1 --semillas 1 --ks 1 4 8 --salida r_n4_local_s1.json  # (×6)
python analizar.py; python romper.py; python figura.py
```
9 procesos en paralelo; ≈ 25 min (SDP de 4 cúbits: 52–563 s). Reanudable.

## D(8)/D(1) (3 circuitos; entre paréntesis la media; última columna: media con Haar, exp. 004)
| n | ruido | p | ladrillo | Haar |
|---|---|---|---|---|
| 2 | local | 0,1 | 1,61 / 1,25 / 0,94 (1,27) | 1,25 |
| 2 | amortiguamiento | 0,1 | 2,17 / 1,42 / 1,16 (1,58) | 2,11 |
| 3 | local | 0,05 | 1,12 / 1,39 / 1,24 (1,25) | 1,10 |
| 3 | amortiguamiento | 0,05 | 1,03 / 1,26 / 1,21 (1,16) | 1,18 |
| 3 | local | 0,1 | 1,24 / 1,88 / 1,48 (**1,54**) | 1,16 |
| 3 | amortiguamiento | 0,1 | 1,07 / 1,44 / 1,47 (1,33) | 1,48 |
| 4 | local | 0,1 | 2,30 / 2,78 / 2,07 (**2,38**) | 1,33 |
| 4 | amortiguamiento | 0,1 | 2,15 / 2,25 / 2,22 (2,21) | 1,74 |
| 2, 3 | global | ambas | 1,00 en 12/12 (Lema 1) | 1 (Lema 1) |

- **Comparación emparejada (mismo circuito y p): amortiguamiento > local en solo 6 de 15** (con Haar: 11 de 12).
- Con ruido local, la capa más vulnerable con n = 3 es la 7 u 8 en 6/6 (con Haar era intermedia en 12/12: H10 no se
  generaliza). Con n = 2: capas 3, 5, 7.
- Daño absoluto: amortiguamiento > local en k = 8 en 15/15 (n = 4: 0,37–0,44 frente a 0,19–0,22). **Ojo:** la misma p
  no es la misma intensidad de ruido en los dos modelos, así que esta comparación absoluta no es justa; el cociente sí.

## Intento de romperlo (`romper.py`, `salida_romper.txt`)
- Los 84 valores en k = 1 y k = 8 respetan la cota sin pruebas del Lema 2 (0 violaciones).
- Control: ruido global da cociente 1,000 en 12/12 (el Lema 1 vale para cualquier circuito).
- Mecanismo (p = 0,1): la palanca amp(O_k) y la pureza de ρ_k son casi iguales en ladrillo y en Haar. Lo que cambia es la
  cota sin pruebas en la última capa con ruido local: n = 4, T_mu(8) = 0,20–0,23 (ladrillo) frente a 0,14–0,15 (Haar),
  con T_mu(1) parecido (≈ 0,10). La cota reproduce el cociente (≈ 2,0 frente a ≈ 1,2). Por qué ocurre: sin explicar
  (conjetura H13: los circuitos de Haar de todo el registro "mezclan" como un 2-diseño y hacen que el ruido local se
  comporte como global, arXiv:2601.16317; el ladrillo poco profundo no).
- Incidencias del solucionador: CLARABEL → SCS en la mayoría de SDP de k = 8; valores coherentes entre semillas.
