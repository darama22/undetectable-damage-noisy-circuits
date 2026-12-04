# Hipótesis

Estados: **abierta** / **apoyada** (evidencia numérica) / **refutada** / **demostrada**.
Cada cambio de estado indica la iteración.

| ID | Hipótesis | Estado | Evidencia |
|---|---|---|---|
| H1 | Con ruido despolarizante global, D(k) no depende de k (atacantes unitario y mixto-unitario). Además D = η^L·D₀(δ/η^L). | **demostrada** (it. 1) | `demostraciones/lema1_ruido_global.md`; exp. 002: error ≤ 9·10⁻⁸ en 2 y 3 cúbits |
| H2 | Con amortiguamiento (T1, no unital), atacar tarde da mucho más daño (D(20)/D(1) ≈ 2,4 con p = 0,1). Causa conjeturada: el ruido no unital repone pureza que el atacante puede reorganizar. | apoyada (exp. 001; 003 con 3 cúbits; **004 con 4 cúbits**, it. 6) — **mecanismo parcialmente demostrado** (it. 4) | Lema 2: la "palanca" amp(O_k) crece con k con cualquier ruido; el "material" (orden de ρ_k) decrece con ruido unital (demostrado) pero no con amortiguamiento (falla en 57/190 pasos). La cota sin pruebas explica 1,54× de los 1,96× observados. 3 cúbits L = 6: D6/D1 = 1,15–1,48 (amort.) frente a 1,09–1,30 (local) |
| H3 | El atacante de una puerta (unitario) es tan fuerte como el mixto-unitario. | **refutada en parte** (it. 9) | exp. 006: D_u/D_mu = 0,77–1,00 (media 0,955 amortiguamiento, 0,982 local, 0,999 global); dos optimizadores coinciden, así que la diferencia es real. Igualdad en 15/27 casos. Además el mixto es realista: el proveedor puede elegir la puerta al azar en cada shot |
| H4 | Las pruebas locales (X, Y, Z de cada cúbit) casi no protegen el observable de correlación. | apoyada (exp. 001, 2 cúbits; exp. 002, 3 cúbits) | 2 cúbits sin ruido: D ≈ 0,85 (de 2 posibles); 3 cúbits (Z₁Z₂Z₃, semilla 11, δ/η^L ≈ 0,014): D₀ ≈ 0,96 |
| H5 | Una prueba de correlación barata (p. ej. ⟨X₁X₂⟩) reduce mucho D. | **apoyada con matices** (it. 7) | exp. 005: las correlaciones que salen gratis de los 3 ajustes locales reducen el peor daño 19–51 %; la mejor prueba única 14–43 %, la peor ≈ 0 %; la mejor depende del circuito. XX sola casi no ayuda; XX+YY juntas sí (sinergia). Residual 0,25–0,49 |
| H6 | Con ruido despolarizante local, la dependencia de D(k) con k aumenta con el número de cúbits y con p. | abierta; **parcialmente apoyada** (it. 6) | exp. 004 (L = 8): D(8)/D(1) medio con ruido local 1,13/1,10/1,21 (p = 0,05) y 1,25/1,16/1,33 (p = 0,1) para n = 2/3/4: crece con p, con n no de forma monótona |
| H7 | Con atacante de canal general (con auxiliares), D(k) crece con k para los tres ruidos. | apoyada (exp. 001) | En k = 1 general = mixto **demostrado**; la cota sin pruebas T_gen ≤ amp(O_k) crece con k con cualquier ruido (**demostrado**, Lema 2 (ii)) |
| H8 | Nadie ha calculado D(k) (daño indetectable por capa en circuitos ruidosos). | **apoyada** (it. 2), no demostrable | 6 búsquedas + citas de Mele (81) y PipeGuard (2): nada lo calcula. PipeGuard acota la desviación en las pruebas, no en el objetivo, y deja abierto el caso entrelazante/no unitario. Falta Google Scholar y citas de Roy et al. |

**Nota it. 2 sobre H2:** Mele et al. (2403.13927) muestran que el ruido "trunca" la mayoría de circuitos: el valor
esperado solo depende de las últimas ~O(log n) capas; con ruido no unital, además, el resultado no se vuelve trivial
(según resumen y resultados de búsqueda; falta leer el teorema exacto). Eso **predice cualitativamente** que atacar tarde sea peor con amortiguamiento. Riesgo: que un revisor
lo vea como consecuencia de lo conocido. Ángulo propio: la cota **cuantitativa** con las pruebas del usuario como
restricción, y el contraste exacto con el caso unital (Lema 1).

**Corrección (it. 4) a la nota de la it. 2:** el Teorema 1 de Mele et al. es un resultado **promedio** sobre circuitos
de 2-diseño y vale para **cualquier** ruido no unitario, unital incluido. No distingue amortiguamiento de ruido local,
así que no anticipa por sí solo que el amortiguamiento sea especial. El riesgo de "consecuencia de lo conocido" para H2
es menor de lo que escribí en la it. 2.

