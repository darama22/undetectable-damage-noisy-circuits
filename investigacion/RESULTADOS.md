# Resultados verificados

Solo entra aquí lo demostrado o comprobado numéricamente con intento de romperlo.
Cada resultado: tipo (demostrado / comprobado numéricamente), dónde está y si ya está en `qguard`.

## R1 — Lema 1: con ruido despolarizante global la capa atacada no importa (it. 1)
- **Tipo:** demostrado + comprobado numéricamente.
- **Enunciado:** D_mu(k) = (1−p)^L · D₀(δ/(1−p)^L) y D_u(k) = (1−p)^L · D₀ᵖᵘʳᵒ(δ/(1−p)^L), con D₀ el daño
  sin ruido sobre el estado ideal final. Vale para cualquier n, puertas, observable y pruebas.
- **Consecuencia útil:** el daño se calcula con UNA SDP sobre el estado ideal final, sin simular capas;
  y D ≤ (1−p)^L·(λ_max(O) − λ_min(O)).
- **Prueba:** `demostraciones/lema1_ruido_global.md`. **Numérica:** `experimentos/002_lema_ruido_global/`
  (error ≤ 9,1·10⁻⁸ en 400 casos de 2 cúbits y 48 de 3 cúbits; control negativo con ruido local falla por ≈ 0,2).
- **En qguard:** sí (it. 3), `qguard.circuito.dano_ruido_global` y orden `python -m qguard global`.

## R2 — En k = 1 el atacante con canal general no es más fuerte que el mixto-unitario (it. 1)
- **Tipo:** demostrado (cualquier ruido) + comprobado en los 3 barridos del exp. 001 (diferencia ≤ 3,2·10⁻⁸).
- **En qguard:** sí (it. 3), prueba `test_mixto_menor_o_igual_que_general_y_R2`; usado en el atajo del Lema 1.

## R3 — Lema 2: daño sin pruebas en forma cerrada y monotonicidades (it. 4)
- **Tipo:** demostrado + comprobado numéricamente (exp. 003).
- **Enunciado:** (i) sin pruebas, D_mu(k) = max(M_k − t_k, t_k − m_k) (desigualdad de von Neumann) y
  D_gen(k) = max(λ_max(O_k) − t_k, t_k − λ_min(O_k)); con pruebas, D ≤ esas cotas. (ii) amp(O_k) no decrece con k para
  cualquier ruido. (iii) con ruido unital, λ(ρ_{k+1}) ≺ λ(ρ_k).
- **Uso:** cota instantánea (sin SDP) del daño por capa; explica por qué con ruido unital hay compensación y por qué el
  atacante general gana atacando tarde. Con amortiguamiento (iii) falla (57/190 pasos): explicación parcial de H2.
- **Prueba:** `demostraciones/lema2_cota_sin_pruebas.md`. **Numérica:** `experimentos/003_cota_sin_pruebas/`.
- **En qguard:** sí (it. 8), `qguard.recomendar.cota_sin_pruebas` y `python -m qguard cota`.

## R4 — El efecto del amortiguamiento se mantiene con 4 cúbits (it. 6)
- **Tipo:** comprobado numéricamente (3 circuitos de Haar por caso; no demostrado).
- **Enunciado:** con L = 8, δ = 0,02 y pruebas locales, D(8)/D(1) con amortiguamiento supera al de ruido local
  despolarizante en 11 de 12 comparaciones emparejadas (n = 2, 3, 4; p = 0,05 y 0,1); con n = 4 y p = 0,1, medias 1,74
  frente a 1,33, y daño absoluto en k = 8 de ≈ 0,39 frente a ≈ 0,14. Con ruido global el cociente es 1 (R1).
- **Datos:** `experimentos/004_escalado/`. **Criterio de abandono 3 (sin patrón con 4 cúbits): no se cumple.**
- **En qguard:** no aplica directamente (es una observación); qguard ya calcula D(k) para n = 4 (lento: 40–350 s por capa).

