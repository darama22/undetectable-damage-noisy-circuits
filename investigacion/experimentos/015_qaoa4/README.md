# Exp. 015 — QAOA de 4 cúbits: la defensa gratis depende del estado, y un estado "gato" la anula del todo

**Iteración 23, 2026-12-03.** Pregunta (H19): ¿la reducción del peor daño con correlaciones gratis depende de lo simétrico
que sea el estado honesto (⟨SWAP⟩ en las aristas)?

- `qaoa4.py`: QAOA MaxCut, 4 cúbits, grafos ciclo de 4, camino de 4 y cuadrado con diagonal; p = 1, 2; ángulos óptimos sin
  ruido. Objetivo C = Σ_aristas ZZ. Pruebas: locales (12) y + `correlaciones_gratis` de qguard (peso 2 de los ajustes
  todo-X/Y/Z salvo los términos del objetivo). Ruido de Heron y sin ruido; k = 1, L/2, L. 72 SDP (193 s). Atacante: mixto
  (exacto) con estado puro (k = 1 o sin ruido); **canal general (cota superior) con estado mezcla**, porque la SDP mixta
  con 4 cúbits y estado casi puro tarda ≥ 20 s con CLARABEL y minutos con SCS.
- `analizar.py` → `salida.txt`, `resumen.json`. `romper.py` → `salida_romper.txt`; `romper.py --hueco` → `salida_hueco.txt`.

## Resultados (peor daño sobre k; reducción con gratis)
| grafo, p | ⟨C⟩ honesto | ⟨SWAP⟩ medio | sin ruido: loc → gratis | Heron: loc → gratis |
|---|---|---|---|---|
| ciclo4, 1 | −2,00 | 0,75 | 5,22 → 1,92 (63 %) | 5,17 → 1,98 (62 %) |
| ciclo4, 2 | −4,00 (óptimo) | 0,00 | 8,00 → 8,00 (0 %) | 7,73 → 7,65 (1 %) |
| camino4, 1 | −1,76 | 0,76 | 4,28 → 1,01 (76 %) | 4,24 → 1,06 (75 %) |
| camino4, 2 | −2,46 | 0,29 | 5,38 → 1,87 (65 %) | 5,28 → 2,03 (61 %) |
| cuadrado_diag, 1 | −1,47 | 0,94 | 4,85 → 0,55 (89 %) | 4,85 → 0,71 (85 %) |
| cuadrado_diag, 2 | −2,71 | 0,61 | 7,71 → 1,81 (76 %) | 7,50 → 2,54 (66 %) |

- Correlación ⟨SWAP⟩ medio ↔ reducción: 0,87 (sin ruido) y 0,88 (Heron) con 6 puntos; 0,65 y 0,74 quitando el caso gato.
- **Caso gato (ciclo4, p = 2):** QAOA alcanza el óptimo exacto, el estado (|0101⟩ + |1010⟩)/√2 (fidelidad 1,0000). Dos
  puertas X en los cúbits 1 y 3 al final lo convierten en (|0000⟩ + |1111⟩)/√2, con C = +4 (el peor corte), y las 41
  correlaciones de cualquier peso medibles con los ajustes todo-X/Y/Z (las locales incluidas) no cambian (≤ 2·10⁻⁸). El
  tramposo da la vuelta completa (daño 8, todo el rango) con un ataque trivial.

## Intento de romperlo
0/72 por encima del Lema 2; 0/36 por encima del Lema 4. Hueco mixto/general en estado mezcla: 0,006 (0,3 %) en el único
caso que terminó (ciclo4, p = 1, k = 3, 46 s); los otros 5 no terminaron en 9 min con CLARABEL → los valores con Heron y
k > 1 son **cotas superiores**; las conclusiones se apoyan también en las filas sin ruido, que son exactas.

## Límites
4 cúbits, tres grafos, p ≤ 2; capas RZZ ideales. La correlación con ⟨SWAP⟩ está dominada por el caso gato (6 puntos).
