# Bitácora de investigación

Una entrada por iteración. Solo se añade al final; las correcciones se hacen con entradas nuevas.

## Iteración 1 — 2026-12-03 — Lema del ruido global: D(k) no depende de la capa

**Pregunta:** con ruido despolarizante global, ¿es D(k) exactamente independiente de la capa k para todo
circuito, número de cúbits, observable y pruebas? ¿Hay una fórmula cerrada?

**Predicción:** sí. El ruido global conmuta con las puertas, así que todo el ruido se puede "empujar" al
final; el estado antes del ataque es a·ψ + (1−a)·I/d con a = (1−p)^{k−1} y lo que queda detrás multiplica
por (1−p)^{L−k+1}. Los dos factores se multiplican y dan (1−p)^L, sin k. Me haría cambiar de opinión que la
SDP directa con 3 cúbits diera valores distintos en distintos k, o que el atacante unitario sí dependiera de k.

**Qué hice:**
1. Montaje del proyecto (iteración 1): estructura `investigacion/`, `qguard/`, git; `max_dano.py`,
   `figura.py`, `barrido_*.json` y la figura movidos a `experimentos/001_dos_cubits/` sin cambios;
   instalado `cvxpy` 1.9.4.
2. Demostración completa en `demostraciones/lema1_ruido_global.md`: D_mu(k) = η^L·D₀(δ/η^L) y
   D_u(k) = η^L·D₀ᵖᵘʳᵒ(δ/η^L), η = 1−p, D₀ = daño sin ruido sobre el estado ideal final.
3. Experimento `experimentos/002_lema_ruido_global/verificar_lema.py` (4 pruebas A–D, semillas fijas).

**Herramienta:** ninguna capacidad nueva en qguard (solo el esqueleto de carpetas). R1 queda pendiente de pasar a qguard.

**Resultado:**
- A: los 400 valores `mixto` del barrido global del exp. 001 coinciden con la fórmula, error ≤ 9,1·10⁻⁸.
- B: 3 cúbits, L = 6, Z₁Z₂Z₃, 2 semillas × 2 p × 2 δ × 6 capas: error ≤ 2,3·10⁻⁸. P. ej. p = 0,05, δ = 0,01:
  D = 0,70644 en las 6 capas.
- C (control negativo, ruido local): la fórmula falla por 0,20–0,23, como debe.
- D: atacante unitario, 2 cúbits, L = 8: D_u igual en k = 1, 4, 8 (< 10⁻¹¹), y **menor** que el mixto
  (0,660 vs 0,683 con p = 0,05; 0,450 vs 0,457 con p = 0,1).
- Extra demostrado: en k = 1, canal general = mixto-unitario con cualquier ruido (ρ_1 es puro);
  confirmado en los tres barridos del exp. 001 (≤ 3,2·10⁻⁸).
- Archivos: `resultados.json`, `salida.txt`, `figura_lema1.png`, `README.md` en el exp. 002.

**Intento de romperlo:**
- Otro tamaño (3 cúbits), otro observable (Z₁Z₂Z₃), otras p (hasta 0,2), otras δ (0,01 y 0,05), otras
  semillas: se mantiene.
- Fallo del solucionador: CLARABEL dio 87 `optimal_inaccurate` y 1 fallo en SDP de 3 cúbits; se
  resolvieron con SCS (eps 10⁻⁹), todos `optimal`. Un desajuste de 1,2·10⁻⁴ en la primera ejecución era
  imprecisión de CLARABEL y desaparece con SCS.
- Método distinto: el atacante unitario (optimización local con reinicios, otra semilla por k) da el mismo
  valor en cada k, coherente con el lema.
- ¿Prueba vacía? El control con ruido local muestra que la comprobación sí distingue.
- ¿Trivial / publicado? La conmutación del ruido global es estándar (arXiv:2204.09725, 2307.11740). El lema
  es corto: sirve como caso de referencia, no como resultado principal. No he encontrado (2 búsquedas) que
  se haya aplicado al daño indetectable por capa.

**Conclusión:** apoyada y **demostrada** (H1). Además debilita H3: un atacante unitario puede ser
estrictamente más débil que el mixto sin que sea culpa del optimizador.

**Lo que he aprendido (explicado fácil):** el ruido global es como un "borrado aleatorio" que no le importa
qué puertas hay, así que da igual si ocurre antes o después del ataque: se puede mover todo al final. Si
el atacante ataca pronto, su cambio sufre mucho ruido después; si ataca tarde, el estado que manipula ya
viene muy "borroso" y no hay tanto que manipular. Ambos efectos se compensan exactamente. Por eso la
dependencia con la capa que vemos con amortiguamiento (T1) tiene que venir de que ese ruido sí "conoce"
la dirección |0⟩ y no conmuta con las puertas.

**Próximo paso:** revisión bibliográfica de novedad (H8): quién cita a QML-PipeGuard (2605.25066) y a Mele et
al. (2403.13927), y leer arXiv:2601.16317, el paper NDSS 2026 sobre backdoors en ZNE y arXiv:2605.03629.

## Iteración 2 — 2026-12-03 — Revisión de novedad: ¿alguien ha calculado D(k)?

**Pregunta:** ¿existe ya algún trabajo que calcule el daño máximo indetectable sobre un observable no comprobado
en función de la capa del ataque, del tipo de ruido o de la profundidad? ¿Lo hace alguien que cite a QML-PipeGuard
o a Mele et al.?

**Predicción:** no lo encontraré calculado tal cual, pero sí trabajos muy cercanos que acoten la desviación en las
propias pruebas (PipeGuard) o que estudien la posición de troyanos de forma empírica. Me haría cambiar de opinión
encontrar una SDP de peor caso por capa o una cota dependiente de la profundidad para ataques sigilosos.

**Qué hice:** 6 búsquedas web con formulaciones distintas; lista completa de quién cita a Mele et al. (81 trabajos)
y a PipeGuard (2) vía la API de Semantic Scholar; lectura de PipeGuard (hasta §5.2 al pie de la letra), de sus dos
citantes (arXiv:2609.17150, 2611.14376), de QNBAD (NDSS 2026, texto extraído del PDF), de arXiv:2601.16317,
2605.03629 y 2611.05722. Todo anotado en BIBLIOGRAFIA.md.

**Herramienta:** ninguna (iteración de bibliografía). Anotado en qué se diferencia el enfoque de PipeGuard, que es la
herramienta existente más parecida a qguard: PipeGuard detecta sustituciones; qguard cuantificará el peor daño que
pasa las pruebas y qué prueba lo reduce.

**Resultado:**
- Ninguno de los ~95 trabajos revisados (por título los 81 citantes de Mele; por contenido 8) calcula D(k).
- PipeGuard (lo más cercano): su Teorema 5.1 acota la desviación **en la familia de pruebas** entre δ_loc/√3 y δ_loc;
  no acota el daño en un observable no comprobado, no tiene SDP, no estudia profundidad ni tipo de ruido, y pide como
  problema abierto el "blind set" para sustituciones entrelazantes y no unitarias. Tampoco cuantifica cuánto reducen
  el daño las pruebas de correlación (solo su coste en shots) → hueco exacto para nuestra H5.
- arXiv:2609.17150 habla de "regiones ciegas de integridad", pero con definiciones de conjunto y sin magnitud ni ruido.
- Nadie entre los 81 citantes de Mele lo usa para seguridad (por título).
- Riesgo detectado: Mele et al. ya predicen que solo importan las últimas capas; esto anticipa cualitativamente H2.