## R5 — Defensa: las correlaciones "gratis" reducen el peor daño un 19–51 % (it. 7)
- **Tipo:** comprobado numéricamente (n = 2: 3 circuitos × 3 ruidos × 2 p, L = 8; n = 3: 2 circuitos × 3 ruidos, L = 4).
- **Enunciado:** añadir a las pruebas locales las correlaciones del mismo tipo que salen de los mismos 3 ajustes de
  medida (coste 0 shots extra) reduce max_k D(k) un 19–51 %; la mejor prueba única extra un 14–43 % (13–22 % con
  presupuesto de shots fijo para n = 2); la peor ≈ 0 %. La mejor prueba depende del circuito → hay que calcularla por
  circuito (capacidad 3 de qguard). El daño residual sigue siendo 0,25–0,49.
- **Datos:** `experimentos/005_defensa/`. **En qguard:** sí (it. 8), `qguard.recomendar.recomendar`; evaluación: 51,5 % de
  reducción media con gratis + 1 prueba recomendada frente a 8,6 % con una prueba al azar.

## R6 — El atacante de una sola puerta consigue el 77–100 % del daño del atacante aleatorio (it. 9)
- **Tipo:** comprobado numéricamente (2 cúbits, 3 ruidos, 3 circuitos, 3 capas; dos optimizadores no convexos coinciden).
- **Enunciado:** D_unitario/D_mixto ∈ [0,77; 1,00], media 0,955 (amortiguamiento), 0,982 (local), 0,999 (global); la
  diferencia es máxima con estado atacado puro (k = 1) y nula en k = L. Como el mixto-unitario se implementa eligiendo la
  puerta al azar en cada shot, **el valor de la SDP mixta es el peor caso realista**, y una sola puerta fija ya se acerca.
- **Consecuencia para qguard:** usar el mixto (exacto, convexo) como medida de riesgo es correcto y apenas sobreestima
  al atacante de una puerta. **Datos:** `experimentos/006_unitario_vs_mixto/`. **En qguard:** no requiere cambios; anotar en el README.

## R7 — Con circuitos estructurados la dicotomía unital / no unital de R4 no se mantiene (it. 11)
- **Tipo:** comprobado numéricamente (circuitos en ladrillo de puertas de 1 y 2 cúbits; n = 2, 3, 4; 3 circuitos por caso).
- **Enunciado:** con ruido despolarizante global D(k) sigue siendo exactamente constante (Lema 1, 12/12). Pero con ruido
  local D(8)/D(1) es tan grande o mayor que con amortiguamiento (n = 4, p = 0,1: 2,38 frente a 2,21; emparejado,
  amortiguamiento > local solo en 6/15). Con ambos ruidos locales **atacar tarde es peor** (cocientes 1,16–2,38 de media).
- **Corrección a R4 (no se borra R4):** R4 vale para capas de Haar sobre todo el registro; no es una propiedad general
  del ruido no unital. Lo robusto es: global → la capa no importa (demostrado); ruido local de cualquier tipo → atacar
  tarde suele ser peor, más o menos según cuánto mezcle el circuito.
- **Datos:** `experimentos/007_ladrillo/`. **En qguard:** `qguard.circuito.circuito_ladrillo` (it. 11) para generar estos
  circuitos; el análisis por capa de qguard ya era válido para cualquier circuito.

## R8 — Lema 3 y dicotomía en profundidad: el ruido despolarizante apaga el daño, el amortiguamiento no (it. 12)
- **Tipo:** (a) demostrado + comprobado numéricamente (90/90); (b) comprobado numéricamente (n = 3, L ≤ 24, 5 circuitos
  por caso, dos estructuras de circuito).
- **(a) Lema 3:** con ruido despolarizante local (o global) de parámetro p, cualquier puerta y cualquier capa k,
  D_mu(k) ≤ 2(1−p)^L·‖O − Tr(O)I/d‖₂·‖ρ_1 − I/d‖₂, con o sin pruebas. Prueba: `demostraciones/lema3_ruido_unital_apaga.md`
  (el ataque mixto deja fijo I/d + Cauchy–Schwarz + contracción de Pauli). No vale para el atacante general.
