# Exp. 014 — QAOA de 3 cúbits: con un algoritmo real, la defensa gratis quita el 91–96 %

**Iteración 21, 2026-12-03.** Pregunta: ¿se mantiene R13 (mandan las pruebas) con un algoritmo real cuya señal honesta
no es ≈ 0?

- `qaoa.py`: QAOA MaxCut en el triángulo, p = 1, 2, 3 (L = 5, 9, 13), ángulos óptimos sin ruido (⟨C⟩ = −1, el mínimo).
  Objetivo C = Z0Z1 + Z1Z2 + Z0Z2. Pruebas locales (9) y + XX, YY por pareja (gratis con ajustes todo-X, todo-Y). Ruidos:
  Heron (γ = 4·10⁻⁴, T2/T1 = 0,7, p_dep = 0,002), Heron ×10 y sin ruido; ataque en todas las capas; control con 5
  circuitos en ladrillo (L = 13). 552 SDP (≈ 16 min, reanudable). Datos: `r_qaoa.json`, `log.txt`.
- `analizar.py` → `salida.txt`, `resumen.json`. `romper.py` → `salida_romper.txt`. `cota_swap.py` → `salida_cota_swap.txt`,
  `cota_swap.json` (Lema 4). `salida_valores_honestos.txt`: valores de las pruebas en el estado ideal.

## Resultados
- **Con solo pruebas locales el tramposo da la vuelta al resultado:** peor daño 2,92–3,00 con Heron (3,06 sin ruido; señal −1): puede
  llevar ⟨C⟩ de −1 (corte máximo) a ≈ +2 (casi ningún corte) sin que salte nada. El estado honesto tiene todas las Z
  locales a 0, como |000⟩ ± |111⟩.
- **Con las correlaciones gratis XX, YY:** 0,12 (sin ruido), 0,17–0,28 (Heron), 0,38–0,76 (Heron ×10): reducción
  96 / 91–94 / 64–83 %. Control aleatorio: 4–66 % (Heron 8–61 %), muy dependiente del circuito.
- La capa apenas importa con Heron (máx/mín 1,01–1,04); con ×10, 1,08–1,47 (el final es peor).
- **Explicación (Lema 4, demostrado):** XX + YY + ZZ = 2·SWAP − I ≤ I; el óptimo de QAOA es simétrico (SWAP = 1), así que
  fijar XX e YY con tolerancia δ deja subir cada ZZ solo 2δ: D = 6δ = 0,12, exacto.

## Intento de romperlo
0/552 por encima del Lema 2; añadir pruebas nunca sube el daño (0/276); δ = 0,005–0,05: reducción 85–97 %; canal general
en la peor capa ≈ mixto (0,153 frente a 0,150; 0,184 frente a 0,170); cota del Lema 4: 0/81 violaciones. 168 filas con
incidencias del solucionador (repetidas con SCS por qguard), incluidas en esas comprobaciones.

## Límites
Un solo grafo (triángulo) muy simétrico; 3 cúbits; capas RZZ ideales (sin compilar a CZ). El usuario necesita los valores
honestos de XX e YY (aquí se calculan; en general es la "circularidad" ya anotada).