| ID | Hipótesis | Estado | Evidencia |
|---|---|---|---|
| H9 | La ventaja del atacante tardío con amortiguamiento frente al ruido local se reduce con más cúbits (o depende de L). | **no apoyada** (it. 6) | exp. 004 con L = 8 fijo: diferencia de medias 0,08→0,09 (p = 0,05) y 0,32→0,42 (p = 0,1) de 3 a 4 cúbits; amortiguamiento > local en 11/12 pares. La reducción de la it. 4 venía de comparar L distintos |
| H10 | Con ruido despolarizante local la capa más vulnerable es intermedia, no la última; con amortiguamiento es la última. | abierta, pista (it. 6) | exp. 004, n = 2, 3: local → capa 3–7 en 12/12; amortiguamiento → capa 7–8 en 9/12 |
| H11 | La protección de un conjunto de pruebas no es aditiva: pruebas que conmutan con el objetivo y entre sí (p. ej. XX e YY para ZZ) se refuerzan. | abierta, pista (it. 7) | n = 2: XX −0–3 %, YY −4–12 %, juntas −21–51 % |
| H12 | La ventaja del atacante aleatorio sobre el de una puerta fija desaparece cuando el estado atacado está muy mezclado (k cerca de L). | abierta, pista (it. 9) | exp. 006: cociente 1,000 en k = L en 9/9 casos; mínimo 0,77 en k = 1 (estado puro) |

**Matiz (it. 11) a H2, H9 y H10 tras el exp. 007 (circuitos en ladrillo):** la ventaja del amortiguamiento sobre el
ruido local en D(L)/D(1) **depende de la estructura del circuito**: en ladrillo, amortiguamiento > local solo en 6/15
casos, y con n = 4 el ruido local da un cociente mayor (2,38 frente a 2,21). H2 sigue apoyada en su parte "con
amortiguamiento atacar tarde da más daño" (cocientes 1,16–2,21), pero ya no es específico del ruido no unital. H10
(capa peor intermedia con ruido local) no se cumple en ladrillo con n = 3 (capa 7–8 en 6/6): pasa a **solo con Haar**.

| ID | Hipótesis | Estado | Evidencia |
|---|---|---|---|
| H13 | La compensación casi exacta del ruido local (D(L)/D(1) ≈ 1) en circuitos de Haar se debe a que mezclan como un 2-diseño y el ruido local se comporta como global; en circuitos poco mezcladores (ladrillo poco profundo) el ruido local favorece el ataque tardío tanto como el amortiguamiento. | abierta, pista (it. 11) | exp. 007: local ladrillo 1,54 (n = 3) y 2,38 (n = 4) frente a Haar 1,16 y 1,33; la diferencia está en T_mu(L), no en amp(O_k) ni en la pureza. Prueba posible: aumentar L o mezclar más y ver si el cociente vuelve a ≈ 1 |

**Actualización it. 12 (exp. 008):** H13 **apoyo débil** — con ladrillo y ruido local, D(L)/D(1) baja 1,65 → 1,46 → 1,39
(L = 8, 16, 24) hacia el valor de Haar (≈ 1,2), con mucha dispersión. H2 **reforzada en su forma asintótica** (ver H14).

| ID | Hipótesis | Estado | Evidencia |
|---|---|---|---|
| H14 | Dicotomía en profundidad: con ruido unital despolarizante el daño indetectable se apaga como (1−p)^L en **todas** las capas; con amortiguamiento el daño en la última capa se mantiene Θ(1) aunque L crezca, para cualquier estructura de circuito. | **mitad unital demostrada** (Lema 3, it. 12); mitad no unital **apoyada** (numérica) | Lema 3: D_mu(k) ≤ 2(1−p)^L‖O−Tr(O)I/d‖₂. Exp. 008, n = 3: con amortiguamiento D(L) = 0,21–0,29 en L = 24 (Haar y ladrillo); con ruido local 0,005–0,010. Cociente amort > local en 20/20 con L ≥ 16 |
| H15 | Con ruido despolarizante el daño indetectable y la señal honesta |⟨O⟩| se apagan al mismo ritmo, así que el daño **relativo** D/|⟨O⟩| no baja con la profundidad (el Lema 1 lo da exacto con ruido global). Con amortiguamiento podría ser distinto. | abierta, idea (it. 13) | Sale de la evaluación del Lema 3: la "seguridad por profundidad" coincide con la pérdida del resultado útil. Sin datos aún |

**Actualización it. 14 (exp. 009):** H15 **apoyada** y, para ruido global con mitigación por reescalado, **demostrada**
(corolario del Lema 1): el daño sobre el valor corregido es D₀(δ/η^L), no decreciente en L (10/10 numérico), y llega al
daño sin pruebas. Con ruido local y amortiguamiento, D* > |⟨O⟩| honesto en 60/60 circuitos y D*/|⟨O⟩| no baja con L
(medida ruidosa: señal casi 0 en circuitos aleatorios).

**Actualización it. 16 (exp. 010):** H14 (lado no unital) **reforzada**: con ruido T1 + T2 (desfase añadido,
T2/T1 = 0,2–2) el daño de la última capa se estanca en 0,13–0,25 hasta L = 56; no se apaga. Sigue sin demostrar.