- **(b)** Con amortiguamiento el daño atacando en la última capa no se apaga (L = 24: 0,21–0,29), y D(L)/D(1) crece
  hasta 6–7; amortiguamiento > local en 20/20 casos emparejados con L ≥ 16, en Haar y en ladrillo. Mecanismo:
  ‖ρ_L − I/d‖₁ se queda en ≈ 0,27–0,35 porque el amortiguamiento no lleva el estado a I/d.
- **Consecuencia:** la dicotomía unital / no unital **sí es robusta**, pero en su forma de profundidad (circuitos largos),
  no en la de cocientes con L = 8 (R4 dependía de la estructura, R7). Es una versión de "peor caso por circuito" de la
  idea de Mele et al. (con ruido no unital solo importan las últimas capas).
- **Datos:** `experimentos/008_profundidad/` (figura `figura_profundidad.png`). **En qguard:** sí (it. 13):
  `cota_ruido_unital`, `cota_lema3_sin_simular`, `profundidad_minima`, `python -m qguard profundidad`, y aviso en el
  informe con amortiguamiento. Evaluación: cota floja (daño real 3–14 %); solo garantiza algo con L de cientos de capas.

## R9 — Con mitigación, la profundidad ayuda al atacante (corolario del Lema 1) (it. 14)
- **Tipo:** demostrado (ruido global, mitigación por reescalado) + comprobado numéricamente (10/10 series monótonas;
  control con qguard, error 10⁻¹⁶).
- **Enunciado:** con ruido global, el daño sobre el valor corregido ⟨O⟩_ruido/η^L es D₀(δ/η^L): no decrece con L y
  alcanza el daño sin pruebas cuando δ/η^L supera la amplitud de las pruebas. Mantener la protección exige shots ∝ η^{−2L}.
  Sin mitigación, en circuitos aleatorios (n = 3) el peor daño supera a la señal honesta en 60/60 casos.
- **Consecuencia:** el Lema 3 (el daño absoluto se apaga) **no** es una garantía de seguridad: la señal se apaga al mismo
  ritmo y las pruebas se debilitan. Prueba: `demostraciones/corolario_lema1_mitigacion.md`. Datos: `experimentos/009_dano_relativo/`.
- **En qguard:** no todavía (candidato: `--mitigacion reescalado` en `global`, que dé D₀(δ/η^L) y los shots necesarios).

## R10 — Con ruido T1 + T2 realista el final del circuito sigue siendo atacable (it. 16)
- **Tipo:** comprobado numéricamente (n = 3, ladrillo, 5 circuitos, T2/T1 = 0,2–2, L hasta 56).
- **Enunciado:** el daño máximo indetectable atacando en la última capa se estanca en ≈ 0,13–0,25 (según T2/T1) y no
  se apaga con L (hasta 56); con ruido despolarizante local, en las mismas condiciones, cae a 0,009 con L = 24. El desfase
  hace que el ataque temprano se apague aún más deprisa.
- **Consecuencia:** R8 no depende de usar amortiguamiento puro; vale con el T2/T1 de procesadores reales (≈ 0,6–1,1).
  Límite: γ por capa exagerado (L·γ es lo que cuenta) y sin error despolarizante de puerta (H16).
- **Datos:** `experimentos/010_t1t2/`. **En qguard:** sí (it. 16), ruido `t1t2` con parámetro `t2_t1` (`--ruido t1t2
  --t2-t1 0.7`), con 6 pruebas (T1 y T2 exactos, adjunto, JSON).

## R11 — El error despolarizante de puerta baja la meseta pero no la anula (it. 17)
- **Tipo:** comprobado numéricamente (n = 3, ladrillo, 5 circuitos, γ = 0,02, T2/T1 = 0,7, p_dep/γ = 0–10, L hasta 200).
- **Enunciado:** con ruido T1 + T2 + despolarizante de puerta, el daño máximo indetectable atacando en la última capa es
  constante en L (meseta) para todo p_dep/γ probado; vale ≈ 0,10 / 0,07 / 0,055 / 0,033 / 0,017 para p_dep/γ = 0 / 1 / 2 /
  5 / 10. Decrece más despacio que la polarización del punto fijo de un cúbit.
