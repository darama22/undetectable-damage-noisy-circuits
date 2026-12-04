# Experimento 005 — Defensa: pruebas de correlación (H5)

**Iteración 7, 2026-12-03.** Motor: qguard. Atacante mixto-unitario (k = 1: SDP general, exacta por R2).
Métrica: peor daño sobre todas las capas, max_k D(k), con δ = 0,02. Objetivo O = Z⊗…⊗Z (nunca se usa como prueba).

```
python -W ignore defensa.py --n 2 --ruido amortiguamiento --p 0.1 --semillas 1 2 3 --L 8 --salida r_n2_amortiguamiento_0.1.json
python -W ignore defensa.py --n 3 --ruido local --p 0.1 --semillas 11 12 --L 4 --salida r_n3_local_0.1.json
python analizar.py      # resumen.json, figura_defensa.png
```
(9 ejecuciones en paralelo: n = 2 con 3 ruidos × p ∈ {0,05; 0,1} × 3 circuitos, L = 8; n = 3 con 3 ruidos, p = 0,1,
2 circuitos, L = 4. Total ≈ 12 min.)

Conjuntos de pruebas: **base** = X, Y, Z de cada cúbit (3 ajustes: todo-X, todo-Y, todo-Z); **gratis** = base + las
correlaciones del mismo tipo que salen de esos 3 ajustes sin medir nada nuevo (n = 2: XX, YY; n = 3: XXI, XIX, IXX,
YYI, YIY, IYY, ZZI, ZIZ, IZZ); **+P** = base + una Pauli de peso 2; **+P|presupuesto** = lo mismo con el total de shots
fijo, repartido en 4 ajustes (todas las δ ×√(4/3)).

## Resultados (media de max_k D(k))
| caso | base | + mejor única | gratis (0 shots extra) | presupuesto fijo, mejor |
|---|---|---|---|---|
| n2 amort. p0,05 | 0,792 | 0,660 (−17 %) | 0,486 (−39 %) | −15 % |
| n2 amort. p0,1 | 0,598 | 0,507 (−15 %) | 0,471 (−21 %) | −14 % |
| n2 global p0,05 | 0,701 | 0,529 (−25 %) | 0,344 (−51 %) | −22 % |
| n2 global p0,1 | 0,468 | 0,380 (−19 %) | 0,246 (−47 %) | −16 % |
| n2 local p0,05 | 0,616 | 0,503 (−18 %) | 0,358 (−42 %) | −17 % |
| n2 local p0,1 | 0,354 | 0,303 (−14 %) | 0,258 (−27 %) | −13 % |
| n3 amort. p0,1 | 0,606 | 0,523 (−14 %, ZZI) | 0,469 (−22 %) | −2 % (IYZ) |
| n3 global p0,1 | 0,560 | 0,320 (−43 %, ZZI) | 0,294 (−47 %) | −15 % |
| n3 local p0,1 | 0,437 | 0,369 (−16 %) | 0,354 (−19 %) | −6 % |

- La **peor** prueba única reduce ≈ 0–2 %: elegir bien importa.
- La mejor prueba única **cambia de un circuito a otro** (n = 2: XZ, ZX, YX, YZ, ZY según el circuito).
- n = 2: XX sola reduce 0–3 % y YY sola 4–12 %, pero **juntas** 21–51 % (`capas_y_XX_YY.txt`). Explicación probable:
  XX, YY y ZZ conmutan y en la base de Bell X⊗X·Y⊗Y = −Z⊗Z; fijar ⟨XX⟩ y ⟨YY⟩ restringe las poblaciones de Bell que
  determinan ⟨ZZ⟩.
- Con ruido global la "capa peor" listada es arbitraria (D(k) es constante por el Lema 1; empates numéricos).
- El daño residual sigue siendo grande (0,25–0,49): las pruebas ligeras reducen, no eliminan.
