# Estado del proyecto

**Iteración completada:** 42 (2026-12-03) · **Proyecto cerrado:** paper final en `paper/paper_final.md` y `paper/paper_final.pdf`

## Resumen
Tema: *máximo daño indetectable D(k)* de una manipulación en la capa k de un circuito cuántico ruidoso, cuando el
usuario solo hace pruebas con tolerancia δ. Objetivo: paper (arXiv quant-ph / cs.CR) + `qguard` + Q-DAY.

## Resultados verificados (RESULTADOS.md)
- **R1 (Lema 1):** ruido despolarizante global ⇒ D(k) = (1−p)^L·D₀(δ/(1−p)^L), igual en todas las capas.
- **R2:** en k = 1 el canal general no supera al mixto-unitario.
- **R3 (Lema 2):** daño sin pruebas en forma cerrada; la "palanca" amp(O_k) crece con k con cualquier ruido; con ruido
  unital el estado se desordena capa a capa, con amortiguamiento no (falla en 57/190 pasos).
- **R4 (numérico, it. 6):** con 4 cúbits y L = 8 el amortiguamiento sigue favoreciendo atacar tarde más que el ruido
  local (11/12 pares; n = 4, p = 0,1: 1,74 frente a 1,33). **Criterio de abandono 3 no se cumple.** Pista H10: con
  ruido local la capa peor es intermedia.
- **R5 (numérico, it. 7):** las correlaciones gratis (mismos ajustes de medida) reducen el peor daño 19–51 %; la mejor
  prueba única 14–43 %; la mejor depende del circuito; el daño residual sigue alto (0,25–0,49).
- **R6 (numérico, it. 9):** el atacante de una sola puerta logra el 77–100 % del daño del aleatorio por shot (media
  95–100 %); el mixto es el peor caso realista. H3 refutada en parte.
- **R7 (numérico, it. 11) — corrige el alcance de R4:** con circuitos en ladrillo el ruido local favorece el ataque tardío
  tanto o más que el amortiguamiento (n = 4: 2,38 frente a 2,21; amort. > local solo 6/15). Global sigue plano. La
  dicotomía unital / no unital es **propia de capas de Haar**; conjetura H13 (mezcla tipo 2-diseño).
- **R8 (it. 12) — Lema 3 (demostrado) + dicotomía en profundidad:** con ruido despolarizante el daño se apaga como
  (1−p)^L en todas las capas; con amortiguamiento el daño en la última capa se mantiene (L = 24: 0,21–0,29) y
  D(L)/D(1) llega a 6–7, en Haar **y** en ladrillo (20/20 con L ≥ 16). **La dicotomía vuelve, en forma robusta.**
- **R9 (it. 14, demostrado para ruido global):** con mitigación por reescalado el daño sobre el valor corregido es
  D₀(δ/η^L), crece con L y llega al daño sin pruebas; el Lema 3 no es garantía de seguridad (la señal también se apaga).
- **R10 (numérico, it. 16):** con ruido T1 + T2 (T2/T1 = 0,2–2, como los chips reales ≈ 0,6–1,1) el daño de la
  última capa se estanca en 0,13–0,25 hasta L = 56; R8 no depende del amortiguamiento puro.
- **R11 (numérico, it. 17):** el error despolarizante de puerta baja la meseta (p_dep/γ = 5: ≈ 0,033, el 32 %) pero no
  la anula. **La meseta depende de γ** (H17): falta su valor con γ realista.
- **R12 (numérico, it. 18):** la meseta escala como √γ (α ≈ 0,5); con γ de Heron queda ≈ 0,006–0,014 < δ. **La meseta
  no unital es real pero pequeña en un chip real**; lo práctico es la profundidad moderada. Heurística H18 (paseo aleatorio).
  **It. 31:** calculada directamente con valores de Heron con fuente (ibm_torino, doc. de IBM): 0,004–0,012 < δ.
- **R13 (numérico, it. 19):** con ruido de Heron y L = 10–200 la capa (≤ 12 %) y el tipo de ruido (2–5 %) apenas
  importan; las correlaciones gratis bajan el peor daño un 41–62 %. **El mensaje práctico es de defensa.**
  **It. 33:** solo con ruido total moderado (p_dep·L ≲ 0,25); con capa de 136 ns y error de ibm_torino, L = 200: 4 %.
- **R18 (numérico, it. 34):** la defensa gratis se apaga con el ruido total (28 % con p_dep·L ≈ 0,5, ≈ 0 % con ≥ 1)
  cuando aún queda señal (25 %, 6 %), mientras el daño corregido crece. **It. 37:** con QAOA (objetivo de peso 2)
  aguanta casi hasta que se acaba la señal (40–72 % con 13 % de señal).
- **R14 (it. 21) + Lema 4 (demostrado):** QAOA en el triángulo con ruido de Heron: solo pruebas locales ⇒ el tramposo
  da la vuelta al resultado (daño ≈ 3, señal −1); con XX, YY gratis ⇒ 0,17–0,28 (−91–94 %). Mecanismo: XX + YY + ZZ ≤ I
  y el estado honesto es simétrico (D = 6δ exacto sin ruido).
- **R15 (it. 23):** QAOA de 4 cúbits: la defensa gratis quita 61–89 % en 5/6 casos, más cuanto mayor ⟨SWAP⟩; pero en el
  ciclo de 4 con p = 2 el óptimo es un gato y **dos puertas X dan la vuelta al resultado (C: −4 → +4) sin mover ninguna de
  las 41 correlaciones gratis**. R14 (91–94 %) no es general.