- **Alcance pendiente (H17):** la meseta también depende de γ (0,18 con γ = 0,1 frente a 0,10 con γ = 0,02); sin medir su
  escala con γ realista no se puede afirmar cuánto daño queda en un chip real.
- **Datos:** `experimentos/011_ruido_mixto/`. **En qguard:** sí (it. 17), parámetro `p_dep` del ruido `t1t2`
  (`--p-dep`), con prueba (33 en total).

## R12 — La meseta del daño final escala como √γ: en un chip real es pequeña (it. 18)
- **Tipo:** comprobado numéricamente (n = 3, ladrillo y Haar, 5 circuitos, γ de 0,1 a 0,001, L hasta 10 000).
- **Enunciado:** con ruido T1 + T2 (+ error de puerta c·γ), el daño máximo indetectable atacando en la última capa de un
  circuito muy profundo es ≈ A·√(γ/(1 + c)) (α = 0,45–0,52), y ≈ ‖ρ_L − I/d‖₁.
  **Actualización it. 31 (no borra lo anterior):** calculada directamente, sin extrapolar, con valores de Heron con fuente
  (ibm_torino: T1 = 160 µs, T2/T1 = 0,81, error 2Q mediano 0,51 %; ejemplo de IBM: CZ de 68 ns con error 0,23 %), capa de
  68–136 ns (γ = 4,3–8,5·10⁻⁴) y p_dep = 0,0023–0,0051: meseta 0,004–0,012 (media de 5 circuitos; máximo 0,014), a ≤ 10 %
  de la extrapolación y por debajo de δ = 0,02. Datos: `experimentos/012_escala_gamma/heron.py`, `r_heron.json`,
  `salida_heron.txt`. Extrapolado a IBM Heron (γ ≈ 4·10⁻⁴,
  c ≈ 5): ≈ 0,006 (0,014 sin error de puerta), menor que δ = 0,02.
- **Consecuencia (corrige el alcance de R8/R10/R11, que no se borran):** la meseta existe, pero con ruido realista es
  pequeña en valor absoluto. Lo que sí se mantiene: en ese régimen el atacante mueve el resultado tanto como toda la señal
  que queda (20/20 casos). La vulnerabilidad práctica importante está en circuitos de profundidad moderada (L·γ ≲ 1), donde
  el daño es grande con cualquier ruido, no en la meseta. Explicación heurística: H18.
- **Datos:** `experimentos/012_escala_gamma/`. **En qguard:** aviso a actualizar (el informe dice "no se apaga"; debe decir
  también "≈ √γ, pequeño con ruido realista").

## R13 — Con ruido realista y profundidad práctica, lo que decide el daño son las pruebas, no la capa ni el ruido (it. 19)
- **Tipo:** comprobado numéricamente (n = 3, ladrillo, 5 circuitos, L = 10/50/200, ruido de IBM Heron frente a
  despolarizante equivalente y sin ruido; 270 SDP, 0 violaciones del Lema 2).
- **Enunciado:** con γ = 4·10⁻⁴, T2/T1 = 0,7 y error de puerta 0,002 por capa, el daño máximo indetectable apenas cambia
  con la capa (≤ 12 %) ni con el tipo de ruido (2–5 % frente al despolarizante equivalente); con pruebas locales es
  0,92–0,94 (L = 10), 0,76–0,80 (L = 50) y 0,34–0,36 (L = 200), sobre un rango de 2. Las correlaciones gratis lo bajan
  un 41–62 %.
- **Consecuencia:** el mensaje práctico del paper para un usuario actual es de **defensa**: las diferencias entre ruidos y
  capas (R4, R7, R8, R10–R12) son efectos de estructura que importan en circuitos muy ruidosos o muy profundos; con ruido
  real y profundidad moderada, lo que manda es qué se comprueba.