| ID | Hipótesis | Estado | Evidencia |
|---|---|---|---|
| H16 | Con ruido mixto realista (T1 + T2 + error despolarizante de puerta) el daño de la última capa sigue estancado en un valor > 0 mientras la parte no unital no sea despreciable frente a la despolarizante. | abierta (it. 16) | Siguiente prueba: barrer la fracción despolarizante con γ fijo |

**Actualización it. 17 (exp. 011):** H16 **apoyada**: con error despolarizante de puerta p_dep = c·γ (c hasta 10) el daño
de la última capa sigue en meseta (no depende de L entre 50 y 200), más baja cuanto mayor c (c = 5: 32 % del valor sin
error de puerta; c = 10: 16 %). Mi predicción cuantitativa (seguir a z* del punto fijo de un cúbit) falla: baja más despacio.

| ID | Hipótesis | Estado | Evidencia |
|---|---|---|---|
| H17 | La meseta del daño de la última capa con ruido no unital decrece con γ (intensidad por capa) y con γ realista (≈ 10⁻⁴–10⁻³) podría ser pequeña; hay que medir su escala (¿∝ γ, ∝ √γ, constante?). | abierta (it. 17); **decisiva para la relevancia práctica de R8/R10** | γ = 0,1 → ≈ 0,18 (exp. 010); γ = 0,02 → ≈ 0,10 (exp. 011), con T2/T1 = 0,7 y sin error de puerta |

**Actualización it. 18 (exp. 012):** H17 **resuelta numéricamente**: la meseta escala como γ^α con α ≈ 0,5 (0,45–0,52 en
ladrillo y Haar, con y sin error de puerta). Con γ realista (4·10⁻⁴) queda ≈ 0,006–0,014, por debajo de δ = 0,02. Mi
predicción (α ≈ 0,4; daño 0,02–0,04) fue optimista.

| ID | Hipótesis | Estado | Evidencia |
|---|---|---|---|
| H18 | Heurística del paseo aleatorio: cada capa el amortiguamiento añade "orden" ≈ γ, las puertas lo dispersan en direcciones al azar y el ruido lo relaja a ritmo ≈ (1 + c)γ; el equilibrio da ‖ρ − I/d‖ ≈ √(γ/(1 + c)) y D ≈ ‖ρ − I/d‖₁. | conjetura con argumento heurístico (it. 18); no demostrada | α ≈ 0,5; D(c = 5)/D(c = 0) = 0,37–0,45 frente a 1/√6 = 0,41; D/‖ρ − I/d‖₁ = 0,85–1,32 |

**Actualización it. 19 (exp. 013):** H5 (una prueba de correlación barata reduce mucho D) **reforzada en el régimen
práctico**: correlaciones gratis −41–62 % con ruido de Heron. La capa y el tipo de ruido apenas influyen ahí.

**Actualización it. 21 (exp. 014, Lema 4):**

| ID | Hipótesis | Estado | Evidencia |
|---|---|---|---|
| H19 | En algoritmos cuyo estado honesto es casi simétrico por parejas (⟨SWAP⟩ ≈ 1), como QAOA en grafos con simetría, las correlaciones gratis XX e YY reducen el daño sobre objetivos ZZ mucho más (> 80 %) que en circuitos aleatorios. | apoyada en un caso (triángulo, it. 21); falta otro grafo y más cúbits | triángulo: −91–94 % con Heron frente a −8–61 % en el control; Lema 4 da el mecanismo |

**Actualización it. 22:** H19 recibe un apoyo indirecto: en 21 objetivos al azar sobre circuitos aleatorios (estados sin
simetría) la cota del Lema 4 es floja (D real = mediana 46 % de la cota) y no mejora al Lema 2 en mediana; en el estado
simétrico de QAOA es exacta. Falta la prueba directa con otro grafo (it. 23).

**Actualización it. 23 (exp. 015):** H19 **apoyada en parte**: la reducción crece con ⟨SWAP⟩ (correlación 0,87–0,88 con 6
puntos, 0,65–0,74 sin el caso gato), pero no la predice bien caso a caso (camino4 p = 2: SWAP 0,29 y reducción 65 %).

| ID | Hipótesis | Estado | Evidencia |
|---|---|---|---|
| H20 | Si el estado honesto es (casi) un gato de MaxCut, un ataque de Pauli de pocas puertas lleva al peor corte sin mover ninguna prueba de los ajustes todo-X/Y/Z; buscar esos ataques de Pauli es barato (4ⁿ casos, sin SDP) y debería estar en qguard. | abierta (it. 23) | ciclo4 p = 2: X en los cúbits 1 y 3 da la vuelta (C: −4 → +4) con 41 pruebas sin cambio |

**Actualización it. 24:** H20 **apoyada en parte**: la búsqueda de ataques de Pauli es barata (n = 6 en 5–39 s) y detecta
el gato del anillo de 4; pero el gato del anillo de 6 **no** es vulnerable (lo delatan las ZZ gratis a distancia 3), así
que "estado gato ⇒ volteo indetectable" depende del grafo. Fuera del gato no encuentra ataques de Pauli que pasen.