- **R16 (it. 24):** buscar ataques de Pauli (sin SDP) detecta el gato del anillo de 4 al instante (98–100 % del daño) y
  2 pruebas nuevas lo bajan de 8 a 0,24; en otros 21 casos no encuentra nada (no es cota general). El gato del anillo de 6
  no es vulnerable: el fallo depende del grafo.
- **R17 (it. 27):** con mitigación por reescalado el daño corregido crece con L también en QAOA y con ruido local (20/20);
  con ruido local la ventaja de las pruebas gratis cae de 63–96 % a 0 % en L = 200 (peso 2 se apaga el doble de rápido).
- **qguard v1 (it. 8):** análisis por capa, atajo del Lema 1, **recomendar pruebas con coste en shots** (gratis + 1 extra:
  −51,5 % del peor daño frente a −8,6 % al azar), cota instantánea del Lema 2, CLI, `circuito_ladrillo` (it. 11);
  **it. 13:** cota del Lema 3 + `profundidad` + aviso de ruido no unital en el informe;
  **it. 16–17:** ruido `t1t2` (`--t2-t1`, `--p-dep`); **it. 19:** avisos según R12/R13; **it. 22:** cota del Lema 4
  (`cota_lema4`, exacta en QAOA, floja en aleatorios) y objetivos como suma de Paulis; **it. 23:** solucionador más rápido
  con 4 cúbits; **it. 24:** buscador de ataques de Pauli + blindaje (`python -m qguard pauli`, R16); **it. 28:** `analizar --mitigacion`
  (daño sobre el valor corregido, R9/R17); **it. 32:** ruido desde datos de hardware (`--perfil heron`,
  `--t1-us/--t2-us/--capa-ns`) y meseta estimada en el aviso; **it. 36:** aviso de ruido total (R18), η fuera de (0, 1]
  y rango físico del valor corregido; 60 pruebas.

## Revisión de dirección (iteración 35; las de las it. 5–30 están en el historial de git)
**¿Sigue siendo nuevo?** Sí, con cautela. Búsqueda de la it. 35 (2 consultas dirigidas a R17–R18, BIBLIOGRAFIA): lo más
cercano a R18 es 2606.20123 (benchmarking en ibm_fez: una profundidad crítica ≈ 50 a partir de la cual la mitigación
sencilla falla, medida con información mutua por pareja), sin adversario ni pruebas; 2302.04278 (umbrales de la
mitigación con ruido mal caracterizado) y 2406.14759 (extrapolar comprobaciones de Pauli) son mitigación, no detección.
No he encontrado trabajos que calculen el daño máximo indetectable de pruebas ligeras por capa, ruido y profundidad, ni
que muestren que las pruebas de peso 2 pierden poder de detección antes que la señal (R17, R18).

**Mejor resultado:** sigue siendo la pareja "la defensa gratis depende del estado" (R13–R16, Lema 4) y "corregir el
ruido corrige al tramposo" (corolario, R17). Las it. 31–34 la matizan: con valores de Heron con fuente la meseta no
unital es 0,004–0,012 (R12 confirma), pero **la defensa gratis se apaga con el ruido total antes que la señal (R18)**, así
que el mensaje práctico pasa a ser: barata y eficaz a profundidad moderada; con circuitos ruidosos y corrección, no basta.

**Criterios de abandono (CONTEXTO §6):** nadie ha calculado D(k) (no encontrado); no todo es consecuencia de lo conocido
(el Lema 1 y la identidad del SWAP son elementales, pero R13–R18 son numéricos y nuevos en su uso); con 4 cúbits sí hubo
patrones (R4, R15). **Ninguno se cumple. Regla de giro: 4 resultados nuevos en las últimas 10 iteraciones (R17, R18,
R12 con fuente, R13 acotado). No se gira.**

**Qué falta para un preprint, por prioridad:** (1) relectura completa del paper v4 (coherencia entre secciones tras las
it. 31–34) y rótulos de figuras en inglés; (2) una figura para R18 (reducción y señal frente a p_dep·L); (3) leer enteros
2607.25704, 2110.09793 y 2609.38713; confirmar la figura de ibm_torino en el PDF; (4) qguard: aviso de R18 y rango físico
del valor corregido (it. 36); (5) opcional: R18 con 4 cúbits o con QAOA para ver si el umbral p_dep·L ≈ 0,5 es general.

**¿Cambiar de enfoque?** No. El riesgo principal sigue siendo el tamaño (n ≤ 4–6) y que los umbrales (R13, R18) dependan
del circuito; R18 con QAOA lo comprobaría.

## Dudas abiertas
H14 (demostración del lado no unital); H13; H2 cuantitativa; H12; H6/H9 (dependencia con n y L); el usuario necesita conocer el valor honesto de sus pruebas
(referencia de confianza, la "circularidad" que señala PipeGuard) → limitación a discutir.

## Próximo paso concreto (iteración 38)
**Cierre pedido por Daniel (máx. 10 iteraciones):** it. 38 figuras en inglés + figura de R18; it. 39 paper final (MD y
PDF) con relectura completa.

## Bloqueos
Técnico (it. 23): con 4 cúbits y estado mezcla la SDP mixta tarda ≥ 20 s (a veces > 9 min); se usa el canal
general como cota superior. La GPU no ayuda con matrices de 16 × 16 (lo pidió Daniel; anotado en la bitácora). Aviso: el ordenador se apaga a menudo; los experimentos largos deben ser reanudables. `qday/` está en `investigacion/qday/`. Qiskit no instalado (no hace falta todavía). No hay extractor de PDF
(pypdf/poppler): los PDF se leen por la versión HTML de arXiv.