- **Datos:** `experimentos/013_regimen_practico/`. **En qguard:** el aviso del informe y de la orden `cota` ahora lo dicen
  (it. 19) y remiten a `recomendar`.
- **Precisión (it. 20, no borra lo anterior):** las cifras de L = 200 son 0,335–0,357 con el ruido de Heron y 0,351–0,375
  con el despolarizante (medias de 5 circuitos en las capas 1, L/2 y L); "0,34–0,36" redondeaba las dos. La reducción del
  41–62 % incluye la referencia sin ruido; solo con el ruido de Heron es 41–55 %.
- **Actualización it. 33 (acota R13; no borra lo anterior):** repetido con los valores de Heron con fuente (it. 31; T1 =
  160 µs, T2/T1 = 0,81), mismos circuitos. Con capa de 68 ns y p_dep = 0,0023: casi igual (reducción 38–55 %, capa
  ≤ 13 %, daño −0,5 a −11 % frente a la it. 19). Con capa de 136 ns y p_dep = 0,0051 (mediana de ibm_torino, el caso más
  ruidoso): la reducción cae a 51 % (L = 10), 36 % (L = 50) y **4 % (L = 200)**, la capa llega al 18 % y el daño absoluto
  baja a 0,09 en L = 200. **R13 vale con ruido total moderado (p_dep·L ≲ 0,25), no en general:** cuando el circuito está
  casi del todo mezclado la defensa gratis se pierde, como en R17 (las pruebas de peso 2 se apagan antes), aunque ahí el
  daño absoluto ya es pequeño y, por R9/R17, grande si se corrige el ruido. 180 SDP, 0 violaciones del Lema 2, añadir
  pruebas nunca sube el daño; reproducido con SCS. Datos: `experimentos/013_regimen_practico/h_heron*.json`,
  `analizar_heron.py`, `salida_heron.txt`.

## R14 — Con QAOA las pruebas locales dejan dar la vuelta al resultado y las correlaciones gratis lo impiden (Lema 4) (it. 21)
- **Tipo:** comprobado numéricamente (QAOA MaxCut en el triángulo, 3 cúbits, p = 1–3, L = 5–13, ruido de Heron, ×10 y sin
  ruido, ataque en todas las capas; 552 SDP) + **Lema 4 demostrado** (`demostraciones/lema4_identidad_swap.md`).
- **Enunciado:** con solo pruebas locales el daño en el coste C es 2,92–3,00 con Heron (señal honesta −1, rango [−1, 3]):
  el tramposo lleva el corte máximo a casi ningún corte. Añadiendo XX e YY por pareja (gratis) baja a 0,17–0,28: −91–94 %
  (−96 % sin ruido, −64–83 % con Heron ×10). En el control aleatorio la misma defensa da −8–61 % con Heron.
- **Por qué:** XX + YY + ZZ = 2·SWAP − I ≤ I; si el estado honesto es simétrico en cada pareja, fijar XX e YY con
  tolerancia δ solo deja subir cada ZZ 2δ. En el óptimo del triángulo D = 6δ = 0,12, exacto. La cota vale para cualquier
  atacante y capa (0/81 violaciones); con ruido se afloja (0,20–0,32 frente a 0,17–0,28).
- **Consecuencia:** el efecto de la defensa gratis depende de la estructura del estado: muy grande en algoritmos con
  simetría (QAOA en grafos simétricos), variable en circuitos aleatorios. Refuerza R13.
- **Datos:** `experimentos/014_qaoa/`. **En qguard:** no todavía (la recomendación ya incluye las correlaciones gratis; falta
  la cota del Lema 4 como garantía instantánea).
- **Actualización it. 22:** en qguard como `cota_lema4` (orden `cota`, objetivos como suma de Paulis). Evaluación: exacta en
  QAOA (triángulo), 0/21 violaciones en circuitos aleatorios pero floja ahí (D real = 18–81 % de la cota, mediana 46 %;
  igual que el Lema 2 en mediana). Su valor está en estados casi simétricos (H19).