**Intento de romperlo:** probé 6 formulaciones (incluidas "undetectable", "blind set", "tampering", "position
sensitivity", "worst case", "non-unital") y seguí citas hacia delante de los dos trabajos clave. Límites honestos:
Google Scholar no es accesible de forma automatizada; la primera llamada a Semantic Scholar falló por límite de
peticiones (429) y se repitió con éxito; de PipeGuard y de 2609.17150 una parte se leyó solo como resumen; no he
revisado quién cita a Roy et al. (2402.01552).

**Conclusión:** apoyada (H8) — no he encontrado trabajos que calculen D(k); el tema sigue siendo publicable. Pero el
resultado de amortiguamiento necesita un ángulo cuantitativo para no parecer consecuencia de Mele et al.

**Lo que he aprendido (explicado fácil):** lo que existe hoy son "detectores": comprueban si las pruebas cambian.
Nadie ha medido cuánto puede cambiar lo que NO se comprueba (el resultado que de verdad le importa al usuario)
mientras las pruebas siguen pasando, ni cómo eso depende de dónde ataca y del tipo de ruido. Es como la diferencia
entre tener un antivirus y saber cuál es el peor malware que tu antivirus no ve. Y hay un aviso: ya se sabe que con
ruido los circuitos "olvidan" el principio, así que nuestra aportación tiene que ser la cifra exacta, no la intuición.

**Próximo paso:** iteración 3 = herramienta. Pasar R1 y R2 a `qguard`: módulo con la SDP del daño máximo
(mixto-unitario y canal general), atajo exacto del Lema 1 para ruido global, CLI `python -m qguard`, pruebas pytest
que comparen con el exp. 002. (Iteración 4: amortiguamiento, leyendo primero el teorema exacto de Mele et al.)

## Iteración 3 — 2026-12-03 — qguard: primera capacidad (daño por capa y atajo del Lema 1)

**Pregunta:** ¿se puede convertir R1 y R2 en una herramienta reutilizable que, dado un circuito, un ruido y las
pruebas del usuario, calcule el daño máximo indetectable por capa, reproduzca exactamente los experimentos 001 y 002,
y en qué medida el atajo del Lema 1 ahorra cálculo?

**Predicción:** sí; el atajo debería ser unas L veces más rápido (una SDP en vez de L, y sin mayorización), con
error del orden de la precisión del solucionador (< 10⁻⁶). Me haría cambiar de opinión que la versión empaquetada
no reprodujera los barridos de 001 (señal de un fallo en el modelo de ruido generalizado a n cúbits).

**Qué hice:** búsqueda de herramientas parecidas (ver BIBLIOGRAFIA.md, it. 3); paquete `qguard/qguard/` con
`paulis.py`, `ruido.py` (global/local/amortiguamiento para n cúbits), `dano.py` (SDP con respaldo SCS),
`circuito.py` (simulación, imagen de Heisenberg, `analizar`, `dano_ruido_global`), `informe.py` (informe Markdown) y
CLI `python -m qguard analizar|global`; 14 pruebas pytest; evaluación en `qguard/evaluacion/`.

**Herramienta:** capacidad 1 (analizar por capa) y 1b (atajo exacto del Lema 1 para ruido global), más un informe
parcial de la capacidad 2 (capa más vulnerable con nivel BAJO/MEDIO/ALTO/CRÍTICO). Pruebas: 3 casos a mano (1 cúbit:
D = 2 sin prueba Z; D = δ si el objetivo se comprueba; D = 2·0,9³ = 1,458 con ruido global), R2, atajo = capa a capa en
3 cúbits, reproducción de 001 (global, amortiguamiento k = 1 y 20, local; mixto y general) y de 002 (3 cúbits), CLI.

**Resultado:** 14/14 pruebas pasan (11 s). Reproduce 001 y 002 con error ≤ 10⁻⁵. Atajo: 0,06 s frente a 2,1 s
(2 cúbits, L = 20, ≈ 35×) y 0,14 s frente a 10,3 s (3 cúbits, L = 6, ≈ 75×), diferencia ≤ 1,2·10⁻⁸. Ejemplo de
auditoría (2 cúbits, L = 20, amortiguamiento p = 0,1, semilla 1): capa más vulnerable 19 con D = 0,257; la menos,
capa 6 con D = 0,070. Archivos: `qguard/`, `qguard/evaluacion/capacidad1.json`, README con la evaluación.

**Intento de romperlo:** el ruido se reimplementó para n cúbits de forma independiente del código de 001 y aun así
reproduce sus datos en los tres modelos (si hubiera un error en el orden de los Kraus o del adjunto, los valores de
amortiguamiento en k = 20 no cuadrarían). Validaciones de entrada (puerta no unitaria, atajo con ruido no global)
comprobadas. Límite honesto: la SDP crece como 4ⁿ; con más de ~4 cúbits será lenta.

**Conclusión:** apoyada — la herramienta es exacta respecto a los experimentos y el atajo ahorra 35–75× sin pérdida.
No he encontrado herramientas que calculen este peor caso (COBALT QAI, QCIVET y PipeGuard detectan o escanean, no acotan).

**Lo que he aprendido (explicado fácil):** qguard funciona como un escáner de vulnerabilidades: le das tu circuito y
tus comprobaciones, y te dice "en la capa 19 alguien podría mover tu resultado 0,26 sin que tus pruebas se enteren".
Con ruido global no hace falta mirar capa a capa: una sola cuenta vale para todas, y es decenas de veces más rápida.
La parte de recomendar defensas todavía falta, porque aún no hemos verificado qué prueba extra funciona mejor.

**Próximo paso:** iteración 4 = teoría del amortiguamiento (H2): leer el teorema exacto de Mele et al. (2403.13927)
sobre ruido no unital y buscar una cota de D(k) que crezca con k; comprobarla con qguard en 2 y 3 cúbits.

## Iteración 4 — 2026-12-03 — Lema 2: por qué con amortiguamiento conviene atacar tarde (explicación parcial)

**Pregunta:** ¿hay una cota o mecanismo demostrable que explique por qué D(k) crece con k bajo amortiguamiento
(T1) pero no bajo ruido despolarizante? ¿Lo anticipa ya Mele et al.?

**Predicción:** el daño depende de dos factores: lo "puro" que llega el estado al ataque y cuánto amplifica el resto
del circuito el cambio. Con ruido unital el primero decrece y el segundo crece (compensación); con amortiguamiento el
primero no decrece porque el ruido empuja hacia |0⟩. Me haría cambiar de opinión que el orden de ρ_k bajo
amortiguamiento también decreciera monótonamente, o que la cota no siguiera la tendencia de D(k).

**Qué hice:** leí los teoremas exactos de Mele et al. (subagente de lectura; ~1/3 al pie de la letra). Demostré el
Lema 2 (`demostraciones/lema2_cota_sin_pruebas.md`): (i) forma cerrada del daño sin pruebas para atacantes mixto y
general (desigualdad de von Neumann) y que es cota superior con pruebas; (ii) amp(O_k) no decrece con k con cualquier
ruido; (iii) con ruido unital λ(ρ_{k+1}) ≺ λ(ρ_k) (matriz doblemente estocástica). Experimento 003 con qguard.

**Herramienta:** ninguna capacidad nueva (qguard se usó como motor del experimento). La cota del Lema 2 queda
candidata a capacidad (cálculo instantáneo sin SDP).

**Resultado:**
- (i) forma cerrada = SDP sin pruebas, error ≤ 5,1·10⁻⁹; D ≤ T en los 1200 pares de los barridos (0 violaciones).
- (ii) 0 violaciones en 570 pasos. (iii) Ky Fan de ρ_k nunca crece con global ni local (0/190); con amortiguamiento
  crece en 57/190 pasos.
- Tendencia: D(20)/D(1) medio frente a T(20)/T(1): global 1,00/1,00; local 1,11/1,03; amortiguamiento 1,96/1,54.
- 3 cúbits, L = 6: D(6)/D(1) = 1,15–1,48 (amortiguamiento) frente a 1,09–1,30 (local, mismos circuitos y p) y 1,00 (global).
- Archivos: `experimentos/003_cota_sin_pruebas/` (cota.py, control_local_3cubits.py, JSON, salida.txt, README).

**Intento de romperlo:** comparé la forma cerrada con la SDP (otro método); probé las desigualdades en los 3 ruidos y
10 circuitos; repetí H2 con 3 cúbits y con un control local con los mismos circuitos y p. Lo que salió en contra:
(1) la cota solo explica parte del efecto (1,54× de 1,96×): las pruebas también influyen; (2) con 3 cúbits la ventaja
del amortiguamiento sobre el ruido local es más pequeña (L distinto, no concluyente → H9). Literatura: Mele et al.
dan resultados **promedio** que valen para cualquier ruido no unitario, sin atacante ni pruebas; corrige mi nota de la
iteración 2 (el riesgo de "ya conocido" para H2 es menor).

**Conclusión:** apoyada parcialmente — mecanismo demostrado (palanca creciente siempre; desorden monótono solo con
ruido unital), explicación cuantitativa incompleta.

**Lo que he aprendido (explicado fácil):** el atacante necesita dos cosas: "material" (un estado ordenado que pueda
reordenar) y "palanca" (que lo que cambie llegue amplificado al final). Atacar tarde siempre da más palanca, porque
queda menos ruido que borre el cambio. Con ruido despolarizante, atacar tarde también significa encontrar un estado más
desordenado, y las dos cosas se compensan. Con T1 el ruido "ordena" hacia el 0, así que el material no se agota y gana
la palanca: atacar tarde sale a cuenta.

**Próximo paso:** iteración 5 = revisión de dirección obligatoria (novedad, mejor resultado, qué falta, criterios de
abandono). Después: defensa H5 y H9 con el mismo L.

## Iteración 5 — 2026-12-03 — Revisión de dirección (obligatoria)

**Pregunta:** ¿sigue siendo nuevo el tema?, ¿cuál es el mejor resultado?, ¿qué falta para un paper?, ¿hay que cambiar
de enfoque?, ¿se cumple algún criterio de abandono?

**Predicción:** sigue siendo nuevo; el mejor resultado es la diferencia unital / no unital; el mayor riesgo es que el
patrón no escale a 4 cúbits; no hace falta girar.

**Qué hice:** repasé ESTADO, HIPOTESIS, RESULTADOS y la bitácora; 2 búsquedas nuevas de novedad (BIBLIOGRAFIA it. 5);
reescribí ESTADO.md con la revisión completa y un orden de prioridades.

**Herramienta:** ninguna (revisión). Decisión: la defensa y qguard ganan peso en las próximas iteraciones.

**Resultado:** sin trabajos nuevos que calculen D(k); nueva línea a citar: verificación criptográfica de observables
delegados (arXiv:2510.08548, 2005.01510). Mejor resultado: dicotomía unital / no unital (R1 + R3 + H2). Falta, por
riesgo: escalado a 4 cúbits con L fijo, defensa H5 con coste en shots, H2 cuantitativa, H3, circuitos estructurados y
ruido realista. No se cumple ningún criterio de giro ni de abandono; el criterio 3 (patrón con 4 cúbits) está sin comprobar.

**Intento de romperlo:** me hice las preguntas del revisor hostil: (1) ¿es trivial? El Lema 1 sí casi; por eso es caso
base. (2) ¿Ya conocido? Mele et al. no distinguen unital/no unital y son promedios. (3) ¿Realista? Punto débil: el
usuario necesita conocer el valor honesto de sus pruebas (referencia de confianza); anotado como limitación. (4) ¿Escala?
No lo sé: la evidencia con 3 cúbits es más débil que con 2 (H9). Por eso la próxima iteración ataca justo eso.

**Conclusión:** apoyada — seguir con el tema, priorizando el escalado y la defensa.

**Lo que he aprendido (explicado fácil):** el proyecto ya tiene una "historia": con unos tipos de ruido da igual dónde
ataques, con otros (el más común en hardware real, T1) conviene atacar al final. Pero una historia con 2 y 3 cúbits no
basta: si con 4 desaparece, no hay paper. Antes de pulir nada hay que comprobar que el efecto aguanta al crecer.

**Próximo paso:** iteración 6 = experimento de escalado con 2, 3 y 4 cúbits, mismo L = 8, ruidos local, amortiguamiento
y global, p ∈ {0,05; 0,1}, δ = 0,02, 3 semillas; medir D(L)/D(1).

## Iteración 6 — 2026-12-03 — Escalado a 4 cúbits: el efecto del amortiguamiento aguanta

**Pregunta:** con la misma profundidad (L = 8), ¿sigue siendo D(L)/D(1) mayor con amortiguamiento que con ruido
local al pasar de 2 a 3 y 4 cúbits? ¿Se cumple el criterio de abandono 3 (sin patrón con 4 cúbits)?

**Predicción:** el efecto se mantiene pero más pequeño con más cúbits (como sugería la it. 4, H9). Me haría cambiar de
opinión que con 4 cúbits el cociente del amortiguamiento no superara al del ruido local.

**Qué hice:** script `experimentos/004_escalado/escalado.py` (qguard como motor), mismos circuitos para ambos ruidos;
medí antes una SDP de 4 cúbits (35–110 s) y por eso con n = 4 solo calculé k ∈ {1, 4, 8}, en 4 procesos paralelos;
n = 2, 3 con todas las capas. Análisis y figura en `analizar.py`.

**Herramienta:** ninguna capacidad nueva; qguard funcionó con 4 cúbits sin cambios (lento: 40–350 s por SDP).

**Resultado:**
- D(8)/D(1) medio, local / amortiguamiento: n = 2: 1,13/1,38 (p = 0,05) y 1,25/2,11 (p = 0,1); n = 3: 1,10/1,18 y
  1,16/1,48; n = 4: 1,21/1,30 y 1,33/1,74. Amortiguamiento > local en 11/12 pares.
- La ventaja no se reduce de 3 a 4 cúbits (0,08→0,09; 0,32→0,42): **H9 no apoyada**; la reducción de la it. 4 venía de
  comparar L distintos.
- Hallazgo nuevo: con ruido local la capa peor es **intermedia** (3–7 en 12/12 casos, n = 2, 3); con amortiguamiento es
  la última o penúltima en 9/12 (H10).
- Archivos: `r_*.json`, `log_*.txt`, `resumen.json`, `capa_peor_n23.txt`, `figura_escalado.png`, README.

**Intento de romperlo:** comparación emparejada (mismos circuitos) para descartar que fuera azar de los circuitos; dos p;
la excepción (n = 2, p = 0,05, semilla 203) muestra que en circuitos concretos puede invertirse. Solver: 34/228 SDP con
aviso de CLARABEL, resueltas con SCS. En k = 1 usé la SDP general, exacta por R2. Límites: solo 3 circuitos por caso,
solo circuitos de Haar, y para n = 4 solo 3 capas (puede que el máximo esté en otra capa).

**Conclusión:** apoyada (H2 con 4 cúbits) y refutada mi predicción de que el efecto se encogía (H9). El criterio de
abandono 3 no se cumple.

**Lo que he aprendido (explicado fácil):** el resultado principal no era un efecto de usar pocos cúbits: con 4 cúbits
el atacante sigue sacando bastante más ventaja de atacar al final cuando el ruido es de tipo T1 (casi el triple de daño
absoluto que con ruido despolarizante). Y apareció algo curioso: con ruido despolarizante el sitio más peligroso no es
ni el principio ni el final, sino el medio del circuito. Eso justifica que qguard analice capa a capa.

**Próximo paso:** iteración 7 = defensa (H5): cuánto baja D al añadir una prueba de correlación (X₁X₂, Z₁Z₂ parcial, etc.)
con 2 y 3 cúbits y los tres ruidos, y su coste en shots (δ ∝ 1/√shots).

## Iteración 7 — 2026-12-03 — Defensa: cuánto ayudan las pruebas de correlación (H5)

**Pregunta:** ¿cuánto baja el peor daño indetectable max_k D(k) al añadir pruebas de correlación a las pruebas
locales? ¿Hay una prueba "mejor" universal? ¿Qué cuesta en shots?

**Predicción:** una prueba de correlación bien elegida reducirá mucho el daño (> 50 %), y será la misma para todos los
circuitos (algo tipo XX). Me haría cambiar de opinión que la reducción fuera pequeña o que la mejor prueba cambiara
de circuito a circuito.

**Qué hice:** `experimentos/005_defensa/defensa.py` con qguard: para cada circuito comparé las pruebas locales con
(a) cada Pauli de peso 2 añadida (8 candidatas con n = 2, 27 con n = 3), (b) el paquete "gratis" de correlaciones que se
obtienen de los mismos 3 ajustes de medida, (c) cada candidata con presupuesto de shots fijo (δ ×√(4/3)). 9 ejecuciones
en paralelo (≈ 12 min). Probé antes una versión pequeña (7 s).

**Herramienta:** ninguna capacidad nueva aún; el resultado (R5) justifica la capacidad 3 (recomendar pruebas por
circuito), que va en la iteración 8.

**Resultado:** reducción media del peor daño: paquete gratis 19–51 %; mejor prueba única 14–43 %; con presupuesto fijo
13–22 % (n = 2) y 2–15 % (n = 3); peor prueba única ≈ 0 %. La mejor prueba única cambia de un circuito a otro (n = 2: XZ,
ZX, YX, YZ, ZY). XX sola 0–3 %, YY sola 4–12 %, juntas 21–51 %. Daño residual 0,25–0,49. Tabla completa en el README del
experimento; figura `figura_defensa.png`.

**Intento de romperlo:** ¿explicación trivial? La sinergia XX+YY tiene una explicación algebraica sencilla (XX·YY = −ZZ en
2 cúbits), así que no la vendo como sorpresa; para n = 3 la mejor fue ZZI (también del paquete gratis), coherente. ¿Fallo
del optimizador? Las SDP son convexas y qguard reproduce los experimentos previos; con ruido global los valores por capa
son iguales (Lema 1), lo que sirve de control. Límites: pocos circuitos (2–3), n = 3 con L = 4, solo δ = 0,02, y la
premisa de que el usuario conoce los valores honestos de las pruebas (también de las correlaciones). Mi predicción falló
en dos puntos: la reducción con una sola prueba es moderada (14–43 %, no > 50 %) y no hay una prueba universal.

**Conclusión:** apoyada con matices — las correlaciones ayudan, sobre todo las que salen gratis de los ajustes que ya se
miden, pero la mejor prueba depende del circuito y el daño residual sigue siendo alto.

**Lo que he aprendido (explicado fácil):** es como las reglas de un firewall: añadir una regla al azar casi no sirve, pero
la adecuada para tu red ayuda mucho, y cuál es la adecuada depende de tu red. Además hay reglas "gratis": midiendo igual
que antes, se pueden comprobar más cosas (correlaciones entre cúbits) sin pagar nada, y eso solo ya quita entre una
quinta parte y la mitad del daño posible. Pero no lo elimina: un atacante listo sigue teniendo margen.

**Próximo paso:** iteración 8 = qguard, capacidad 3: dado un circuito, recomendar el paquete gratis y la(s) prueba(s)
extra que más reducen max_k D(k) (búsqueda voraz), con su coste en shots; pruebas pytest contra el exp. 005.

## Iteración 8 — 2026-12-03 — qguard: recomendar pruebas (capacidad 3) y cota instantánea

**Pregunta:** ¿puede qguard recomendar, para un circuito concreto, qué pruebas añadir para reducir el peor daño, con su
coste en shots, y cuánto mejora eso frente a no hacer nada o elegir una prueba al azar?

**Predicción:** la recomendación (gratis + 1 prueba voraz) reducirá el peor daño en torno al 40–50 % con +33 % de shots, y
una prueba al azar < 10 %. Me haría cambiar de opinión que la recomendación no superara claramente al azar.

**Qué hice:** búsqueda de herramientas parecidas (BIBLIOGRAFIA it. 8); módulo `qguard/qguard/recomendar.py` (ajustes de
medida con fusión voraz, shots (z/δ)², correlaciones gratis, búsqueda voraz de pruebas extra, modo de presupuesto fijo,
cota del Lema 2); órdenes CLI `recomendar` y `cota`; 5 pruebas nuevas; evaluación `qguard/evaluacion/evaluar_capacidad3.py`.

**Herramienta:** capacidad 3 (recomendar pruebas con coste en shots, desde R5) y 3b (cota sin pruebas, desde R3). Pruebas: a
mano (ajustes de las pruebas locales = todo-X/Y/Z; (3/0,02)² = 22 500 shots), reproducción del exp. 005 (base y gratis con
error ≤ 10⁻⁵ y la misma mejor prueba única), cota = SDP sin pruebas y ≥ D con pruebas. 19/19 pasan.

**Resultado:** reducción media del peor daño en 18 circuitos de 2 cúbits: prueba al azar 8,6 %; mejor prueba única 24,5 %;
correlaciones gratis 37,2 % (0 shots extra); **gratis + 1 recomendada 51,5 %** (+22 500 shots, +33 %). Archivos:
`qguard/evaluacion/capacidad3.json`, README de qguard actualizado.

**Intento de romperlo:** la recomendación reproduce exactamente las cifras del exp. 005 (mismo circuito, misma mejor prueba);
la comparación con el azar usa todas las candidatas, no una sola tirada. Límites: búsqueda voraz (no garantiza el mejor par),
solo pesos 2, solo 2 cúbits en la evaluación (con 3 cúbits la búsqueda es ~10× más lenta), y supone que el usuario conoce
los valores honestos de las pruebas. Coste: 133 s para 18 recomendaciones.

**Conclusión:** apoyada — qguard ya recomienda defensas y mejora claramente al azar (51,5 % frente a 8,6 %).

**Lo que he aprendido (explicado fácil):** qguard ya no solo dice "esta capa es vulnerable", sino "añade estas comprobaciones,
te costarán tantas medidas más, y el peor ataque posible bajará de 0,65 a 0,49". Lo más rentable son las comprobaciones
gratis: con las mismas medidas que ya haces se pueden calcular correlaciones entre cúbits que antes se tiraban.

**Próximo paso:** iteración 9 = H3: ¿el atacante de una sola puerta (lo realista) se queda lejos del mixto? Optimizador local
con más reinicios + comparación con amortiguamiento (semilla 3, p = 0,1, donde salió 0,13 frente a 0,17). Iteración 10:
revisión + borrador del paper + Q-DAY.

## Iteración 9 — 2026-12-03 — ¿Pierde mucho el atacante que solo inserta una puerta? (H3)

**Pregunta:** ¿cuánto daño pierde un atacante que inserta una sola puerta fija frente al que elige la puerta al azar
en cada shot (mixto-unitario)? ¿Era la diferencia 0,13 frente a 0,17 de CONTEXTO.md un fallo del optimizador?

**Predicción:** la diferencia es real (ya vista con ruido global en la it. 1) pero pequeña (< 10 % de media), y mayor en
k = 1, donde el estado es puro. Me haría cambiar de opinión que más reinicios u otro optimizador cerraran la diferencia.

**Qué hice:** `experimentos/006_unitario_vs_mixto/unitario.py`: atacante unitario con dos optimizadores independientes
(SLSQP con restricciones; penalización + L-BFGS-B), 10 y 25 reinicios, semillas distintas; mixto por SDP (qguard). 2 cúbits,
L = 10, p = 0,1, 3 ruidos × 3 circuitos × k ∈ {1, 5, 10}. El primer lanzamiento se perdió al apagarse el ordenador; hice el
script reanudable y lo relancé (9 procesos, ≈ 10 min).

**Herramienta:** ninguna capacidad nueva. Conclusión para qguard: medir el riesgo con el atacante mixto es lo correcto (es
realista y casi igual al de una puerta). Anotado en RESULTADOS (R6).

**Resultado:** D_u/D_mu entre 0,771 y 1,000; medias 0,999 (global), 0,982 (local), 0,955 (amortiguamiento). Igualdad (≥ 0,999)
en 15/27 casos. El caso de CONTEXTO (amortiguamiento, semilla 3, k = 1) se reproduce: 0,1297 frente a 0,1683. Con k = L el
cociente es 1,000 en 9/9 casos.

**Intento de romperlo:** dos optimizadores con dos números de reinicios dan exactamente el mismo valor en las 27 filas, así
que no es un mínimo local mal encontrado (aunque sigue siendo una cota inferior: no puedo demostrar que sea el óptimo global).
Explicación posible de que la diferencia desaparezca en k = L: el estado está muy mezclado (pureza 0,28–0,38) y la órbita
unitaria ya cubre las direcciones útiles; no lo he demostrado (H12). Límites: solo 2 cúbits (el unitario con 3 cúbits tiene
63 parámetros y sería mucho más lento) y una sola p.

**Conclusión:** H3 refutada en parte — una sola puerta no siempre llega al máximo (hasta 23 % menos), pero de media se
queda muy cerca (95–100 %); y el atacante aleatorio por shot es realista, así que el valor mixto es el que importa.

**Lo que he aprendido (explicado fácil):** un proveedor malicioso no tiene por qué meter siempre la misma puerta: puede
tirar un dado en cada ejecución y meter una u otra. Eso le da un poco más de margen (hasta un 23 % más en el peor caso),
sobre todo si ataca al principio del circuito, cuando el estado todavía es "limpio". Para el defensor, la conclusión es
cómoda: el cálculo convexo de qguard ya mide el peor caso realista.

**Próximo paso:** iteración 10 = revisión periódica (cada 5) + actualización del borrador del paper en inglés (cada 10) +
primera entrada divulgativa de Q-DAY con la figura más clara.

## Iteración 10 — 2026-12-03 — Revisión de dirección, borrador del paper v1 y primera entrada de Q-DAY

**Pregunta:** con R1–R6, ¿se puede contar ya una historia de paper coherente y honesta? ¿Qué es lo que más falta?
¿Sigue sin haber trabajos que calculen D(k)?

**Predicción:** la historia se sostiene alrededor de la dicotomía unital / no unital más la defensa barata; lo más débil
será el realismo (circuitos de Haar, ruido de juguete). Me haría cambiar de opinión encontrar un trabajo que ya calcule D(k).

**Qué hice:** (1) reescribí `paper/borrador.md` en inglés con todas las secciones (Abstract, Introduction, Related Work,
Model, Results R1–R6 + qguard, Discussion, Limitations), con cada resultado marcado como proved / numerically checked /
conjecture; (2) primera entrada de Q-DAY (`qday/01_donde_esconder_el_cambio.md`) con la figura del daño por capa del exp.
001, la más clara (tres paneles: plano, casi plano, sube); (3) una búsqueda extendida de novedad; (4) revisión en ESTADO.

**Herramienta:** sin cambios en qguard; su evaluación se resume en el paper con el coste en shots.

**Resultado:** el borrador cabe en una historia: modelo SDP → Lema 1 (la capa no importa con ruido global) → Lema 2
(mecanismo parcial) → dicotomía con 2–4 cúbits → defensa → atacante realista → herramienta. La búsqueda solo añade
arXiv:2611.26436 (esconder una desviación en el ruido que calibra un repetidor no fiable): mismo espíritu, otro escenario.

**Intento de romperlo:** releí cada número del borrador contra RESULTADOS.md y el README de qguard. Corregí dos cosas antes
de guardar: el número de configuraciones de R5 (había escrito 27, son 9 configuraciones con 24 circuitos) y una frase que
decía que los circuitos de evaluación de qguard eran "held-out", lo cual no puedo asegurar; ahora dice que vienen del mismo
conjunto aleatorio. Punto débil que un revisor verá primero: las capas son unitarias de Haar sobre todo el registro, no
puertas de 2 cúbits, y el ruido no es de un chip real.

**Conclusión:** seguir con el tema (ningún criterio de abandono), pero dar prioridad al realismo: circuitos estructurados y
después ruido calibrado de IBM.

**Lo que he aprendido (explicado fácil):** escribir el paper obliga a ordenar: lo que de verdad aporta es "el tipo de ruido
decide en qué paso del circuito es más peligroso un ataque" y "mirar las correlaciones que ya tienes es la defensa más
barata". Todo lo demás es apoyo.

**Próximo paso:** iteración 11: repetir R4 con circuitos en ladrillo de puertas de 2 cúbits (n = 3, 4).

## Iteración 11 — 2026-12-03 — ¿Sobrevive la dicotomía con circuitos estructurados?

**Pregunta:** el resultado central (con amortiguamiento atacar tarde da mucho más daño que con ruido local; R4) ¿se
mantiene si las capas son puertas de 1 y 2 cúbits entre vecinos (ladrillo) en vez de una unitaria de Haar sobre todo el
registro?

**Predicción (escrita antes de ver los datos):** la dicotomía se mantiene (amortiguamiento > local en cociente), pero el
ruido local dependerá más de k que con Haar, porque el ladrillo mezcla menos y la aproximación despolarizante global
(arXiv:2601.16317) se cumple peor. Me haría cambiar de opinión que el local igualara o superara al amortiguamiento.

**Qué hice:** `circuito_ladrillo` en qguard (con prueba: una capa par de 4 cúbits no correlaciona los pares (0,1) y (2,3)).
Exp. 007: mismo protocolo que el 004 (L = 8, δ = 0,02, pruebas locales, objetivo Z⊗…⊗Z) con n = 2, 3 (todas las capas,
p = 0,05 y 0,1) y n = 4 (k = 1, 4, 8; p = 0,1), ruido local, amortiguamiento y global de control. 9 procesos, ≈ 25 min,
script reanudable.

**Herramienta:** qguard gana `circuito_ladrillo` (20 pruebas pasan) y un aviso en el README: la capa más peligrosa
depende de la estructura, hay que calcularla para cada circuito.

**Resultado:** la predicción falla en su parte principal. D(8)/D(1) medio con p = 0,1: n = 3, local 1,54 frente a
amortiguamiento 1,33; n = 4, local 2,38 frente a 2,21 (con Haar: 1,16/1,48 y 1,33/1,74). Emparejado: amortiguamiento >
local solo en 6/15 (con Haar 11/12). La segunda parte se cumple: el ruido local depende mucho más de k. Global: 1,000 en
12/12. Con ruido local y n = 3 la capa más vulnerable es la 7–8 (6/6), no intermedia como con Haar (H10).

**Intento de romperlo:** (1) los 84 valores de k = 1 y 8 respetan la cota del Lema 2 (0 violaciones); (2) el control
global da exactamente el Lema 1; (3) mecanismo: amp(O_k) y la pureza de ρ_k son casi iguales en ladrillo y Haar; lo que
cambia es la cota sin pruebas en k = L con ruido local (n = 4: 0,20–0,23 frente a 0,14–0,15), y esa cota reproduce el
cociente. No sé todavía por qué. Límite: 3 circuitos por caso; la misma p no es la misma intensidad en los dos ruidos
(por eso comparo cocientes y no valores absolutos).

**Conclusión:** R4 queda acotado a capas de Haar (R7, corrección añadida, sin borrar R4). Lo robusto es: global → la
capa no importa (demostrado); ruido local de cualquier tipo → atacar tarde suele ser peor, en una cantidad que depende de
la estructura del circuito. Anotado en el paper que el Abstract y la Discussion exageran la dicotomía.

**Lo que he aprendido (explicado fácil):** las puertas aleatorias "gigantes" sobre todos los cúbits revuelven tanto el
estado que el ruido local acaba pareciendo ruido global, y por eso daba casi igual dónde atacar. Con circuitos más
parecidos a los reales, que solo tocan cúbits vecinos, eso ya no pasa y atacar al final es más dañino con cualquier ruido
local. Un resultado que parecía "física del ruido" era en parte un efecto del tipo de circuito de prueba.

**Próximo paso:** iteración 12: probar H13 subiendo L con ladrillo y ruido local (n = 3).

## Iteración 12 — 2026-12-03 — Profundidad: ¿se apaga el daño? (H13) y Lema 3

**Pregunta:** si la compensación del ruido local en circuitos de Haar se debe a que mezclan mucho (H13), ¿baja el
cociente D(L)/D(1) con ruido local cuando el ladrillo se hace más profundo (L = 8, 16, 24)?

**Predicción (escrita antes de los datos):** sí, el cociente con ladrillo y ruido local se acerca al de Haar (≈ 1,2) al
crecer L. Me haría cambiar de opinión que no se acerque, o que con Haar también crezca mucho con L.

**Qué hice:** exp. 008: n = 3, p = 0,1, L ∈ {8, 16, 24}, k ∈ {1, L/2, L}, 5 circuitos, Haar y ladrillo, ruido local y
amortiguamiento (180 SDP, 4 procesos reanudables, ≈ 3 min). Al ver los datos busqué el mecanismo con la cota
D_mu ≤ amp(O_k)·‖ρ_k − I/d‖₁ y de ahí saqué y demostré el Lema 3.

**Herramienta:** ninguna capacidad nueva esta vez; la cota del Lema 3 es instantánea y queda como siguiente tarea de
qguard (iteración 13).

**Resultado:** (1) H13: apoyo débil (ladrillo + local: 1,65 → 1,46 → 1,39; dispersión 1,05–1,85). (2) Lo inesperado: con
amortiguamiento el cociente se dispara con L (Haar 1,57 → 2,92 → 7,00; ladrillo 1,67 → 2,79 → 6,42) y el daño atacando
al final **no se apaga** (L = 24: 0,21–0,29), mientras que con ruido local se apaga en todas las capas (0,005–0,010).
Amortiguamiento > local en 20/20 casos emparejados con L ≥ 16. (3) **Lema 3 (demostrado):** con ruido despolarizante,
D_mu(k) ≤ 2(1−p)^L‖O − Tr(O)I/d‖₂‖ρ_1 − I/d‖₂ para todo k.

**Intento de romperlo:** 0 violaciones de la cota del Lema 2 (120 filas); la cota de mezcla se cumple en 180/180; el Lema 3
en 90/90 (es flojo: el daño real es el 1–14 % de la cota). Revisé los pasos de la prueba con el ruido tal y como está
programado (`qguard/ruido.py`: cada cúbit encoge sus Paulis no triviales por 1 − p). Límites: solo n = 3 y p = 0,1; que
D(L) no se apague con amortiguamiento es numérico (H14), no lo he demostrado; no vale para el atacante general.

**Conclusión:** la dicotomía unital / no unital que la it. 11 parecía tumbar vuelve en una forma más fuerte y robusta:
**en profundidad**. Ruido despolarizante → el daño indetectable se apaga en todas las capas (Lemas 1 y 3); amortiguamiento
→ el final del circuito sigue siendo atacable. Esto debería ser el núcleo del paper.

**Lo que he aprendido (explicado fácil):** un ataque "aleatorio por shot" no puede hacer nada sobre un estado que ya es
ruido puro (I/d). El ruido despolarizante empuja todo hacia ese ruido puro, así que en circuitos largos no queda nada que
manipular en ningún punto. El amortiguamiento, en cambio, empuja hacia |000⟩, que es un estado "ordenado": al final del
circuito siempre queda algo que el atacante puede mover sin que se note.

**Próximo paso:** iteración 13: qguard — cota del Lema 3 y aviso de "ruido no unital: últimas capas atacables".

## Iteración 13 — 2026-12-03 — qguard: cota del Lema 3 y aviso de ruido no unital

**Pregunta:** ¿le sirve a un usuario la cota del Lema 3 (daño ≤ 2(1−p)^L√(d−1) en todas las capas, con ruido
despolarizante)? ¿Para qué circuitos da una garantía útil?

**Predicción:** correcta pero floja; útil para circuitos de 3–5 cúbits con L de decenas de capas y p ≈ 0,05–0,1, e inútil
para circuitos grandes con p pequeño. Me haría cambiar de opinión una violación en las pruebas o que fuera útil en circuitos
de tamaño realista.

**Qué hice:** en `qguard/recomendar.py`: `cota_ruido_unital(c, O)` (rechaza amortiguamiento con un error que explica por
qué), `cota_lema3_sin_simular(n, L, p)` y `profundidad_minima(n, p, eps)`; orden CLI `python -m qguard profundidad`; la
orden `cota` muestra la del Lema 3 o el aviso; el informe de `analizar` añade un aviso según el ruido (`aviso_ruido`),
que marca la cota como trivial si es ≥ 2. 6 pruebas nuevas (`tests/test_lema3.py`), 26 en total. Evaluación en
`qguard/evaluacion/evaluar_lema3.py`.

**Herramienta:** capacidades 2b (aviso por tipo de ruido) y 3c (cota del Lema 3, sin simular) hechas.

**Resultado:** 0 violaciones (pruebas con Haar, ladrillo y ruido global en 2 cúbits; 90 filas del exp. 008). Floja: el
peor daño real es el 14 %, 7 % y 3 % de la cota con L = 8, 16, 24 (n = 3, p = 0,1), y con L = 8 es trivial (2,28 ≥ 2).
Para garantizar D ≤ 0,1: p = 0,05 → L ≥ 70 (n = 2) a 194 (n = 20); p = 0,01 → L ≥ 353 a 988; p = 0,001 → miles.

**Intento de romperlo:** probé la cota contra la cota sin pruebas del Lema 2 en todas las capas (que es ≥ el daño con
pruebas) además de contra las SDP. Y busqué para qué sirve de verdad: la predicción se cumple solo a medias. Ni siquiera
con 3 cúbits y p = 0,1 es útil con L = 8. Y la "seguridad por profundidad" llega cuando el ruido también ha borrado el
resultado honesto. Eso abre una pregunta mejor: el daño **relativo** a la señal (H15).

**Conclusión:** capacidad añadida con su aviso de honestidad en el README: es una garantía cualitativa ("con ruido
despolarizante profundizar protege en todas las capas"), no una cifra de seguridad para circuitos actuales. Con
amortiguamiento qguard avisa de que el final del circuito sigue siendo atacable.

**Lo que he aprendido (explicado fácil):** que el ruido "borre" la trampa del atacante no es una buena noticia gratis:
el mismo ruido borra también el resultado que querías calcular. Para saber si la profundidad protege de verdad hay que
comparar la trampa con la señal, no con 0.

**Próximo paso:** iteración 14: H15, daño relativo D/|⟨O⟩| frente a L con los datos del exp. 008.

## Iteración 14 — 2026-12-03 — ¿Protege la profundidad en relativo? (H15)

**Pregunta:** el Lema 3 dice que con ruido despolarizante el daño indetectable se apaga con L, pero la señal honesta
también. ¿Baja el daño relativo a la señal con la profundidad?

**Predicción (antes de calcular):** no baja; con ruido global, si el usuario corrige el ruido, debería subir, porque por el
Lema 1 el daño corregido es D₀(δ/η^L) y la tolerancia efectiva crece. Me haría cambiar de opinión que bajara con L.

**Qué hice:** exp. 009 (sin barridos largos): (a) con los 60 circuitos del exp. 008, peor daño frente a la señal honesta
|⟨ZZZ⟩|; (b) corolario del Lema 1 con mitigación por reescalado: D₀(δ/η^L) para 10 estados ideales fijos y L = 0..40, con
control contra `qguard.dano_ruido_global`. Demostración corta en `demostraciones/corolario_lema1_mitigacion.md`.

**Herramienta:** sin cambios (candidato anotado en R9: opción `--mitigacion reescalado`).

**Resultado:** (a) D* > |⟨O⟩| honesto en 60/60; la mediana de D*/|⟨O⟩| no baja con L. (b) D_corr no decreciente en 10/10 y
satura en el daño sin pruebas hacia L = 32–40 (Haar 901: 0,72 → 1,21). Corolario demostrado: con ruido global y
reescalado, la profundidad ayuda al atacante y mantener la protección cuesta shots ∝ η^{−2L}.

**Intento de romperlo:** mi primera versión de (b) no salía monótona; el fallo era mío: comparaba circuitos distintos en
cada L (la semilla dependía de L). Lo dejé registrado y rehice la comparación con el mismo estado ideal. Control con qguard:
error 1,1·10⁻¹⁶. Límite de (a): en circuitos aleatorios la señal ⟨ZZZ⟩ es casi 0, así que la razón es poco representativa.
El coste exponencial de la mitigación es conocido; lo que aporto es la lectura "las pruebas pierden poder de detección".

**Conclusión:** H15 apoyada (demostrada en el caso global). El Lema 3 no debe venderse como seguridad: en el paper, Lema 3
y R9 deben ir juntos.

**Lo que he aprendido (explicado fácil):** si el ruido encoge tu resultado a la décima parte y tú lo "agrandas" ×10 para
corregirlo, también agrandas ×10 la trampa del atacante. Y tus comprobaciones, que miden valores ya encogidos con el mismo
margen de siempre, se vuelven 10 veces más permisivas. Por eso un circuito más profundo no te protege: te deja más ciego.

**Próximo paso:** iteración 15: revisión de dirección (reordenar la historia con R7–R9 y refrescar novedad).

## Iteración 15 — 2026-12-03 — Revisión de dirección (cada 5)

**Pregunta:** tras R7–R9, ¿sigue siendo nuevo el tema, cuál es ahora la historia del paper y qué es lo más arriesgado?

**Predicción:** la línea "mitigación + adversario" ya existe en forma de protocolos criptográficos, pero nadie calcula el
daño de pruebas ligeras. Lo más arriesgado es el realismo del ruido. Me haría cambiar de opinión un trabajo que calcule el
daño por capa o por profundidad.

**Qué hice:** dos búsquedas (una extendida) y lectura de los resúmenes de arXiv:2607.25704 y 2409.03995 (mediante un
agente de lectura web; solo resúmenes). Reescribí la revisión de ESTADO con un nuevo orden para la historia del paper.

**Herramienta:** sin cambios. En la revisión quedan como pendientes de qguard la capacidad 4 y `--mitigacion`.

**Resultado:** la verificación ciega de PEC (Yang, Kashefi, Ollivier, jul. 2026) es lo más cercano a R9: confirma que
mitigar en hardware no fiable es un problema de seguridad, pero lo resuelve con trampas y ceguera; según el resumen, no
calcula daños máximos ni depende de la capa. Nueva historia: ruido unital → el daño se apaga (Lemas 1 y 3), pero eso no es
seguridad (R9); ruido no unital → el final sigue atacable (R8); con L corto depende del circuito (R7) → qguard; defensa (R5).

**Intento de romperlo:** busqué específicamente "mitigación amplifica la manipulación" y "ataques en las últimas capas con
ruido no unital". Solo salen protocolos especiales y el trabajo de Mele et al. (promedio, no peor caso), ya citado. Límite:
solo resúmenes y búsqueda no sistemática; antes de enviar el paper hay que leer 2607.25704 completo.

**Conclusión:** seguir. Prioridad: ruido T1 + T2 realista, porque decide si R8 importa en la práctica.

**Lo que he aprendido (explicado fácil):** otros grupos ya protegen la mitigación de errores con "trampas" criptográficas,
que funcionan pero obligan a cambiar el circuito. Nuestro hueco sigue siendo el usuario normal que no cambia nada y solo
mira unas cuantas medidas: cuánto se le puede colar.

**Próximo paso:** iteración 16: modelo de ruido T1 + T2 en qguard y repetir la prueba de profundidad.

## Iteración 16 — 2026-12-03 — Ruido T1 + T2 realista: ¿sigue atacable el final? (H14)

**Pregunta:** R8 (con amortiguamiento el daño de la última capa no se apaga con L) se vio con amortiguamiento puro. Los
chips reales tienen además desfase (T2 < 2T1). ¿Se mantiene con T2/T1 realista?

**Predicción (antes de mirar los resultados):** sí; el desfase deja fijo |0…0⟩, así que D(L) no se apagará para ningún
T2/T1, aunque será menor cuanto más desfase. Me haría cambiar de opinión que con T2/T1 ≤ 1 se apagara como con ruido local.

**Qué hice:** modelo `t1t2` en qguard (γ = p y desfase con q = (1 − e^{−a(1/r − 1/2)})/2, a = −ln(1 − p), r = T2/T1),
con 6 pruebas (⟨X⟩ de |+⟩ decae exactamente como e^{−t/T2}; la población de |1⟩ como e^{−t/T1}; adjunto; r = 2 =
amortiguamiento; JSON) y opción CLI `--t2-t1`. Exp. 010: n = 3, ladrillo, T2/T1 ∈ {0,2; 0,5; 0,7; 1; 2}, L = 8/16/24,
y L = 40/56 para 0,2 y 0,7. Valores de Heron buscados (T2/T1 ≈ 0,6–1,1; solo resultados de búsqueda).

**Herramienta:** capacidad 1c (ruido realista T1 + T2) hecha; 32 pruebas.

**Resultado:** la predicción se cumple. D(L) se estanca: r = 0,2 → 0,13–0,16; r = 0,7 → 0,17–0,19 (hasta L = 56);
r = 1 → 0,20–0,21; frente a 0,009 con ruido local en L = 24. El desfase apaga el ataque temprano muchísimo más deprisa
(D(1) ~ 10⁻⁵ con r = 0,2, L = 24).

**Intento de romperlo:** (1) control: r = 2 reproduce el exp. 008 cifra a cifra; (2) con r = 0,2 parecía bajar despacio
(0,159 → 0,125), así que alargué a L = 40 y 56: oscila en 0,13–0,15, es meseta y no un descenso lento; (3) no informo de
D(L)/D(1) porque D(1) cae a la escala de la precisión del solucionador. Límites: γ = 0,1 por capa es exagerado (en Heron
γ ≈ 4·10⁻⁴ por capa; cuenta L·γ); falta el error despolarizante de las puertas; n = 3.

**Conclusión:** R10: R8 no depende del amortiguamiento puro; con el T2/T1 de chips reales el final del circuito sigue
siendo atacable a cualquier profundidad. Queda por ver qué pasa al añadir error despolarizante de puerta (H16).

**Lo que he aprendido (explicado fácil):** en un cúbit real hay dos "relojes": T1 (el 1 se cae a 0) y T2 (se pierde la
fase). El segundo borra mucho, pero no toca la tendencia a caer hacia 0, y esa tendencia es la que deja un estado
"ordenado" al final del circuito que el atacante puede manipular sin que se note.

**Próximo paso:** iteración 17: H16, ruido mixto T1 + T2 + despolarizante de puerta.

## Iteración 17 — 2026-12-03 — Ruido mixto con error despolarizante de puerta (H16)

**Pregunta:** en un chip real, al T1 + T2 se suma el error despolarizante de las puertas (unital), que es varias veces
mayor que el amortiguamiento por puerta. ¿Sigue habiendo meseta en el daño de la última capa?

**Predicción (antes del barrido):** sí, la meseta no llega a 0 para ninguna proporción finita; su valor seguirá la
polarización del punto fijo de un cúbit, z* ≈ γ/(γ + p_dep): con p_dep/γ ≈ 5 (Heron) quedará ≈ 1/6 de la meseta sin error
de puerta. Me haría cambiar de opinión que con p_dep/γ = 5–10 se apagara con L.

**Qué hice:** `p_dep` en el ruido `t1t2` de qguard (despolarizante local después de amortiguamiento y desfase; adjunto en
orden inverso), con prueba (adjunto y ⟨Z⟩ exacto de |1⟩), opción `--p-dep`. Exp. 011: γ = 0,02, T2/T1 = 0,7,
p_dep/γ ∈ {0, 1, 2, 5, 10}, n = 3, ladrillo, L = 25/50/100/200, ataque en la última capa, 5 circuitos.

**Herramienta:** ruido realista completo (T1 + T2 + error de puerta) en qguard; 33 pruebas.

**Resultado:** meseta en todos los casos (con c ≥ 1 no cambia entre L = 50 y 200): 0,10 / 0,07 / 0,055 / 0,033 / 0,017 para
c = 0 / 1 / 2 / 5 / 10. La parte cualitativa de la predicción se cumple; la cuantitativa no (con c = 5 queda el 32 %, no el
15 %). Hallazgo no buscado: con c = 0 la meseta vale ≈ 0,10 con γ = 0,02, frente a ≈ 0,18 con γ = 0,1 (exp. 010).

**Intento de romperlo:** el adjunto con p_dep se comprobó contra Tr(B·N(A)) = Tr(N†(B)·A); el valor de ⟨Z⟩ tras una capa
coincide con la fórmula cerrada. La meseta con c ≥ 1 es estable en L = 50, 100 y 200, así que no es un transitorio. Pero el
hallazgo de γ debilita lo que vendía R10: si la meseta cae como γ, con el γ real (≈ 4·10⁻⁴ por capa) el daño residual del
final sería ~10⁻³, irrelevante. No lo sé todavía; es lo primero que hay que medir (H17).

**Conclusión:** el error de puerta no elimina la meseta (R11), pero la relevancia práctica de R8/R10/R11 depende de cómo
escale la meseta con γ. Prioridad absoluta para la iteración 18.

**Lo que he aprendido (explicado fácil):** el ruido de "caer a 0" deja siempre algo de orden al final, aunque haya otros
ruidos que desordenen. Pero cuánto orden queda depende de lo fuerte que sea esa caída en cada paso, y en los chips reales
es muy débil por paso. Antes de presumir de resultado hay que medirlo con los valores reales.

**Próximo paso:** iteración 18: H17, escala de la meseta con γ (de 0,1 a 0,001).

## Iteración 18 — 2026-12-03 — ¿Cuánto vale la meseta con el γ de un chip real? (H17)

**Pregunta:** la meseta del daño de la última capa con ruido no unital depende de γ (0,18 con γ = 0,1; 0,10 con γ = 0,02).
¿Cómo escala, y cuánto vale con el γ de un chip real (≈ 4·10⁻⁴ por capa)?

**Predicción (antes de ver los datos):** sublineal, α ≈ 0,4 (de los dos puntos previos); con γ real, 0,02–0,04, aún
comparable a δ. Me haría cambiar de opinión α ≈ 1 (daño ≈ 0,002).

**Qué hice:** exp. 012: γ de 0,1 a 0,001, c = p_dep/γ ∈ {0, 5}, ladrillo y Haar, n = 3, ataque en la última capa,
L = 5/((1+c)γ) y 10/((1+c)γ) (hasta 10 000 capas), 5 circuitos; 200 SDP en 4 procesos reanudables (≈ 20 min). Ajuste
log-log y extrapolación. Intento de romperlo con 3 comprobaciones (abajo).

**Herramienta:** ninguna capacidad nueva; el aviso de ruido no unital de qguard queda desactualizado (anotado para la it. 19).

**Resultado:** α = 0,47–0,52 sin error de puerta y 0,45–0,48 con c = 5 (γ ≤ 0,01), igual en ladrillo y en Haar. Extrapolado a
γ = 4·10⁻⁴: 0,014 (c = 0) y ≈ 0,006 (c = 5). La predicción falla por optimista: el daño residual real queda por debajo de δ.

**Intento de romperlo:** (1) la meseta está alcanzada (L/2 frente a L: −12 % a +14 %, sin tendencia); (2) heurística del
paseo aleatorio (H18): predice ‖ρ − I/d‖ ∝ √(γ/(1 + c)); medido: β ≈ 0,5, y D(c = 5)/D(c = 0) = 0,37–0,45 frente a 0,41;
(3) D ≈ ‖ρ_L − I/d‖₁ (0,85–1,32): el atacante mueve todo lo que queda, y supera a la señal honesta en 20/20 casos.
Límites: n = 3; extrapolación de un orden de magnitud (de 10⁻³ a 4·10⁻⁴); la heurística no está demostrada.

**Conclusión:** R12. La meseta no unital es real y escala como √γ, pero con ruido de un chip real es pequeña en valor
absoluto. R8/R10/R11 pasan de "amenaza práctica" a "resultado de estructura". La amenaza práctica está en profundidad
moderada (L·γ ≲ 1), donde el daño es grande con cualquier ruido: hay que reorientar los siguientes experimentos ahí.

**Lo que he aprendido (explicado fácil):** el ruido de "caer a 0" deja siempre algo de orden, pero muy poco cuando es
débil: la cantidad va como la raíz del ruido por paso, como un borracho que da pasos al azar pero tiende a volver a casa.
Con chips reales eso es menos de lo que las pruebas ya detectan. Era importante medirlo antes de venderlo.

**Próximo paso:** iteración 19: régimen práctico con ruido de Heron (profundidad 10–200) y aviso de qguard actualizado.

## Iteración 19 — 2026-12-03 — Régimen práctico con ruido de un IBM Heron

**Pregunta:** con el ruido de un chip actual y profundidades de uso real (10–200 capas), ¿qué decide el daño máximo
indetectable: la capa atacada, el tipo de ruido o las pruebas?

**Predicción (antes del barrido):** el ruido apenas protege: D cerca del daño sin ruido, casi igual en todas las capas y
con cualquier ruido; las pruebas sí importan (correlaciones gratis −20–50 %). Me haría cambiar de opinión que el tipo de
ruido o la capa movieran el daño más que las pruebas.

**Qué hice:** exp. 013: ruido `t1t2` con valores de Heron (γ = 4·10⁻⁴, T2/T1 = 0,7, p_dep = 0,002), despolarizante local
equivalente (p = 0,0024) y sin ruido; n = 3, ladrillo, L = 10/50/200, k = 1, L/2, L, 5 circuitos; pruebas locales y
locales + correlaciones gratis (270 SDP, ≈ 5 min, reanudable). Actualicé los avisos de qguard con R12 y R13.

**Herramienta:** el informe de `analizar` y la orden `cota` ya no dicen solo "el final no se apaga": explican que el
residuo es ≈ √γ (pequeño con ruido real) y remiten a `recomendar`. Prueba actualizada; 33 pasan.

**Resultado:** la capa casi no importa (≤ 12 %), el tipo de ruido tampoco (Heron frente a despolarizante: 2–5 %) y las
correlaciones gratis bajan el peor daño un 41–62 %. Con pruebas locales el daño es 0,92–0,94 (L = 10), 0,76–0,80 (L = 50)
y 0,34–0,36 (L = 200). La predicción se cumple salvo en que la profundidad sí baja el daño absoluto con L = 200 (a ≈ 1/3),
lo que por R9 no es protección real si el usuario corrige el ruido.

**Intento de romperlo:** 0/270 valores por encima de la cota del Lema 2 (las 108 filas en que CLARABEL falló y se repitió
con SCS incluidas); añadir pruebas nunca sube el daño (0/135); sin ruido el daño no depende de la capa (3·10⁻⁸). Límites:
n = 3, circuitos aleatorios en ladrillo, sin ruido correlacionado ni deriva.

**Conclusión:** R13. Con ruido real, lo que manda es qué se comprueba. La historia del paper debería abrir con la defensa,
y dejar la dicotomía unital / no unital como resultado de estructura.

**Lo que he aprendido (explicado fácil):** en un chip actual, el ruido por paso es tan pequeño que en circuitos normales
apenas cambia nada dónde ataque el tramposo ni qué tipo de ruido haya. Lo que de verdad le cierra el paso es que el usuario
mire también las correlaciones, que además le salen gratis con las medidas que ya hace.

**Próximo paso:** iteración 20: revisión de dirección + reescritura del paper con la historia final + Q-DAY 02.

## Iteración 20 — 2026-12-03 — Revisión de dirección, paper v2 y Q-DAY 02

**Pregunta:** ¿se puede contar todo lo encontrado (R1–R13) como una sola historia coherente, con cada cifra del paper
respaldada por RESULTADOS y los datos?

**Predicción:** sí, abriendo con la defensa (R13) y dejando la dicotomía unital / no unital como resultado de estructura.
Espero encontrar alguna cifra copiada de memoria que no cuadre al cotejar. Me haría cambiar de opinión que la historia
necesitara esconder algún resultado que la contradiga.

**Qué hice:** guardé el borrador v1 en `paper/borrador_v1_it10-19.md` y reescribí `paper/borrador.md` (v2, inglés):
Abstract, Introduction y Discussion nuevos; Related Work con 2607.25704, 2409.03995 y Upadhyay–Ghosh; Model con circuitos en
ladrillo y ruido t1t2 + error de puerta con valores de Heron; Results en el orden defensa → unital (Lemas 1 y 3, R9) → no
unital (R8, R10–R12) → estructura (R4, R7) → herramienta; Limitations ampliadas; lista de 4 figuras. Dibujé la figura de
R13 (`experimentos/013_regimen_practico/figura.py`, `figura_r13.png`) y escribí la Q-DAY 02 con ella. Revisión de
dirección en ESTADO.

**Herramienta:** sin cambios en el código esta iteración (sí en la 19); el paper describe qguard con 33 pruebas.

**Resultado:** la historia cabe sin esconder nada: R7 (que rompió R4) queda como "la capa peligrosa depende del circuito",
que es justo lo que motiva qguard; R12 rebaja R8/R10/R11 a efecto de estructura y se dice así.

**Intento de romperlo:** cotejé ~35 cifras del paper con RESULTADOS, la bitácora y los README de los experimentos. Todas
tienen fuente, salvo dos imprecisiones que corregí: (1) "las correlaciones gratis quitan el 41–62 % con ruido real"
mezclaba la referencia sin ruido; con el ruido de Heron es 41–55 %; (2) "0,34–0,36 con L = 200" redondeaba juntas las
cifras de Heron (0,335–0,357) y del despolarizante (0,351–0,375). Añadí la precisión en RESULTADOS (R13) sin borrar lo
anterior. También cambié el reparto de exponentes en la explicación del Lema 1 ((1−p)^{L−k+1} después y (1−p)^{k−1}
antes, como en la prueba del Lema 3; el v1 decía L−k y k con otra forma de contar): el producto (1−p)^L no cambia.

**Conclusión:** paper v2 con la historia final y cifras cotejadas. La revisión no cambia el enfoque. La objeción más
probable de un revisor es que todo son circuitos aleatorios de ≤ 4 cúbits: lo siguiente es un algoritmo real (QAOA).

**Lo que he aprendido (explicado fácil):** escribir el paper entero obliga a mirar cada número otra vez, y así aparecen
los redondeos que en la bitácora pasaron desapercibidos. Contar primero la defensa hace la historia más útil: al usuario
le importa qué hacer, y eso (mirar las correlaciones gratis) vale con cualquier ruido.

**Próximo paso:** iteración 21: exp. 014 con QAOA de 3 cúbits y ruido de Heron (defensa gratis y R9 con señal grande).

## Iteración 21 — 2026-12-03 — QAOA de 3 cúbits: la defensa gratis con un algoritmo real

**Pregunta:** ¿se mantiene R13 (con ruido real mandan las pruebas) en un algoritmo real cuya señal honesta no es ≈ 0?

**Predicción:** la defensa gratis sigue quitando ≥ 30 % del peor daño, la capa importa poco con ruido de Heron, y el
daño relativo a la señal es menor que en circuitos aleatorios. Me haría cambiar de opinión que en QAOA las correlaciones
gratis apenas ayudaran (< 10 %).

**Qué hice:** exp. 014: QAOA MaxCut en el triángulo (p = 1, 2, 3; L = 5, 9, 13; ángulos óptimos, ⟨C⟩ = −1), objetivo
C = Σ ZZ, pruebas locales y + XX, YY por pareja (gratis con los ajustes todo-X y todo-Y; las ZZ se excluyen porque forman el
objetivo). Ruido de Heron, ×10 y sin ruido; ataque en todas las capas; control con 5 circuitos en ladrillo (L = 13).
552 SDP, ≈ 16 min (un poco más de los 15 recomendados; reanudable).

**Herramienta:** sin cambios de código (la 22 será de herramienta: lleva dos iteraciones sin código).

**Resultado:** con solo pruebas locales el tramposo **da la vuelta al resultado**: daño 2,92–3,00 con Heron (lleva ⟨C⟩
de −1, el mejor corte, a ≈ +2, casi ningún corte). Con XX e YY gratis baja a 0,17–0,28: **−91–94 %** (−96 % sin ruido;
−64–83 % con Heron ×10). Control aleatorio: −8–61 % con Heron. La capa apenas importa con Heron (1,01–1,04). La
predicción se cumple de sobra en la defensa; falla en el daño relativo: con pruebas locales es ≈ 3 veces la señal.

**Intento de romperlo:** 0/552 por encima del Lema 2; añadir pruebas nunca sube el daño (0/276); con δ = 0,005–0,05 la
reducción es 85–97 %; el canal general en la peor capa da casi lo mismo que el mixto. Buscando una explicación trivial
encontré una: el estado honesto tiene XX = YY = 2/3 y ZZ = −1/3 en cada pareja, es decir SWAP = 1. Como
XX + YY + ZZ = 2·SWAP − I ≤ I, fijar XX e YY deja subir cada ZZ como mucho 2δ: D ≤ 6δ = 0,12, y el SDP da 0,120 sin
ruido. Lo escribí como Lema 4 (demostrado; 0/81 violaciones con ruido). No es un fallo del solucionador: es la simetría.

**Conclusión:** R14 + Lema 4. Con un algoritmo real la defensa gratis puede ser casi completa, por una razón sencilla
que se puede comprobar al instante. Matiz honesto: el triángulo es muy simétrico; con un grafo menos simétrico el efecto
debería ser menor (H19).

**Lo que he aprendido (explicado fácil):** si solo miras cada cúbit por separado, un tramposo puede convertir la mejor
respuesta de QAOA en la peor sin que lo notes. Pero las correlaciones XX e YY, que salen gratis de las medidas, están
atadas a la ZZ por una regla fija (su suma no puede pasar de 1), así que vigilarlas vigila también lo que te importa.

**Próximo paso:** iteración 22 (herramienta): cota del Lema 4 en qguard como garantía instantánea.

## Iteración 22 — 2026-12-03 — Herramienta: el Lema 4 como garantía instantánea en qguard

**Pregunta:** ¿puede qguard dar, sin SDP, la garantía del Lema 4 para cualquier objetivo con correlaciones de pareja, y
cuánto sirve fuera del caso QAOA?

**Predicción:** la cota no se violará nunca (está demostrada) y será exacta en QAOA, pero en circuitos aleatorios será
floja (≈ 2–3 veces el daño real), porque allí ⟨SWAP⟩ honesto no está cerca de 1. Me haría cambiar de opinión una sola
violación (sería un fallo del lema o del código).

**Qué hice:** (1) `paulis.terminos` / `paulis.observable`: objetivos como suma de Paulis ("ZZI+IZZ-0.5*ZIZ"), usados en
`analizar`, `cota` y `recomendar` (que ya no propone como prueba un término del objetivo). (2) `recomendar.cota_lema4`:
generaliza el lema a cualquier letra y signo (s_X XX + s_Y YY + s_Z ZZ ≤ I si s_X s_Y s_Z = +1, porque es 2·SWAP − I salvo
un cambio local de base), lo que da |b − c'| − 1 − 2δ ≤ ⟨AA⟩ ≤ 1 − |b + c'| + 2δ; suma por términos y toma lo mejor con el
rango espectral. (3) La orden `cota` la muestra, y si no aplica con las pruebas dadas dice cuánto daría con las
correlaciones gratis. (4) 7 pruebas nuevas (`tests/test_lema4.py`); 40 pasan. (5) `evaluacion/evaluar_lema4.py`.

**Herramienta:** es la propia tarea de esta iteración (capacidades 3d y 1d en el README).

**Resultado:** reproduce exactamente las cotas del exp. 014 (9/9). En el estado óptimo de QAOA la cota es 6δ = 0,12 y la
SDP da 0,12 (prueba automática); con solo pruebas locales el daño pasa de 2,9 y la orden avisa de la cota con gratis.

**Intento de romperlo:** 24 objetivos al azar (1–3 términos, coeficientes ±1 y ±0,5) en circuitos en ladrillo de 3
cúbits con 3 ruidos, comparados con la SDP (canal general y mixto, capas 1, 3, 6): 0/21 violaciones. En 3 objetivos no
aplica (las compañeras de cada término están en el propio objetivo, así que no son pruebas). Comprobé la desigualdad con
los 8 signos: valor máximo 1 con producto +1 y 3 con producto −1, como dice el lema. **Lo que no salió bien:** fuera de
QAOA la cota es floja (daño real 18–81 % de la cota, mediana 46 %) y en mediana no mejora la del Lema 2 sin pruebas
(cociente 0,77–1,05). La predicción acierta en el signo y se queda corta en lo floja que es.

**Conclusión:** qguard da la garantía del Lema 4 al instante y es exacta en el caso que importa (estados simétricos), pero
no sustituye a la SDP en circuitos genéricos. Queda dicho así en el README.

**Lo que he aprendido (explicado fácil):** una regla sencilla como "XX + YY + ZZ no pasa de 1" da una garantía rápida,
pero solo aprieta cuando el estado está pegado a esa frontera, como pasa en QAOA. En un estado cualquiera hay mucho hueco
entre la regla y lo que de verdad puede hacer el tramposo, y para medirlo hace falta el cálculo completo.

**Próximo paso:** iteración 23: QAOA de 4 cúbits en grafos menos simétricos (H19).

## Iteración 23 — 2026-12-03 — QAOA de 4 cúbits: la defensa gratis depende del estado (H19)

**Pregunta:** ¿la reducción del peor daño con correlaciones gratis en QAOA depende de lo simétrico que sea el estado
honesto (⟨SWAP⟩ en las aristas), como sugiere el Lema 4?

**Predicción:** en grafos menos simétricos que el triángulo la reducción baja respecto al 91–94 %, pero sigue > 50 %, y
crece con ⟨SWAP⟩. Me haría cambiar de opinión un caso con reducción < 30 %.

**Qué hice:** exp. 015: QAOA MaxCut con 4 cúbits (ciclo de 4, camino de 4, cuadrado con diagonal; p = 1, 2), objetivo
C = Σ ZZ, pruebas locales y + correlaciones gratis de qguard, Heron y sin ruido, k = 1, L/2, L (72 SDP).
**Incidencia de cálculo:** la primera prueba de tiempos se quedó colgada más de 35 min. Daniel preguntó si usar su GPU
(RTX 3070 Ti). Medí antes de decidir: no era falta de potencia sino (a) el respaldo de qguard con SCS a precisión 10⁻⁹
cuando CLARABEL da "inexacto" y (b) la SDP mixta con estado casi puro (22 s con CLARABEL, > 6 min con SCS). Con matrices
de 16 × 16 la GPU no ayudaría. Cambié qguard: sin restricciones de mayorización con estado puro (R2) y respaldo SCS 10⁻⁷
verificado contra CLARABEL antes del de 10⁻⁹ (40 pruebas pasan; mismos valores, 32 s → 0,6 s). En el experimento uso
el canal general (cota superior) con estado mezcla. Corrijo además lo que le dije a Daniel en el momento: el atacante
general de qguard es una SDP de d × d, no de d² × d²; mi primera explicación estaba mal.

**Herramienta:** el cambio del solucionador de arriba (README actualizado con el límite de 4 cúbits).

**Resultado:** en 5 de 6 casos la defensa gratis quita el 61–89 % y crece con ⟨SWAP⟩ (correlación 0,87–0,88; 0,65–0,74
sin el caso raro). **El caso raro rompe la predicción:** en el ciclo de 4 con p = 2, QAOA llega al óptimo exacto, el gato
(|0101⟩ + |1010⟩)/√2, y la reducción es 0–1 %: el tramposo pasa de C = −4 (mejor corte) a +4 (peor corte), todo el rango.

**Intento de romperlo:** 0/72 sobre el Lema 2 y 0/36 sobre el Lema 4. El caso gato lo comprobé a mano: fidelidad 1,0000
con el gato; dos puertas X (cúbits 1 y 3) lo llevan a (|0000⟩ + |1111⟩)/√2 con C = +4, y **ninguna** de las 41
correlaciones de cualquier peso de los ajustes todo-X/Y/Z cambia (≤ 2·10⁻⁸). Hueco mixto/general con Heron: 0,006 en el
único caso que terminó; los otros 5 no terminaron en 9 min, así que con Heron y k > 1 doy cotas superiores; las filas sin
ruido son exactas y cuentan lo mismo.

**Conclusión:** R15. La defensa gratis no es universal: depende del estado, y en el mejor caso de QAOA (un gato) es nula
frente a un ataque de dos puertas. Corrige el optimismo de R14. Nueva hipótesis H20: buscar ataques de Pauli es barato.

**Lo que he aprendido (explicado fácil):** cuando QAOA funciona perfecto en el anillo de 4, la respuesta queda guardada
como un "gato": dos configuraciones a la vez. Ese tipo de estado tiene la información escondida en correlaciones de todos
los cúbits a la vez, y las medidas baratas no la ven; cambiar el mejor corte por el peor es tan fácil como voltear dos
cúbits. Y otra lección: antes de pedir más potencia (GPU), mirar dónde se va el tiempo.

**Próximo paso:** iteración 24 (herramienta): buscador de ataques de Pauli en qguard (H20).

## Iteración 24 — 2026-12-03 — Herramienta: buscador de ataques de Pauli y blindaje (H20)

**Pregunta:** ¿puede qguard encontrar, sin SDP, ataques baratos (un producto de X, Y, Z al final) que mueven mucho el
objetivo sin mover las pruebas, como el del gato de la it. 23, y proponer las pruebas que los delatan?

**Predicción:** encontrará el volteo del gato (Δ = 8) y una prueba que lo delata; en circuitos sin simetría encontrará
ataques de Pauli que capturen una parte apreciable (≈ 30–60 %) del daño de la SDP, así que serviría como cota inferior
rápida. Me haría cambiar de opinión que solo funcione en el gato.

**Qué hice:** `qguard/ataques_pauli.py`: `adelante` (lleva una diferencia de estados hasta el final; dual de
`heisenberg`, comprobado a 10⁻¹⁵), `buscar_ataques_pauli` (las 4ⁿ − 1 cadenas, cambio exacto del objetivo y de cada
prueba, y la prueba de Pauli que más delata al mejor ataque), `blindar_contra_pauli` (añade detectores de uno en uno) y
la orden `python -m qguard pauli`. 4 pruebas nuevas; 44 pasan. Evaluación en 23 casos de los exp. 013–015 y gatos de 5 y
6 cúbits.

**Herramienta:** es la tarea (capacidad 5 en el README).

**Resultado:** en el gato del anillo de 4 encuentra IXIX (Δ = +8, el 100 % de la SDP; 98 % con Heron) en 0,1–0,3 s.
**Un detector no basta:** con XYYX añadida, IXIY da la misma vuelta; el blindaje necesita 2 pruebas (XYYX/XXYY y XXXX)
y baja el daño de la SDP de 8,00 a 0,24 (7,65 → ≤ 0,83 con Heron). **La predicción falla en lo general:** en los otros 22
casos ningún ataque de Pauli pasa las pruebas moviendo el objetivo, así que no sirve como cota inferior.

**Intento de romperlo:** el ataque de Pauli nunca supera a la SDP (cota inferior coherente: 8,000 ≤ 8,000; 7,504 ≤
7,645); las cifras de la SDP con Heron son del canal general (cota superior) y cuadran con las mixtas del exp. 014
(0,184 ≥ 0,170, etc.). Probé gatos más grandes: el del anillo de 6 **no** es vulnerable (las ZZ gratis entre cúbits a
distancia 3 delatan el volteo) y el del anillo de 5 tampoco; la vulnerabilidad del anillo de 4 viene de que allí las
parejas que no son aristas están a distancia par. Escala: n = 6 en 5 s sin ruido y 39 s con Heron.

**Conclusión:** R16. Es un detector barato y útil de un fallo concreto (y explica cómo arreglarlo), no una cota general.
H20 se matiza: el fallo depende del grafo, no solo de que el estado sea un gato.

**Lo que he aprendido (explicado fácil):** probar los "ataques tontos" (voltear algunos cúbits) cuesta poco y, cuando
funcionan, son devastadores y fáciles de arreglar con la prueba adecuada. Pero que no funcionen no quiere decir que el
circuito esté a salvo: el tramposo que mezcla puertas al azar (la SDP) sigue pudiendo hacer daño.

**Próximo paso:** iteración 25: revisión de dirección y búsqueda bibliográfica sobre gatos/GHZ y pruebas de pocos cuerpos.

## Iteración 25 — 2026-12-03 — Revisión de dirección y bibliografía sobre gatos y pruebas de pocos cuerpos

**Pregunta:** ¿está ya descrito el fallo del gato frente a pruebas baratas (R15)? ¿Ha aparecido algún trabajo que calcule
el daño máximo indetectable? ¿Cómo cambia la historia del paper con R14–R16?

**Predicción:** el hecho de que los GHZ escondan información en correlaciones de muchos cuerpos será conocido (teoría de
marginales y testigos de entrelazamiento), pero no su uso para el daño indetectable en QAOA. Me haría cambiar de opinión
encontrar un trabajo que acote el cambio de un observable dadas unas pruebas con tolerancia.

**Qué hice:** 5 búsquedas estándar (marginales de GHZ; verificación de QAOA en la nube; testigos de GHZ con pocos ajustes;
cotas del peor desvío de un valor esperado con SDP; Weber et al.). Anoté 7 trabajos en BIBLIOGRAFIA. Reescribí la revisión
de dirección en ESTADO.

**Herramienta:** sin cambios (la 24 fue de herramienta).

**Resultado:** (1) Walck y Lyons (0707.4428, 0808.0859): los GHZ son los únicos estados puros que sus marginales de n − 1
cúbits no determinan. Es el contexto teórico de R15, anterior a nosotros. Matiz: el teorema habla del compañero con las
mismas marginales (que aquí tiene el mismo C); nuestro volteo funciona porque solo cambia los propios términos del
objetivo, y en el anillo de 6 no funciona. (2) Tóth y Gühne: los estados cercanos a GHZ se verifican con dos ajustes de
peso completo, coherente con el blindaje de R16. (3) Weber et al. (2110.09793): SDP para acotar un valor esperado
conociendo la fidelidad; misma herramienta matemática, otro problema (sin adversario, pruebas, capas ni ruido). Hay que
citarlo. (4) Nada que calcule D(k) con pruebas ligeras.

**Intento de romperlo:** revisé si Walck–Lyons implica R15 directamente: no del todo (ver matiz), así que lo presento como
"relacionado y anterior", no como "explicado por". Límite honesto: solo resúmenes y resultados de búsqueda; no he leído
ningún texto completo; la referencia de Zhu y Hayashi no la he localizado y no la cito.

**Conclusión:** la novedad del núcleo (D(k) por capa, ruido y profundidad) se mantiene; R15 debe presentarse junto a
Walck–Lyons. La parte de defensa del paper pasa a "depende del estado; hay que calcularla", con los tres niveles de qguard.

**Lo que he aprendido (explicado fácil):** que un estado gato engañe a las medidas baratas ya se sabía en teoría: es el
único tipo de estado que no se puede reconstruir mirando solo trozos de él. Lo que aportamos es contar qué significa eso
para alguien que usa QAOA en la nube, y que depende de la forma del grafo.

**Próximo paso:** iteración 26: paper v3 con la defensa que depende del estado y las referencias nuevas.

## Iteración 26 — 2026-12-03 — Paper v3: la defensa depende del estado

**Pregunta:** ¿se pueden meter R14–R16, el Lema 4 y las referencias nuevas en el paper sin esconder nada, y con todas
las cifras respaldadas por RESULTADOS y los datos?

**Predicción:** sí; el cambio principal es que la defensa pasa de "quita la mitad" a "depende del estado; hay que
calcularla". Espero algún desajuste de cifras al cotejar, como en la it. 20.

**Qué hice:** guardé v2 en `paper/borrador_v2_it20-25.md` y escribí v3: Abstract nuevo (daño con pruebas locales,
defensa que va del 0 al 94 % según el estado, Lema 4, gato, ruido, qguard en tres niveles de coste); contribución 3 nueva;
Related Work con QubitHammer, Weber et al. y un párrafo sobre marginales y estados gato (Walck–Lyons, W, Tóth–Gühne);
Model con el objetivo de MaxCut y el respaldo nuevo del solucionador; nueva sección 4.2 (R14 + Lema 4, R15, R16);
herramienta con 44 pruebas y tres niveles; Discusión y Límites reescritos; figura 5 planificada.

**Herramienta:** sin cambios de código; corregí una cifra del README (ver abajo).

**Resultado:** la historia aguanta: el núcleo (D(k), ruido, profundidad) no cambia y la parte práctica gana un matiz
honesto (la defensa barata no es universal), con un lema demostrado que explica cuándo funciona.

**Intento de romperlo:** cotejé las cifras nuevas con RESULTADOS, los README de los exp. 014–015 y `pauli.json`. Dos
errores, ambos míos en la it. 24: (1) "0 en los otros 22 casos" eran 21 (23 casos, 2 del gato); (2) llamé "gato" al
estado óptimo del anillo de 5, que es la superposición uniforme de los cortes óptimos, no un gato. Corregido en el paper,
en el README de qguard y con una nota en RESULTADOS (R16), sin borrar lo anterior.

**Conclusión:** paper v3 listo como borrador. Lo que más falta: figuras 3–5, apéndice con las pruebas, R9 con señal
grande y comprobar los valores de Heron en una fuente primaria.

**Lo que he aprendido (explicado fácil):** al reescribir hay que volver a contar a mano: un "22" que era "21" y un "gato"
que no lo era se habían colado en la bitácora sin que nadie los mirara dos veces.

**Próximo paso:** iteración 27: exp. 016, R9 (mitigación) con QAOA, y figura 5.

## Iteración 27 — 2026-12-03 — R9 con QAOA y ruido local (exp. 016) y figura 5

**Pregunta:** si el usuario corrige el ruido reescalando, ¿el daño sobre el valor corregido crece con la profundidad
también en QAOA (señal grande) y con ruido local, que el corolario del Lema 1 no cubre?

**Predicción:** sí, no decreciente en todos los casos; con ruido local parecido al global. Me haría cambiar de opinión
una serie que baje con L.

**Qué hice:** exp. 016: ataque al final del QAOA ideal, luego L capas de ruido despolarizante (global/local, p = 0,01);
el usuario divide cada Pauli por su factor conocido y compara las pruebas en crudo con δ = 0,02, lo que equivale a
tolerancia δ/η_M sobre el valor corregido (SDP de qguard con pruebas reescaladas). 5 estados × 2 ruidos × 2 conjuntos de
pruebas × 6 valores de L = 120 SDP (segundos). Figura 5 del paper (dos paneles).

**Herramienta:** sin cambios (la 28 será de herramienta: `--mitigacion`).

**Resultado:** 20/20 series no decrecientes. Con solo pruebas locales el daño apenas sube (ya está cerca del máximo).
**Lo que no predije:** con ruido local las correlaciones gratis (peso 2) se apagan el doble de rápido que las pruebas
locales, así que su ventaja cae de 63–96 % a 40–72 % en L = 100 y a 0 % en L = 200, mientras que con ruido global
conserva 43–74 % en L = 200. El gato sigue en 8 (todo el rango) con cualquier L.

**Intento de romperlo:** comparé el atajo (pruebas reescaladas sobre el estado ideal) con la simulación completa en
qguard (QAOA en una capa + 49 identidades, ruido en cada capa, ataque antes del primer ruido, D_crudo/η): diferencia
≤ 3,6·10⁻⁷ en 4 casos. Límite: no hay ruido antes del ataque (con ruido global el corolario lo cubre; con local, no
comprobado), y la mitigación es ideal (factores conocidos).

**Conclusión:** R17. La lección de R9 vale también en QAOA y con ruido local, con un matiz nuevo: con ruido local y
mitigación, las pruebas de más peso (las correlaciones) dejan de proteger antes.

**Lo que he aprendido (explicado fácil):** corregir el ruido "inflando" los resultados también infla el margen que
tiene el tramposo, y las pruebas que miran a dos cúbits a la vez pierden señal el doble de rápido que las de uno. Cuanto
más largo el circuito, menos sirve la defensa barata si se corrige el ruido.

**Próximo paso:** iteración 28 (herramienta): `--mitigacion` en qguard.

## Iteración 28 — 2026-12-03 — Herramienta: daño sobre el valor corregido (`--mitigacion`)

**Pregunta:** ¿puede qguard decirle al usuario cuánto daño indetectable hay sobre su valor *corregido* si mitiga el ruido
reescalando, que es lo que de verdad usa (R9, R17)?

**Predicción:** basta D_corr(k) = D(k)/|η|, porque las pruebas se comparan en crudo; reproducirá el exp. 016 y el
corolario del Lema 1. Me haría cambiar de opinión una discrepancia con el exp. 016.

**Qué hice:** `qguard/mitigacion.py`: `factor_mitigacion` (modo "global": (1−p)^L; "calibrado": ⟨O⟩ ruidoso / ⟨O⟩ ideal
del circuito honesto, con error si la señal ideal es ≈ 0), `analizar_mitigado` (añade D(k)/|η| por capa) e informe con el
aviso de R9/R17; opción `python -m qguard analizar --mitigacion global|calibrado`. 5 pruebas nuevas (calibrado = global
con ruido global; corolario del Lema 1; ruido local tras el ataque igual al atajo del exp. 016; errores; CLI): 49 pasan.
Evaluación en `evaluacion/evaluar_mitigacion.py`.

**Herramienta:** es la tarea (capacidad 6).

**Resultado:** reproduce el exp. 016 en 4/4 casos con las mismas cifras a 4 decimales. Caso nuevo: QAOA con ruido de
Heron ×10 durante todo el circuito (antes y después del ataque, no unital): corregir sube el peor daño un 19–77 %
(triángulo: 0,38–0,76 en crudo → 0,52–1,05 corregido, con señal −1).

**Intento de romperlo:** al principio usé el canal general en k = L también con 3 cúbits y salió 1,12 donde el exp. 014
daba 0,38 (mixto): **con ruido fuerte la cota del canal general puede ser muy floja** (el canal general puede "purificar"
el estado y el mixto no). Lo corregí usando el mixto con 3 cúbits (coincide con el exp. 014: 0,439 / 0,379 / 0,755) y
lo anoté en RESULTADOS y en el README: los valores con canal general (4 cúbits, estado mezcla) son cotas superiores que,
con ruido fuerte, pueden estar lejos. Con ruido de Heron normal el único hueco medido fue 0,006. También vi que
`analizar` con 4 cúbits y 50 capas en estado mezcla es lenta (la evaluación se atascó); queda en el README.

**Conclusión:** capacidad 6 hecha y comprobada. Matiz importante para el paper: no usar el canal general como sustituto
del mixto con ruido fuerte.

**Lo que he aprendido (explicado fácil):** "corregir el ruido" es multiplicar el resultado por un número mayor que 1, y
ese número multiplica también lo que el tramposo ha movido. Y otra cosa: una cota superior cómoda (el canal general)
puede ser tres veces más grande que el valor real si el ruido es fuerte; hay que usarla con cuidado.

**Próximo paso:** iteración 29: figuras 3–4 y apéndice con las demostraciones.

## Iteración 29 — 2026-12-03 — Escritura: figuras 3–4 y apéndice con las demostraciones

**Pregunta:** ¿se pueden dibujar las figuras 3 (escala √γ) y 4 (corolario R9) con los datos guardados y pasar las cinco
demostraciones (Lemas 1–4 y corolario) a un apéndice en inglés sin que aparezca ningún fallo al rehacerlas?

**Predicción:** sí; las figuras saldrán de `resumen.json` (exp. 012) y `corolario.json` (exp. 009) sin recalcular nada.
Espero encontrar, como mucho, algún detalle de redacción. Me haría cambiar de opinión un paso de una prueba que no se
sostenga o una cifra del paper que la figura contradiga.

**Qué hice:** `experimentos/012_escala_gamma/figura3.py` → `figura3.png` (meseta frente a γ en log-log, 4 series, recta
de pendiente 1/2, δ y el valor extrapolado a Heron). `experimentos/009_dano_relativo/figura4.png` (daño corregido frente a L
para los 10 estados, con su daño sin pruebas). Paper: "Appendix A. Proofs" (A.1 Lema 1 + observación R2, A.2 corolario,
A.3 Lema 2, A.4 Lema 3, A.5 Lema 4 en la forma de dos lados que usa el texto), referencias a las figuras 3 y 4 en
4.3–4.4, lista de figuras actualizada y "49 tests" + mitigación en la sección de la herramienta.

**Herramienta:** no se toca (la it. 28 fue de qguard).

**Resultado:** figuras y apéndice hechos. Las cifras del texto se sostienen al verlas dibujadas: α = 0,45–0,52 y Heron
≈ 0,006 (con error de puerta) / 0,014 (sin él); el daño corregido llega al daño sin pruebas entre L = 24 y 40 (el texto dice
"L ≈ 32–40": 9/10 series saturan en 32 y la haar 901 en 40; vale).

**Intento de romperlo:** (1) la primera figura 3 unía con una línea continua los puntos de γ = 0,1 y 0,03 con error de puerta
5γ (error de puerta 0,5 y 0,15 por capa), que el exp. 012 había dejado fuera del ajuste; parecía que la ley √γ fallaba. Los
dibujo huecos y con línea de puntos, y la leyenda dice "3 γ menores". (2) El Lema 4 del paper está en una forma más general
que la de `demostraciones/` (signos s_X s_Y s_Z = +1 y cota de dos lados) que nunca había escrito con prueba: la he
demostrado (conjugar por una Pauli en un cúbit cambia el signo de dos términos) y comprobado: con los 8 patrones de signos el
autovalor máximo es 1 si el producto es +1 y 3 si no (la condición es también necesaria), y 0 violaciones de la cota de dos
lados en 20 000 estados de 2 cúbits al azar. (3) Revisé paso a paso las otras pruebas al traducirlas: no encontré fallos.

**Conclusión:** el paper ya tiene las 5 figuras y el apéndice de demostraciones; queda una revisión de conjunto (it. 30).

**Lo que he aprendido (explicado fácil):** al dibujar los datos se ven cosas que en una tabla pasan desapercibidas: dos puntos
"raros" que ya habíamos apartado por ser poco realistas parecían, en la gráfica, contradecir la ley. Hay que dibujar lo que se
usa y marcar lo que no. Y escribir una prueba "para otro" obliga a probar también los atajos que en el texto parecían obvios.

**Próximo paso:** iteración 30: revisión de dirección + paper v4 + Q-DAY 03.

## Iteración 30 — 2026-12-03 — Revisión de dirección + paper v4 + Q-DAY 03

**Pregunta:** tras 30 iteraciones, ¿sigue siendo nuevo el tema, cuál es el mejor resultado, qué falta para un preprint
y hay que cambiar de enfoque? Y, según toca cada 10 iteraciones, actualizar el paper y escribir la Q-DAY 03.

**Predicción:** seguirá sin aparecer un trabajo que calcule el daño indetectable por capa y ruido; puede aparecer trabajo
sobre ataques a la mitigación (zona de R9/R17). Me haría cambiar de enfoque un artículo que ya calcule esto.

**Qué hice:** 3 búsquedas web (BIBLIOGRAFIA, sección it. 30) y lectura del resumen de 2609.38713. Paper v4 (copia
`borrador_v3_it26-29.md`): cabecera, una frase del resumen (qguard también sobre el valor corregido), Related Work con
Trinetra.Q, Zhang et al. 2609.38713, QNBAD, 2511.22844 y Ferracin–Kapourniotis–Datta 1811.09709, y una limitación nueva
(la cota del canal general puede ser muy floja con ruido fuerte, it. 28). Q-DAY 03 "Si corriges el ruido, también corriges
al tramposo" con la figura 4. Revisión en ESTADO.

**Herramienta:** no se toca (la it. 28 fue de qguard; la 31 o la 32 deberán tocarla).

**Resultado:** nada calcula lo nuestro. Lo más cercano nuevo, 2609.38713, ve de forma empírica que la mitigación puede
empeorar las cosas y que la calibración del proveedor es atacable; es coherente con R9/R17 y no los resta novedad, porque
no hay pruebas con tolerancia ni cota. Decisión: **no se cambia de enfoque** (R15–R17 salieron en las últimas 10).

**Intento de romperlo:** (1) contrasté las cifras del resumen y de la discusión del paper con RESULTADOS: 77–100 % (R6),
41–55 % (R13 con Heron, nota de precisión), 91–94 % (R14), 61–94 % (R14 + R15), 1,12 frente a 0,38 (it. 28): cuadran.
(2) Al escribir la bibliografía puse 1811.09709 como "ya conocido" y no lo estaba: lo corregí antes del commit y lo cité.
(3) Los autores de 2511.22844 vienen solo del buscador: en el paper lo cito solo por número.
(4) Vi que las figuras tienen rótulos en español y el paper va en inglés: queda como tarea.

**Conclusión:** el proyecto sigue siendo viable y, que yo haya encontrado, sin solaparse; el paper v4 tiene 5 figuras y
apéndice de demostraciones. Lo que falta es verificación (Heron, lecturas completas) y pulido, no resultados nuevos.

**Lo que he aprendido (explicado fácil):** que otros vean "la corrección de errores puede salir mal" en experimentos no
nos quita el sitio; al contrario, lo refuerza: nosotros damos el número exacto de cuánto se puede colar un tramposo y por
qué crece con la profundidad. Revisar la bibliografía también sirve para pillar errores propios (un artículo que creía
tener apuntado y no lo estaba).

**Próximo paso:** iteración 31: rótulos de las figuras en inglés y relectura de coherencia del paper v4.

## Iteración 31 — 2026-12-03 — Valores de IBM Heron en fuente primaria y meseta calculada con ellos

**Pregunta:** ¿los valores "tipo Heron" que uso desde la it. 16 (γ ≈ 4·10⁻⁴ por capa, T2/T1 = 0,7, p_dep = 0,002), que
salían de resultados de búsqueda sin leer, aguantan frente a fuentes primarias? ¿Y la meseta de R12 (≈ 0,006, extrapolada)
sigue por debajo de δ si se calcula directamente con ellos?

**Predicción:** las fuentes darán T1 ≈ 150–250 µs y CZ ≈ 70 ns, así que γ ≈ 3–5·10⁻⁴ por capa; la meseta saldrá
0,005–0,01, por debajo de δ = 0,02. Me haría cambiar de opinión una meseta directa ≥ δ, o que la extrapolación fallara
por más de un 30 %.

**Qué hice:** leí (con la herramienta de descarga web) arXiv:2407.17405 (apéndice D, ibm_torino), arXiv:2407.14431 y dos
páginas de la documentación de IBM (qpu-information, processor-types). Elegí 4 escenarios: capa de 68 ns (una CZ) o de
136 ns (CZ + puerta de 1 cúbit), y p_dep = 0,0023 (ejemplo de IBM) o 0,0051 (mediana de ibm_torino); T1 = 160 µs,
T2/T1 = 0,81. `experimentos/012_escala_gamma/heron.py` (reanudable) calcula la meseta con la SDP mixta en k = L, con
L = 5/((1+c)γ) y 10/((1+c)γ), 5 circuitos, ladrillo y Haar: 80 SDP, ≈ 3 s cada una.

**Herramienta:** no se toca; queda para la it. 32 (actualizar el aviso de `informe.py` con estos valores).

**Resultado:** las fuentes dan T1 = 160 µs y T2 = 130 µs (ibm_torino, mediana), error 2Q mediano 0,51 % y una CZ de ejemplo
de 68 ns con error 0,23 % ⇒ γ = 4,3·10⁻⁴ (capa de 68 ns) a 8,5·10⁻⁴ (136 ns). Mis valores anteriores están dentro, en el
extremo de capas cortas. **Meseta directa: 0,004–0,012** según el escenario (media de 5 circuitos; máximo de un circuito
0,014), igual con 5× y 10× (meseta alcanzada), y a ≤ 10 % de la extrapolación √(γ/(1+c)). Por debajo de δ en los 80 casos.

**Intento de romperlo:** (1) duplicar la duración de la capa duplica γ: la meseta sube ≈ √2, a 0,008–0,012, y sigue por
debajo de δ; (2) comparé L 5× y 10× para ver que no es un transitorio (difieren ≤ 0,001 en media); (3) **la fuente es más
débil de lo que querría:** los números de ibm_torino los obtuve como resumen de la herramienta (no texto literal), no pude
abrir el PDF (no hay extractor instalado) y no hay fecha de calibración; la CZ de 68 ns es un ejemplo de una arista, no una
mediana. Lo dejo escrito así en BIBLIOGRAFIA y en las limitaciones del paper. (4) R13 (L = 10–200) usó γ = 4·10⁻⁴; no lo he
recalculado con γ doble. Como allí el tipo de ruido cambiaba el resultado solo un 2–5 %, espero poco efecto, pero es una
expectativa, no una comprobación.

**Conclusión:** R12 aguanta con valores con fuente: la "puerta trasera" del ruido no unital en un chip actual es
0,004–0,012, por debajo de la tolerancia típica. Las cifras de Heron del paper pasan de "por verificar" a "de una fuente
concreta, con matices".

**Lo que he aprendido (explicado fácil):** T1 es lo que tarda un cúbit en "caerse" a 0 y T2 lo que tarda en perder la fase;
si una capa del circuito dura 68 nanosegundos y T1 son 160 microsegundos, en cada capa se cae un 0,04 % — eso es γ. Con
esos números el resto de daño que deja el ruido no unital es menor que el margen de las pruebas. Y una lección de método:
una cifra "que sale en Google" no es una fuente; hay que decir de qué máquina y de qué tabla viene.

**Próximo paso:** iteración 32 (toca qguard): avisos con los valores de Heron con fuente y la meseta 0,004–0,012.

## Iteración 32 — 2026-12-03 — Herramienta: ruido desde datos de hardware (`--perfil heron`, `--t1-us`)

**Pregunta:** ¿puede un usuario de qguard poner el ruido de su procesador con los números que le da el proveedor (T1, T2,
duración de capa, error de puerta) en vez de adivinar γ, y recibir en el aviso la meseta no unital de R12 para su caso?

**Predicción:** basta γ = 1 − e^{−t_capa/T1}, T2/T1 y p_dep; con el perfil de Heron de la it. 31 qguard debe reproducir el
cálculo directo de entonces (0,00679 en el circuito ladrillo 8001, L = 1835) y la estimación heurística (0,0056).
Me haría cambiar de opinión que el perfil no reprodujera esos números.

**Qué hice:** `qguard/hardware.py` (`gamma_por_capa`, `parametros`, `parametros_perfil`, `meseta_estimada`, perfil
`heron` con sus fuentes en el docstring); opciones `--perfil heron` y `--t1-us/--t2-us/--capa-ns` en todas las órdenes que
simulan; el aviso de ruido no unital da la meseta estimada para el γ y p_dep del circuito; `analizar` guarda t2_t1 y
p_dep en el resultado. 6 pruebas nuevas (`tests/test_hardware.py`): 55 pasan.

**Herramienta:** es la tarea (capacidad 7).

**Resultado:** el perfil da γ = 4,25·10⁻⁴, T2/T1 = 0,81, p_dep = 0,0023, y reproduce el valor directo de la it. 31
(0,006791 a 2·10⁻⁵) y la estimación (0,0056; 0,0104 con capa de 136 ns).

**Intento de romperlo:** (1) combinar `--perfil heron` con `--p 0.01`: el perfil pisaba el γ del usuario en silencio;
ahora sale con error (prueba añadida). Igual con `--ruido local` o con tiempos incompletos. (2) Queda un caso que no
distingue: si el usuario pone `--p-dep 0` a propósito con un perfil, se usa el del perfil (no se distingue de "no
indicado"); anotado. (3) La meseta del aviso está ajustada con 3 cúbits y ZZZ; el aviso lo dice ("orden de magnitud, no
cota"), y con otros n puede fallar.

**Conclusión:** capacidad 7 hecha y comprobada: qguard parte de datos reales del procesador. La fiabilidad de los números
del perfil es la de la it. 31 (una máquina, sin fecha de calibración, capa supuesta).

**Lo que he aprendido (explicado fácil):** una herramienta de seguridad es más útil si habla el idioma de quien la usa:
el usuario conoce "T1 = 160 µs" en el panel de IBM, no "γ = 4·10⁻⁴". La conversión es una exponencial. Y al darle
atajos al usuario hay que cuidar que no pisen en silencio lo que él escribió.

**Próximo paso:** iteración 33: R13 con γ doble (capa de 136 ns).

## Iteración 33 — 2026-12-03 — R13 con los valores de Heron con fuente: la defensa gratis se pierde con mucho ruido total

**Pregunta:** R13 (con ruido de Heron y L = 10–200, las correlaciones gratis quitan 41–55 % del peor daño y la capa importa
≤ 12 %) se calculó con γ = 4·10⁻⁴ y p_dep = 0,002. ¿Aguanta con los valores con fuente de la it. 31, incluido el caso
más ruidoso (capa de 136 ns y error 2Q mediano de ibm_torino)?

**Predicción:** sí, con cambios ≤ 10 %; en la it. 31 escribí que esperaba poco efecto porque el tipo de ruido cambiaba
el resultado solo un 2–5 %. Me haría cambiar de opinión una reducción < 30 % en algún caso.

**Qué hice:** añadí dos ruidos al `practico.py` del exp. 013 (`heron68`: 68 ns, p_dep 0,0023; `heron136`: 136 ns,
p_dep 0,0051; T1 = 160 µs, T2/T1 = 0,81, con `qguard.hardware`) y los corrí con los mismos 5 circuitos, L = 10/50/200,
capas 1, L/2, L y los dos conjuntos de pruebas: 180 SDP, ≈ 5 min. `analizar_heron.py` compara con la it. 19.

**Herramienta:** `qguard.hardware` (it. 32) usado para fijar los parámetros.

**Resultado:** **la predicción falla en el caso ruidoso.** heron68 casi igual que la it. 19 (reducción 38–55 %, capa ≤ 13 %).
heron136: reducción 51 % (L = 10), 36 % (L = 50) y **4 % (L = 200)**; la capa llega al 18 %; daño absoluto con pruebas
locales 0,09 en L = 200 (frente a 0,36). R13 solo vale con ruido total moderado (p_dep·L ≲ 0,25).

**Intento de romperlo:** (1) 26 filas de heron136 tuvieron incidencias del solucionador: recalculé las dos de L = 200 que
más importan (locales y gratis) y salen idénticas, la de locales confirmada por SCS; (2) 0/180 por encima de la cota del
Lema 2 y 0/90 casos en que añadir pruebas sube el daño; (3) ¿es solo que no queda señal? Probablemente en parte: con
p_dep·L ≈ 1 el estado está casi mezclado y el daño absoluto es pequeño; pero no lo he medido (no guardé ⟨ZZZ⟩ honesto):
queda para la it. 34. Por R9/R17, si el usuario corrige el ruido, ese daño pequeño vuelve a ser grande, y la pérdida de la
defensa gratis es justo el mecanismo de R17 (las pruebas de peso 2 se apagan el doble de rápido con ruido local).

**Conclusión:** R13 se acota (actualización en RESULTADOS, en el paper —resumen, contribución 2, sección 4.1 y discusión— y
una corrección al pie de la Q-DAY 02, que decía "con cualquier ruido y profundidad"). El mensaje de defensa sigue en pie para
profundidad moderada; con circuitos muy ruidosos la defensa gratis no basta.

**Lo que he aprendido (explicado fácil):** había dado por hecho que "cambiar un poco los números del ruido cambia poco el
resultado" porque antes cambiar el *tipo* de ruido cambiaba poco. Pero aquí cambiaba la *cantidad* total de ruido (el doble
de capa y el doble de error), y eso cruza un umbral: las correlaciones de dos cúbits se borran antes que las de uno, y la
defensa que dependía de ellas desaparece. Comprobar en vez de suponer.

**Próximo paso:** iteración 34: barrer p_dep·L y medir la señal honesta para ver si la defensa se pierde antes de que se
acabe la señal.

## Iteración 34 — 2026-12-03 — ¿La defensa gratis se pierde antes de que se acabe la señal? (exp. 017)

**Pregunta:** en la it. 33 la defensa gratis cayó al 4 % con L = 200 en el caso ruidoso. ¿Pasa solo cuando ya no queda
señal (entonces el matiz es menor) o se pierde mientras el usuario todavía tiene algo que medir y corregir?

**Predicción:** se pierde cuando el estado está casi mezclado; espero que la reducción siga por encima del 30 % mientras
quede ≥ 20 % de la señal. Me haría cambiar de opinión una caída fuerte con ≥ 20 % de señal.

**Qué hice:** `experimentos/017_ruido_total/barrido.py` (reanudable): ruido de Heron con fuente, caso ruidoso (136 ns,
p_dep 0,0051), L = 10–300 con los mismos 5 circuitos (prefijos), capas 1, L/2, L, pruebas locales o + gratis, y la señal
honesta ⟨ZZZ⟩ ideal y ruidosa (`qguard.mitigacion.valores_honestos`). 240 SDP. `analizar.py`: reducción, señal que queda
η, daño corregido D/η.

**Herramienta:** `qguard` (hardware, mitigación) usado como biblioteca; sin cambios.

**Resultado:** reducción 41–51 % hasta p_dep·L ≈ 0,4; **28 % con p_dep·L ≈ 0,5, cuando queda un 25 % de la señal**;
17 % con 12 % de señal; ≈ 0 % con p_dep·L ≥ 1. La predicción falla a medias: con 25 % de señal la defensa ya ha perdido
casi la mitad de su efecto. El daño corregido crece a la vez (con gratis: 0,40 → 1,04 → 1,70 en L = 10, 100, 150). Nuevo
resultado R18.

**Intento de romperlo:** 0/240 por encima de la cota del Lema 2; "gratis > locales" en 8/120 pero por ≤ 5·10⁻⁹
(numérico); L = 10 coincide con el exp. 013 (51 %). Dos matices honestos: (1) con D/η > 2 (L = 300) el valor corregido se
saldría de [−1, 1], cosa que un usuario puede vigilar, así que ahí el daño "útil" es menor del que da la cuenta; (2) η lo
calculo con el circuito honesto, que un usuario real tendría que estimar. La caída con L no es del todo monótona entre
L = 25 y 50 (41 % y 45 %): con 5 circuitos el rango por circuito es amplio (6–70 %).

**Conclusión:** la defensa barata se pierde de forma gradual con el ruido total y antes que la señal; junto con R9/R17,
el mensaje es: con circuitos ruidosos y corrección del ruido, las correlaciones gratis no bastan y hay que pagar pruebas
o shots. Paper (4.1) y RESULTADOS actualizados.

**Lo que he aprendido (explicado fácil):** dos cosas se apagan con el ruido: la señal que buscas y la capacidad de tus
pruebas de pillar trampas. No se apagan al mismo ritmo: las pruebas de dos cúbits se apagan más deprisa que la señal
"media", así que hay una zona (aquí, con un 10–25 % de señal) en la que todavía mides algo pero ya no lo vigilas bien.

**Próximo paso:** iteración 35: revisión de dirección.

## Iteración 35 — 2026-12-03 — Revisión de dirección

**Pregunta:** ¿sigue siendo nuevo?, ¿cuál es el mejor resultado?, ¿qué falta para un preprint?, ¿hay que girar? (con los
criterios de abandono de CONTEXTO §6 y la regla de giro del bucle).

**Predicción:** no hay que girar (salieron resultados en las últimas 10 iteraciones); la búsqueda dirigida a R17–R18 quizá
encuentre trabajo sobre "profundidad crítica" de la mitigación, pero no con adversario. Me haría cambiar de opinión un
trabajo que mida la pérdida de poder de detección de pruebas con la profundidad frente a un adversario.

**Qué hice:** 2 búsquedas web dirigidas a R17/R18 y lectura de 3 resúmenes; repaso de criterios de abandono y de la regla
de giro; revisión escrita en ESTADO; 4 entradas nuevas en BIBLIOGRAFIA.

**Herramienta:** no se toca (toca en la it. 36).

**Resultado:** lo más cercano a R18 es 2606.20123 (profundidad crítica ≈ 50 en ibm_fez para la mitigación, con
información mutua por pareja): un paralelo sin adversario ni pruebas. Ningún criterio de abandono se cumple; 4 resultados
nuevos o acotados en las últimas 10 iteraciones. **No se gira.** El mensaje práctico se matiza: la defensa gratis es buena a
profundidad moderada y se pierde con mucho ruido total (R18).

**Intento de romperlo:** busqué a propósito el resultado que me haría girar (detección que se pierde con la profundidad
frente a un adversario) y no lo encontré con dos formulaciones; esto no es una revisión sistemática (lo dice el paper).
Comparé el umbral de R18 (p_dep·L ≈ 0,5 ⇒ L ≈ 100 con p_dep = 0,0051) con la profundidad crítica ≈ 50 de 2606.20123: son
órdenes de magnitud compatibles, pero miden cosas distintas (no lo uso como confirmación).

**Conclusión:** el tema sigue; prioridades: relectura y figuras del paper, qguard (R18), y comprobar R18 en QAOA.

**Lo que he aprendido (explicado fácil):** la revisión no es solo "¿alguien lo ha hecho ya?", sino también "¿lo que creía
mi mejor mensaje sigue en pie?". Aquí sigue, pero con una condición nueva: solo vale si el circuito no es demasiado ruidoso.

**Próximo paso:** iteración 36 (qguard): aviso de R18 y rango físico del valor corregido.

## Iteración 36 — 2026-12-03 — Herramienta: aviso de ruido total (R18) y rango físico del valor corregido

**Pregunta:** ¿puede qguard avisar cuando el ruido total es tan alto que las pruebas gratis pierden efecto (R18), y
comprobar si el daño corregido sacaría el valor del rango físico (matiz del exp. 017)?

**Predicción:** usar la señal restante η = ⟨O⟩ ruidoso/⟨O⟩ ideal como indicador (umbral 0,3 según el exp. 017) y
min(D/η, margen físico) como daño útil. Me haría cambiar de opinión que η no se comportara como "fracción de señal".

**Qué hice:** en `qguard/mitigacion.py`: `senal_restante`, `aviso_ruido_total` (R18: < 0,3 pierde efecto, < 0,1 casi
nada; y aviso aparte si η ∉ (0, 1]), `margen_fisico`, y en `analizar_mitigado` los campos `margen_fisico`,
`dano_corregido_util` y `fuera_de_rango`; el informe avisa de las tres cosas y de que con ruido no unital reescalar no es una
corrección válida. `analizar` y `recomendar` calculan η y avisan. 5 pruebas nuevas: 60 pasan.

**Herramienta:** es la tarea (capacidad 8).

**Resultado:** hecho; η de un circuito del exp. 017 reproducido a 10⁻⁹ y el aviso salta allí (η ≈ 0,12).

**Intento de romperlo:** busqué casos pequeños donde el daño corregido saliera del rango físico y **salió algo más
importante:** con amortiguamiento (2 cúbits, p = 0,2) η = −3,97 en un circuito y 0,007 en otro (daño "corregido" 67).
El ruido no unital no solo encoge la señal, le añade un sesgo, así que la mitigación por reescalado no es válida ahí y η no
es "fracción de señal". Mi predicción falla para ese ruido. Consecuencias: (1) qguard lo avisa; (2) revisé el exp. 017
(ruido t1t2): un circuito de L = 300 tenía η = −0,0035 y había inflado el daño corregido medio (2,92 → 1,82 sin él);
corregido en RESULTADOS y en el README; (3) los daños corregidos con t1t2 de la it. 28 y del exp. 017 pasan a ser
orientativos. R17 (ruido despolarizante, unital) no se ve afectado. Además: un `print("\n")` mal escapado al editar
rompió la carga de las pruebas; lo arreglé antes del commit.

**Conclusión:** capacidad 8 hecha; y una corrección: con ruido no unital el "daño sobre el valor corregido" por reescalado
no está bien definido. Lo importante de R18 (la reducción de la defensa gratis frente a la señal) no depende de reescalar.

**Lo que he aprendido (explicado fácil):** "corregir el ruido dividiendo" funciona si el ruido solo encoge el resultado
(como una foto más oscura). El amortiguamiento además lo empuja hacia un lado (como una foto con tinte): dividir no
quita el tinte, e incluso puede dar resultados absurdos. Antes de corregir hay que saber qué tipo de ruido hay.

**Próximo paso:** iteración 37: R18 con QAOA y ruido local (unital).

## Iteración 37 — 2026-12-03 — R18 con QAOA (datos del exp. 016)

*Daniel pide cerrar el proyecto en ≤ 10 iteraciones con el paper final en MD y PDF. Plan: it. 37 (esta), 38 (figuras),
39 (paper final y PDF).*

**Pregunta:** ¿con QAOA (señal grande) la defensa gratis también se pierde antes que la señal, como en R18?

**Predicción:** sí, con un umbral parecido (η ≈ 0,3). Me haría cambiar de opinión que en QAOA siguiera quitando > 40 % con
≤ 15 % de señal.

**Qué hice:** sin recalcular, `experimentos/016_mitigacion_qaoa/r18_qaoa.py` relee el exp. 016 (ruido despolarizante
local, unital, p = 0,01, L capas tras el ataque) y pone la reducción frente a la señal que queda del objetivo,
η_C = (1−p)^{2L}.

**Herramienta:** no se toca (it. 36 fue de qguard).

**Resultado:** **la predicción falla:** con un 13 % de señal la defensa gratis aún quita 40–72 % (4 estados QAOA; el gato,
0 % siempre) y solo cae a 0 % con ≈ 2 % de señal. Motivo: el objetivo de QAOA es de peso 2, como las pruebas gratis, y se
apagan al mismo ritmo; en el exp. 017 el objetivo ZZZ es de peso 3 y... al revés de lo que esperaba: con ruido local
la señal de peso 3 se apaga *más* rápido que las pruebas de peso 2, pero aun así la defensa se perdió antes; luego el
mecanismo de R18 no es solo "peso de la prueba frente a peso del objetivo". No lo tengo explicado.

**Intento de romperlo:** la comparación mezcla montajes distintos (t1t2 con ruido antes y después del ataque en el
exp. 017; despolarizante local solo después en el exp. 016), así que no aíslo la causa; lo escribo como orientativo. Lo
que sí es firme: R18 no es general; depende del circuito y del objetivo.

**Conclusión:** R18 se acota: vale en circuitos aleatorios con objetivo ZZZ; en QAOA la defensa dura casi tanto como la
señal. El mensaje del paper queda: hay que calcularlo para cada circuito (que es lo que hace qguard).

**Lo que he aprendido (explicado fácil):** una regla que sale en un tipo de circuito no tiene por qué valer en otro.
Por eso la herramienta calcula cada caso en vez de dar una regla general.

**Próximo paso:** iteración 38: figuras en inglés y figura de R18.

## Iteración 38 — 2026-12-03 — Escritura: las 6 figuras del paper en inglés

**Pregunta:** ¿se pueden rehacer todas las figuras del paper en inglés, desde los datos guardados, y añadir una para R18?

**Predicción:** sí, sin recalcular nada. Me haría cambiar de opinión que alguna figura contradijera una cifra del texto.

**Qué hice:** `paper/figures/make_figures.py` relee los JSON de los exp. 008, 009, 012, 013, 014–017 y dibuja fig1–fig6
(fig3 añade los dos puntos de Heron calculados directamente en la it. 31; fig6 es nueva: reducción por las pruebas gratis
frente a la señal que queda, circuitos aleatorios frente a QAOA).

**Herramienta:** no se toca.

**Resultado:** 6 figuras en inglés. Las cifras que se leen en ellas cuadran con el texto (reducción 41–55 %, α = 0,45–0,52,
meseta de Heron 0,004–0,012 en fig3, 96 → 0 % en fig5b, R18 frente a QAOA en fig6).

**Intento de romperlo:** miré cada figura: en fig3 los puntos de Heron directos caen sobre la recta extrapolada, como dijo
la it. 31; en fig6 la curva aleatoria no es monótona entre η = 0,87 y 0,5 (5 circuitos, mucha dispersión); se dice en el
pie. Fig6 mezcla dos montajes distintos (lo dice el pie).

**Conclusión:** figuras listas para el paper final.

**Lo que he aprendido (explicado fácil):** dibujar con el mismo guion todas las figuras desde los datos guardados hace que
el paper se pueda rehacer entero en un minuto, y evita copiar números a mano.

**Próximo paso:** iteración 39: paper final (MD y PDF).

## Iteración 39 — 2026-12-03 — Escritura: paper final (MD y PDF) y cierre del bucle

**Pregunta:** ¿se puede dejar el paper en una versión final, coherente con todos los resultados (R1–R18), en Markdown y
en PDF, sin herramientas de pago ni descargas?

**Predicción:** sí; el riesgo es que alguna cifra del borrador no cuadre con la última corrección (it. 36–37) o que alguna
referencia tenga datos que no he comprobado. Me haría cambiar de opinión encontrar una cifra del texto que contradiga los
JSON guardados.

**Qué hice:** `paper/paper_final.md` (inglés): resumen, introducción con 6 contribuciones, trabajos relacionados
[1]–[31], modelo, resultados 4.1–4.6 con las 6 figuras, qguard, qué debe hacer un usuario, limitaciones, conclusión,
apéndice A (demostraciones, del borrador v4) y apéndice B (estado de cada resultado: demostrado / numérico / conjetura).
`paper/md_a_pdf.py` convierte el MD en HTML con estilo y lo imprime a PDF con Edge sin interfaz (ya instalado; sin pandoc
ni LaTeX): `paper/paper_final.html` y `paper/paper_final.pdf`.

**Herramienta:** no se toca (60 pruebas pasan desde la it. 36).

**Resultado:** paper final en MD y PDF (≈ 1 MB, 6 figuras incrustadas, 2 tablas, 13 apartados). Los daños corregidos con
ruido no unital van marcados como orientativos; R13 y R18 van condicionados al ruido total.

**Intento de romperlo:** revisé las referencias una a una: en [6] quité unas iniciales que no había comprobado, [18] pasa
a ser descriptiva y [11] queda marcada como incompleta. Revisé en el navegador que se cargan las 6 figuras y que no quedan
marcas de Markdown sin convertir. No he podido ver el PDF página a página (falta pdftoppm); lo he visto en su HTML, que es
el mismo documento.

**Conclusión:** paper listo para que lo revise una persona experta antes de subirlo. **Se cierra el bucle** a petición de
Daniel. Lo que falta (validar en hardware real, sistemas de más cúbits, búsqueda bibliográfica sistemática) queda escrito
en el apartado 7 del paper.

**Lo que he aprendido (explicado fácil):** un paper se puede rehacer entero desde los datos con dos guiones (figuras y
PDF); así, si alguien encuentra un error, se corrige en un sitio y se regenera todo.

**Próximo paso:** ninguno en el bucle. Recomendado: que un profesor lo lea antes de publicarlo en arXiv.

## Iteración 40 — 2026-12-03 — Escritura: estilo de revista para el PDF

**Pregunta:** ¿se puede dar al PDF el aspecto de un artículo de revista (letra Times, blanco y negro, dos columnas)
sin cambiar ni una cifra?

**Predicción:** sí; solo cambian la hoja de estilo y los colores de las figuras.

**Qué hice:** `paper/md_a_pdf.py`: Times New Roman, todo en negro, cabecera centrada, resumen entre filetes, cuerpo a dos
columnas, figuras anchas y tablas a todo el ancho, tablas con filetes (sin rejilla), lemas en cursiva sin recuadro,
subíndices y superíndices reales (ρ_k, (1−p)^L) y referencias solo dentro de su sección (antes un párrafo que empezaba por
"[21]" salía con formato de referencia). `paper/figures/make_figures.py`: figuras en escala de grises y letra Times; las
series se distinguen por tono, marcador, relleno y trazo.

**Herramienta:** no se toca.

**Resultado:** PDF de 10 páginas a dos columnas. Revisado página a página en el visor: figuras, lemas, tablas y apéndices
bien colocados.

**Intento de romperlo:** comprobé que ningún nombre con guion bajo (ibm_torino, código) se convierte en subíndice y que
las 6 figuras se leen sin color. Queda algún hueco en blanco antes de una figura ancha (es cómo reparte las columnas el
navegador).

**Conclusión:** mismo contenido, aspecto de revista.

**Lo que he aprendido (explicado fácil):** el aspecto se separa del contenido: cambiando solo la hoja de estilo, el
mismo texto parece otro documento.

**Próximo paso:** ninguno; proyecto cerrado.

## Iteración 41 — 2026-12-03 — Escritura: figuras otra vez en color

**Pregunta:** ¿se pueden dejar las figuras en color manteniendo el resto del PDF en blanco y negro?

**Predicción:** sí; basta con volver a la paleta de color en `make_figures.py`.

**Qué hice:** paleta de color de vuelta (petición de Daniel); se mantienen la letra Times y los marcadores distintos de la
it. 40. PDF regenerado.

**Herramienta:** no se toca.

**Resultado:** texto en blanco y negro a dos columnas y figuras en color.

**Intento de romperlo:** los pies de figura hablan de "red" y "blue": con las figuras en gris de la it. 40 no cuadraban;
ahora vuelven a cuadrar.

**Conclusión:** versión final del PDF.

**Lo que he aprendido (explicado fácil):** si el pie de una figura nombra colores, la figura tiene que tenerlos.

**Próximo paso:** ninguno; proyecto cerrado.

## Iteración 42 — 2026-12-03 — Escritura: corrección del paper tras una revisión

**Pregunta:** ¿qué hay que corregir, sin investigar nada nuevo, para que el paper aguante la primera lectura de un
revisor? La revisión señalaba: referencias con errores, un abstract largo, la suposición de que el usuario conoce los
valores de referencia, demasiados resultados en el cuerpo y detalles de forma.

**Predicción:** algunas referencias estarán mal, porque se describieron de memoria. La cita a PRL de la [28] puede ser
falsa. Me haría cambiar de opinión encontrarla publicada.

**Qué hice:**
- **Referencias:** verifiqué las 31, una a una, en arXiv (título, autores, revista y resumen) y en la web del editor o
  del congreso para [4], [21] y [28]. La tabla está en `paper/CIERRE.md`.
- **Abstract:** de 363 a 226 palabras.
- **Modelo:** párrafo nuevo sobre de dónde salen los valores de referencia, que reconoce que es una limitación fuerte.
- **Estructura:** el cuerpo queda en 4 resultados principales (4.1–4.4). Lo demás pasa al nuevo Apéndice C: atacante
  unitario, meseta √γ con el Lema 2, y capa más vulnerable.
- **Lema 4:** se dice que la identidad es conocida.
- **Forma:** "Preprint" en lugar de "Final version", huecos [EMAIL] y [REPOSITORY URL], y opciones de qguard explicadas.
- **Copia:** la versión anterior queda en `paper/paper_final_v1_it39.md`.

**Herramienta:** no se toca.

**Resultado:**
- **Referencias con errores:** 13 tenían el título mal o eran una descripción, y en otras 10 faltaban autores.
- **Descripciones que no salían de los resúmenes:**
  - [2]: "puertas en huecos libres";
  - [8]: "oculta en las tasas de error";
  - [10]: "cuatro pulsos";
  - [11]: "sin ruido";
  - [18]: "SDP".
- **[5]:** título equivocado; el revisor tenía razón.
- **[28]:** **la cita a PRL es correcta** (PRL 137, 190401, DOI 10.1103/wg2x-z2vm, confirmado en el repositorio de la TU
  Wien). Mi predicción falló y el revisor se equivocó en ese punto.
- **PDF:** 11 páginas.

**Intento de romperlo:** comprobé que no quedan marcas de Markdown ni remisiones a apartados que ya no existen, que la
tabla del Apéndice B apunta a los apartados nuevos y que el abstract no pasa de 230 palabras.

**Conclusión:** el paper queda listo para la revisión de un profesor. Faltan el correo, la URL del repositorio y la
decisión sobre la declaración de uso de IA (de Daniel).

**Lo que he aprendido (explicado fácil):** citar de memoria es peligroso. Hay que copiar los datos de la fuente, porque
un solo error en las referencias hace que el revisor desconfíe de todo lo demás.

**Próximo paso:** ninguno en el bucle.