## R15 — En QAOA de 4 cúbits la defensa gratis va del 0 % al 89 % según el estado; un estado gato la anula (it. 23)
- **Tipo:** comprobado numéricamente (QAOA MaxCut, ciclo de 4, camino de 4 y cuadrado con diagonal, p = 1, 2, Heron y sin
  ruido; 72 SDP; exactas sin ruido y en k = 1, cota superior con Heron en k > 1).
- **Enunciado:** las correlaciones gratis reducen el peor daño sobre C un 61–89 % en 5 de 6 casos, y la reducción crece
  con ⟨SWAP⟩ medio de las aristas (correlación 0,87–0,88 con 6 puntos; 0,65–0,74 sin el caso gato). En el ciclo de 4 con
  p = 2, QAOA llega al óptimo exacto, un estado gato (|0101⟩ + |1010⟩)/√2 con ⟨SWAP⟩ = 0, y la reducción es 0–1 %: dos
  puertas X al final lo convierten en (|0000⟩ + |1111⟩)/√2 (el peor corte, C = +4) sin cambiar ninguna de las 41
  correlaciones de cualquier peso medibles con los ajustes todo-X/Y/Z.
- **Consecuencia:** cuanto mejor funciona QAOA en ese grafo (estado gato exacto), más indefenso queda el usuario ante
  pruebas de esos tres ajustes; un ataque de dos puertas basta. Hace falta otro ajuste de medida o pruebas no Pauli.
  Corrige el optimismo de R14: el 91–94 % del triángulo no es general.
- **Datos:** `experimentos/015_qaoa4/`. **En qguard:** no todavía (próximo paso: buscar ataques de Pauli que dan la
  vuelta sin mover las pruebas, sin SDP).

## R16 — Un buscador de ataques de Pauli detecta el fallo del gato al instante, pero no sirve como cota general (it. 24)
- **Tipo:** comprobado numéricamente (qguard capacidad 5; 23 casos de los exp. 013–015 + gatos de 5 y 6 cúbits).
- **Enunciado:** probando las 4ⁿ − 1 cadenas de Pauli como ataque en la última capa (sin SDP), el mejor ataque que pasa
  las pruebas da el 98–100 % del daño de la SDP en el gato del anillo de 4 y 0 en los otros 22 casos (no hay ataque de
  Pauli que pase moviendo el objetivo). Añadiendo de una en una las pruebas que delatan al mejor ataque (2 hacen falta;
  una sola no basta) el daño de la SDP baja de 8,00 a 0,24 sin ruido y de 7,65 a ≤ 0,83 con Heron.
- **Matiz que corrige H20:** el gato del anillo de 6 no es vulnerable: las correlaciones ZZ gratis entre cúbits a
  distancia 3 (que no son aristas) delatan el volteo. La vulnerabilidad total es propia del anillo de 4, donde las parejas
  que no son aristas están a distancia par.
- **Corrección (it. 26, no borra lo anterior):** los casos sin ataque de Pauli son 21, no 22 (23 casos en total, 2 del
  gato: sin ruido y con Heron). El "gato del anillo de 5" no es un gato: es la superposición uniforme de los cortes óptimos.
- **Datos:** `qguard/evaluacion/` (`evaluar_pauli.py`, `pauli_6cubits.py`). **En qguard:** sí (`python -m qguard pauli`).

## R17 — Con mitigación, el daño corregido crece con la profundidad también en QAOA y con ruido local; la defensa gratis se pierde antes con ruido local (it. 27)
- **Tipo:** comprobado numéricamente (QAOA: 5 estados, ruido despolarizante global y local tras el ataque, p = 0,01,
  L = 0–200, mitigación por reescalado con factores conocidos; 120 SDP; atajo comprobado con la simulación completa,
  ≤ 3,6·10⁻⁷).
- **Enunciado:** el daño sobre el valor corregido es no decreciente en L en 20/20 series. Con ruido local las pruebas de
  peso 2 (correlaciones gratis) pierden potencia el doble de rápido que las locales: su ventaja pasa de 63–96 % (L = 0) a
  40–72 % (L = 100) y 0 % (L = 200), frente a 43–74 % con ruido global en L = 200.
- **Consecuencia:** extiende R9 (demostrado solo para ruido global) a ruido local y a algoritmos con señal grande, y añade
  un matiz a la defensa: con mitigación y ruido local, las pruebas de más peso dejan de servir antes.
- **Datos:** `experimentos/016_mitigacion_qaoa/` (figura 5 del paper). **En qguard:** no todavía (próximo paso:
  `--mitigacion`).
- **Actualización it. 28:** en qguard (`analizar --mitigacion`, capacidad 6); reproduce el exp. 016. Con QAOA y ruido de
  Heron ×10 durante todo el circuito (antes y después del ataque) corregir sube el peor daño un 19–77 %.
  **Aviso para los valores con canal general:** con ruido fuerte la cota general puede estar muy lejos del mixto (triángulo
  p = 2, Heron ×10, k = L: 1,12 frente a 0,38). Con Heron normal el único hueco medido fue 0,006 (exp. 015).

## R18 — La defensa gratis se apaga con el ruido total antes que la señal (it. 34)
- **Tipo:** comprobado numéricamente (n = 3, ladrillo, 5 circuitos, ZZZ, δ = 0,02, ruido de Heron con fuente en el caso
  ruidoso: capa de 136 ns, p_dep = 0,0051; L = 10–300; 240 SDP, 0 violaciones del Lema 2).
- **Enunciado:** la reducción del peor daño con correlaciones gratis es 41–51 % hasta p_dep·L ≈ 0,4, cae a 28 % con
  p_dep·L ≈ 0,5 (queda un 25 % de la señal), 17 % con 0,77 (12 %) y ≈ 0 % con p_dep·L ≥ 1 (≤ 6 %). El daño sobre el valor
  corregido (D/η) crece a la vez: con gratis 0,40 (L = 10) → 1,04 (L = 100) → 1,70 (L = 150). Con L = 50 el daño en bruto con
  gratis ya es 1,8 veces la señal ruidosa (mediana).
- **Consecuencia:** acota R13 (it. 33): la defensa barata solo funciona con ruido total moderado, y se pierde mientras aún
  hay señal que el usuario querría corregir. Mecanismo coherente con R17 (las pruebas de peso 2 se apagan antes); no
  demostrado.
- **Límites:** η calculado con el circuito honesto; con D/η > 2 el valor corregido sale del rango físico (detectable).
- **Datos:** `experimentos/017_ruido_total/`. **En qguard:** sí, it. 36 (aviso cuando la señal restante η < 0,3).
- **Corrección it. 36 (no borra lo anterior):** el daño corregido medio de L = 300 en `salida.txt` (2,92) incluye un
  circuito con η = −0,0035 (la señal cambia de signo: reescalar no tiene sentido); sin él es 1,82. Y con ruido no unital
  (amortiguamiento, t1t2) dividir por η no es en general una corrección válida (el ruido añade un sesgo): los daños
  corregidos con `t1t2` (aquí y en la it. 28) son orientativos. En 2 cúbits con amortiguamiento p = 0,2 se vieron
  η = −3,97 y 0,007.
- **Actualización it. 37 (acota R18; no borra lo anterior):** con QAOA (exp. 016, ruido despolarizante local tras el ataque,
  sin ruido antes) la defensa gratis aguanta más: con un 13 % de señal todavía quita 40–72 % (frente a 17 % en circuitos
  aleatorios con 12 %), y cae a 0 % solo con ≈ 2 % de señal (L = 200). En QAOA el objetivo C = Σ ZZ es de peso 2, igual
  que las pruebas gratis, así que se apagan al mismo ritmo. **R18 ("se pierde antes que la señal") vale para el objetivo
  ZZZ de peso 3 en circuitos aleatorios; con objetivo de peso 2 la defensa dura casi tanto como la señal.** Los montajes
  difieren (ruido, ruido antes del ataque): comparación orientativa. Datos: `experimentos/016_mitigacion_qaoa/r18_qaoa.py`.

