# Bibliografía

Cada entrada: referencia y enlace · qué aporta · relación con nosotros · cuándo se anotó y cuánto se leyó.
"Leído" = leído el texto; "resumen" = solo abstract o resultados de búsqueda.

## Heredada de CONTEXTO.md (búsquedas previas a la iteración 1, no revisión sistemática)

- **QML-PipeGuard**, arXiv:2605.25066 — https://arxiv.org/abs/2605.25066 · Detecta sustitución de canales en la
  nube con estadísticas de medida, tolerancia a deriva y cota de shots · Lo más cercano. No analiza profundidad;
  2 cúbits; reconoce que sustituciones que solo cambian correlaciones son invisibles a pruebas locales.
- **Mele et al.**, *Noise-induced shallow circuits*, arXiv:2403.13927 — https://arxiv.org/abs/2403.13927 · La
  influencia de una puerta cae exponencialmente con su distancia a la última capa en circuitos ruidosos ·
  Herramienta para cotas por capa (ruido no unital).
- **Sample complexity of composite QHT**, arXiv:2601.08588 — https://arxiv.org/abs/2601.08588 · Copias necesarias
  para distinguir conjuntos de estados · Caso general "honesto con deriva vs atacado" probablemente cubierto.
- **Roy et al.**, arXiv:2402.01552 — https://arxiv.org/abs/2402.01552 · Troyanos de una puerta en distintas
  posiciones (experimental) · Ya existe "probar dónde insertar"; nosotros: cotas y peor caso.
- **Quantum Trojan Insertion**, arXiv:2502.08880 — https://arxiv.org/abs/2502.08880 · Inserción sigilosa en huecos ·
  Modelo de atacante realista.
- **Upadhyay y Ghosh**, arXiv:2305.01826 — https://arxiv.org/abs/2305.01826 · Proveedores no fiables y reparto de
  shots · Contexto.
- **Wu et al., QuanGuard** (IEEE TC 2026) y arXiv:2408.11203 — https://arxiv.org/abs/2408.11203 · Huellas de
  dispositivo contra fraude del proveedor · Otra amenaza.
- arXiv:2406.01470 — https://arxiv.org/abs/2406.01470 · Verificación de estados con medidas ruidosas vía SDP ·
  La SDP de peor caso no es novedad por sí sola.
- **Noisy Quantum Learning Theory**, arXiv:2512.10929 — https://arxiv.org/abs/2512.10929 · Cotas inferiores con ruido · Herramienta.
- arXiv:2607.03983 — https://arxiv.org/abs/2607.03983 · Verificación de computación delegada con ruido · Tema alternativo, más difícil.

## Iteración 1 (2026-12-03) — búsqueda sobre el Lema 1 (ruido global)

Búsquedas: (1) "global depolarizing noise commutes with unitary gates circuit equivalent to single
depolarizing channel at end"; (2) "undetectable manipulation quantum circuit global depolarizing noise attack
position independent layer". Solo resultados de búsqueda, sin leer textos completos.

- **Qermit, volumetric benchmarking of error mitigation**, arXiv:2204.09725 — https://arxiv.org/pdf/2204.09725 ·
  Afirma que el despolarizante global conmuta con canales unitarios · Es nuestro hecho F1: el Lema 1 se apoya
  en una propiedad conocida. (resumen)
- **Scalable tensor-network error mitigation**, arXiv:2307.11740 — https://arxiv.org/pdf/2307.11740 · Con solo
  ruido global, el mapa inverso conmuta con cualquier unitario · Misma propiedad. (resumen)
- arXiv:2601.16317 — https://arxiv.org/abs/2601.16317 · "Aproximación despolarizante global": el ruido
  incoherente de un circuito profundo se promedia a un único canal despolarizante (supuestos tipo 2-diseño) ·
  **Importante para nosotros**: si los circuitos aleatorios se comportan "como globales", el Lema 1 podría
  explicar por qué el ruido local casi no depende de k en 2 cúbits. Leer. (resumen)
- arXiv:2606.03891 (*Efficient QEM for unitary k-designs*) — https://arxiv.org/pdf/2606.03891 · Nota que la
  conmutación con las puertas es un supuesto implícito · Contexto. (resumen)
- **Backdoors contra zero-noise extrapolation**, NDSS 2026 — https://www.ndss-symposium.org/wp-content/uploads/2026-f1665-paper.pdf ·
  Ataques que explotan la interacción ruido–mitigación evitando cambios visibles del circuito · Posible trabajo
  cercano en "ataques sigilosos con ruido". **Leer a fondo en la revisión bibliográfica.** (resumen)
- arXiv:2605.03629 — https://arxiv.org/html/2605.03629v1 · Manipulación sigilosa de ruido vía entrelazamiento
  compartido en circuitos variacionales; medida "Kraus expressibility" de vulnerabilidad · Cercano en espíritu
  (vulnerabilidad cuantificada), distinto modelo. **Leer.** (resumen)
- arXiv:2311.17458 — https://arxiv.org/abs/2311.17458 · Ataques white-box a QNN con ruido despolarizante · Lejano. (resumen)

**Conclusión de la búsqueda:** la conmutación es estándar; no he encontrado (2 búsquedas) que se haya usado para
calcular daño indetectable por capa. No es suficiente para afirmar novedad.

## Iteración 2 (2026-12-03) — revisión de novedad (H8)

**Búsquedas** (WebSearch, modo extendido salvo indicación): (1) "maximum undetectable deviation adversarial gate
insertion noisy quantum circuit layer depth bound"; (2) "stealthy attack untrusted quantum cloud provider local Pauli
tests correlation observable undetectable semidefinite program worst case"; (3) "quantum circuit tampering detection
amplitude damping non-unital noise attack later layers more effective"; (4) "\"PipeGuard\" quantum channel substitution
untrusted cloud"; (5) "worst-case expectation value shift undetectable by local measurements quantum computation
verification tolerance depth-dependent noise"; (6) "hidden gate insertion position sensitivity noisy quantum circuit
attack success depends on layer". **Citas (Semantic Scholar API):** de Mele et al. (81 trabajos) y de QML-PipeGuard (2).

**Quién cita a Mele et al. (arXiv:2403.13927):** 81 trabajos (lista completa vista). Ninguno tiene en el título
attack/adversar/trojan/verification/untrusted/cloud/tamper/detect/security/backdoor/certif. Son de simulabilidad,
barren plateaus, QML. → Nadie ha usado (por título) los "circuitos efectivamente poco profundos" para seguridad.
Relevantes como herramienta para H2: arXiv:2501.13050 (Pauli backpropagation con ruido no unital),
arXiv:2402.08721 (ruido no unital: barren plateaus y conjuntos límite), arXiv:2612.01582 (muestreo clásico de
circuitos con ruido no unital).

**QML-PipeGuard (arXiv:2605.25066v2, E. Yeniaras, 20-oct-2026)** — leído hasta §5.2; resto, resumen.
- Amenaza: el proveedor sustituye el canal declarado E_A por E_B (cualquier CPTP); se le pide acuerdo en el test
  de precisión y en un contrato débil, y separación en norma diamante. Ataque real: puerta S en todos los cúbits
  antes de medir. **No analiza la profundidad ni la posición** del ataque.
- Teorema 5.1: (1/√3)·δ_loc ≤ desviación máxima en la familia local ≤ δ_loc (δ_loc = separación de marginales de un
  cúbit). Es una cota sobre las **propias pruebas**, no sobre un observable no comprobado como Z₁Z₂. **No hay SDP ni
  daño máximo indetectable bajo tolerancia.**
- "Blind set" (§3, Prop. 1): caracterización exacta para sustituciones **locales unitarias**; deja abierto el caso
  entrelazante y no unitario (lo lista como problema abierto). Ejemplo: Φ⁺→Φ⁻ tiene norma diamante 2 y δ_loc = 0.
- Niveles de pruebas (local k=6, k=7, k=9, Pauli completo k=15) con constantes y coste en shots; **no cuantifica
  cuánto reduce el daño** añadir pruebas de correlación.
- Ruido: deriva de calibración (T1/T2), modelo de ruido de ibm_fez; no estudia despolarizante vs amortiguamiento. 2 cúbits.
- Problemas abiertos que pide: blind set para sustituciones entrelazantes y no unitarias; asignación adaptativa de shots;
  constantes más ajustadas. → **Nuestro trabajo contesta en parte el primero** (peor caso sobre todos los canales).

**Citan a PipeGuard (2):**
- arXiv:2609.17150, Fernández-Barrios et al. (Deusto), "Observational Indistinguishability and Integrity Blind Regions
  in Hybrid Quantum-Classical Workflows", sept. 2026, enviado a IEEE TDSC. Retícula de "regiones ciegas" relativa al
  auditor y a la evidencia; definiciones de conjunto, no magnitud del cambio indetectable; sin ruido de hardware
  (fuera de alcance), sin profundidad. Cuantifica detecciones por conteo en flujos QML. **Cercano en el lenguaje
  ("blind regions"), lejano en el contenido.** Citarlo en Related Work.
- arXiv:2611.14376, mismos autores, "Operational limits of reference renewal for retained quantum-service results",
  nov. 2026. Procedimientos de renovación de referencias, 2 cúbits en IBM. Sin modelo adversario formal. Lejano.

**QNBAD (NDSS 2026, Chu, Lou, Chen, Jiang)** — texto extraído del PDF. Puerta trasera implantada por quien suministra
parámetros pre-entrenados (transferencia de parámetros en VQA), que se activa con el escalado de ruido de ZNE. Habla
de posición de puertas y profundidad solo en el contexto del compilador; sin cotas de daño indetectable ni análisis
unital/no unital. Defensas: ajuste fino, cambiar el modelo de ruido. **Otra amenaza; contexto.**

**arXiv:2601.16317 (Li, Wang, Huber, Friis, Bakhshinezhad; PRL 137, 190401 (2026))** — Aproximación despolarizante
global: con circuitos que forman 2-diseño y ruido incoherente, el circuito ruidoso ≈ (1−η)U(ρ) + η I/d, η = p·n_TG·(1−q).
No trata amortiguamiento. **Relevancia:** para circuitos aleatorios profundos, el Lema 1 sería aproximadamente válido
también con ruido local — encaja con que el ruido local apenas dependa de k en 2 cúbits (H6).

**arXiv:2605.03629 (Sadhu, Jose; mayo 2026)** — Adversario que perturba el par de Bell compartido en VQA distribuidos,
con restricción de sigilo p_guess ≤ ε (norma diamante). Mide "Kraus expressibility" y entrenabilidad, no daño máximo en
un observable bajo pruebas. Lejano.

**arXiv:2611.05722 Trinetra.Q (G. Sipani, nov. 2026)** — Detectores estadísticos para capa QEC y pila de control;
la inserción de puertas ocultas solo aparece en la lista de amenazas; sin cotas ni dependencia con la capa. Contexto.

Otros vistos solo en resultados de búsqueda (no leídos): arXiv:2506.24081 (SQUASH, inserción de SWAP en QNN),
arXiv:2302.08090 (QTrojan), arXiv:2607.25704 (PEC ciega verificable), arXiv:2611.29845 (forense de sellos cuánticos),
arXiv:2204.05852 (errores indetectables por verificación de simetría en QAOA).

**Conclusión de la iteración 2:** no he encontrado ningún trabajo que calcule el daño máximo indetectable sobre un
observable no comprobado en función de la capa del ataque, del tipo de ruido o de la profundidad. El más cercano
(PipeGuard) acota la desviación en las pruebas, no en el observable objetivo, y no estudia profundidad ni tipo de ruido.
Búsqueda no sistemática: falta Google Scholar (no accesible de forma automatizada) y quién cita a Roy et al. (2402.01552).

## Iteración 3 (2026-12-03) — herramientas parecidas a qguard

Búsqueda: "tool audit quantum circuit vulnerability scanner undetectable tampering cloud execution open source python"
(solo resultados de búsqueda, no leídos a fondo).
- **COBALT QAI**, arXiv:2604.06712 — https://arxiv.org/pdf/2604.06712 · Análisis estático de vulnerabilidades de software
  en 45 simuladores cuánticos de código abierto · Escanea código, no la física del circuito. Diferente.
- **QCIVET**, arXiv:2605.13109 — https://arxiv.org/pdf/2605.13109 · Integridad de pipelines cuántico-clásicos con
  contratos y trazas de auditoría encadenadas · Detecta manipulaciones; no calcula el peor daño indetectable. Leer si se
  compara qguard en el paper.
- **Towards an Antivirus for Quantum Computers**, arXiv:2203.02649 — https://arxiv.org/pdf/2203.02649 · Detección de
  programas cuánticos maliciosos (otra amenaza: programas de terceros en el mismo hardware).
- arXiv:2603.00950 — https://arxiv.org/html/2603.00950v1 · QSpy, troyano de acceso remoto en el cliente · Contexto.
- arXiv:2509.03306 — https://arxiv.org/pdf/2509.03306v2 · Contramedidas en nube (puntuación de integridad de QPU,
  réplicas de subcircuitos, circuitos señuelo) · Contexto para la capacidad 4 (verificar).
**Diferencia de qguard:** no he encontrado ninguna herramienta que, dado un circuito, un modelo de ruido y las pruebas del
usuario, calcule el daño máximo que pasa esas pruebas en cada capa.

## Iteración 4 (2026-12-03) — lectura de Mele et al.
- **Mele, Angrisani, Ghosh, Khatri, Eisert, Stilck França, Quek**, "Noise-induced shallow circuits and absence of barren
  plateaus", arXiv:2403.13927v2 — https://arxiv.org/html/2403.13927v2 · Leído ~1/3 al pie de la letra, resto resumen.
  - Teorema 1: en **promedio** sobre puertas de 2-diseño, para cualquier ruido local no unitario (unital o no),
    E|Tr(OΦ(ρ₀)) − Tr(OΦ_[L−m,L](σ₀))| ≤ ‖O‖_∞ e^{−αm}: solo importan las últimas m ~ log capas.
  - Teorema 9 (solo ruido no unital, no reemplazo): Var[∂_μ C] = exp(−Θ(L−k)) para un parámetro en la capa k.
  - Proposición 3: contracción de peor caso solo con ruido alto (b < 1).
  - Nada sobre ataques, verificación o detección.
  - **Relación:** sus resultados son promedio y no distinguen unital de no unital en el Teorema 1; nuestro Lema 2 es de
    peor caso por circuito y separa los dos casos. Citar como contexto y herramienta.

## Iteración 5 (2026-12-03) — refresco de novedad (revisión)
Búsquedas: "adversarial perturbation noisy quantum circuit which layer most vulnerable amplitude damping vs depolarizing
worst-case undetectable 2026" (extendida); "untrusted quantum cloud integrity check correlation observables cheapest
test reduces undetectable deviation shots". Solo resultados de búsqueda.
- **Secure Delegated Observable Estimation**, arXiv:2510.08548 — https://arxiv.org/html/2510.08548v2 · Verificación de
  la estimación de observables en una máquina no fiable con un verificador mínimo · Alternativa "fuerte" (protocolo
  especial) frente a nuestras pruebas ligeras. **Leer para Related Work.**
- **Yung y Cheng, Anti-Forging Quantum Data**, arXiv:2005.01510 — https://arxiv.org/pdf/2005.01510v2 · Verificación
  criptográfica en la nube con correlaciones de cadenas secretas · Misma categoría que la anterior.
- *Decoupling the Dual Impact of NISQ Noise on Quantum Adversarial Robustness*, Entropy 28 (2026) 719 —
  https://doi.org/10.3390/e28070719 · Robustez adversaria de QML a perturbaciones de la entrada con ruido · Otra amenaza.
- arXiv:2511.02602 (roadmap QML fiable) — https://arxiv.org/html/2511.02602 · Contexto.
- arXiv:2609.40107 (verificación y sombras clásicas) — https://arxiv.org/pdf/2609.40107 · Posible herramienta para pruebas baratas.
**Conclusión:** nada nuevo que calcule D(k); aparece una línea a citar (verificación criptográfica de observables).

## Iteración 8 (2026-12-03) — herramientas para elegir pruebas y repartir shots
Búsqueda: "choose which observables to measure to verify quantum computation output untrusted backend optimal test
selection shots tool" (solo resultados de búsqueda).
- arXiv:1806.09137 — https://arxiv.org/pdf/1806.09137 · Verificación ciega de variable continua: elige observables al azar
  ponderados por importancia · Idea parecida (priorizar pruebas), otro modelo y sin peor caso por capa.
- *The Cost of Certainty: Shot Budgets in Quantum Program Testing*, arXiv:2510.22418 — https://arxiv.org/pdf/2510.22418 ·
  Coste en shots de distintos tests de programas cuánticos · Útil para el coste; no aborda manipulación.
- arXiv:2412.16690 — https://arxiv.org/html/2412.16690v2 · Certificación de estados estabilizadores con pocos observables.
- arXiv:2603.09368 — https://arxiv.org/pdf/2603.09368 · Límites de la verificación "cut-and-choose" · Relevante para la
  discusión de por qué las pruebas ligeras no eliminan el daño.
- Frontiers Comput. Sci. 2024, 10.3389/fcomp.2024.1431788 · Reparto de shots entre backends (Upadhyay y Ghosh, ya citado).
**Diferencia de qguard:** no he encontrado una herramienta que, para un circuito concreto, elija las pruebas que minimizan el
peor daño indetectable (SDP) y dé su coste en shots.

## Iteración 10 (2026-12-03) — refresco de novedad (revisión periódica)
Búsqueda (extendida): "maximum undetectable deviation observable untrusted quantum cloud tests tolerance layer noise
amplitude damping 2026". Solo resultados de búsqueda.
- **When lies look like noise: certifying untrusted entanglement swapping**, arXiv:2611.26436 —
  https://arxiv.org/abs/2611.26436 · Si el propio repetidor no fiable calibra el nivel de ruido, puede inflarlo y esconder
  una desviación del orden de Δ/(1−γ_max); el nivel de ruido mínimo debe venir de fuera de los datos · Mismo espíritu
  ("esconder la trampa en el ruido") en otro escenario (intercambio de entrelazamiento, no circuitos por capas). Apoya
  nuestra limitación de la referencia de confianza. **Citado en Related Work. Leer.** (resumen)
- QML-PipeGuard vuelve a salir (ya anotado). Resultados de QKD con amortiguamiento (arXiv:2602.00916, 2610.01792): otra
  área, no relevantes.
**Conclusión:** sigue sin aparecer un trabajo que calcule D(k) por capa y tipo de ruido.

## Iteración 15 (2026-12-03) — refresco de novedad (revisión): mitigación + adversario
Búsquedas: (1) extendida, "error mitigation amplifies adversarial manipulation untrusted quantum hardware undetectable
rescaling depth verification"; (2) estándar, "non-unital noise last layers undetectable attack depth unital depolarizing
exponential decay verification quantum circuit adversary 2026". Resúmenes de arXiv leídos (no los textos completos).
- **Yang, Kashefi, Ollivier, *Verifiable blind probabilistic error cancellation***, arXiv:2607.25704 (jul. 2026, quant-ph
  + cs.CR) — https://arxiv.org/abs/2607.25704 · Primer protocolo de verificación contra un adversario totalmente malicioso
  que integra mitigación (PEC), con ceguera perfecta y pruebas estadísticas de tipo trampa; el coste es solo más
  repeticiones · **El más cercano a R9**: confirma que mitigar en hardware no fiable es un problema de seguridad abierto,
  pero lo resuelve con un protocolo especial (trampas + ceguera). Según el resumen, no calcula el daño máximo indetectable
  ni depende de la capa ni del tipo de ruido. **Citar en Related Work junto a R9. Leer.** (resumen)
- **A. Jackson, *Accreditation Against Limited Adversarial Noise***, arXiv:2409.03995, Adv. Quantum Technol. 9 (2026)
  e00337 — https://arxiv.org/abs/2409.03995 · Acreditación (verificación) con error adversario limitado en vez de i.i.d.
  · Otro protocolo especial; sin daño máximo ni capas en el resumen. Citar. (resumen)
- **Upadhyay y Ghosh**, arXiv:2209.11872 y 2305.01826 (ya citado): manipulación en la fase de medida escondida en las
  tasas de error normales; reparto adaptativo de shots · Contexto.
**Conclusión:** sigue sin aparecer un trabajo que calcule D(k) con pruebas ligeras sin modificar el circuito; la línea
"mitigación + verificación" existe pero va por protocolos criptográficos.

## Iteración 16 (2026-12-03) — tiempos T1/T2 de procesadores reales
Búsqueda estándar: "IBM Heron processor median T1 T2 coherence times microseconds two-qubit gate duration". Solo
resultados de búsqueda (no leídos los textos): valores medianos de Heron citados en
arXiv:2407.14431 (https://arxiv.org/pdf/2407.14431) y arXiv:2407.17405 (https://arxiv.org/pdf/2407.17405):
T1 ≈ 160–190 µs, T2 ≈ 130–140 µs, CZ ≈ 70–80 ns; otras calibraciones citadas en los resultados (ibm_basquecountry
T1 ≈ 255 µs, T2 ≈ 156–172 µs; ibm_aachen T1 ≈ 232 µs, T2 ≈ 251 µs). → T2/T1 ≈ 0,6–1,1. Documentación de IBM:
https://quantum.cloud.ibm.com/docs/en/guides/qpu-information (T2 medido con eco de Hahn). **Antes del paper: comprobar las
cifras en los textos y citar la calibración concreta.**

## Iteración 25 (2026-12-03) — ¿está descrito el fallo del gato (R15)? y novedad de D(k)
Búsquedas estándar: (1) "GHZ states indistinguishable by k-body marginals reduced density matrices"; (2) "QAOA output
verification adversarial cloud measurement tests GHZ state spoofing undetectable"; (3) "verification of GHZ state
fidelity few measurement settings stabilizer witness"; (4) "worst-case undetectable deviation observable expectation value
given test observables semidefinite program untrusted quantum computer"; (5) Weber et al. Solo resultados de búsqueda y
resúmenes; ningún texto completo leído.
- **S. N. Walck y D. W. Lyons, *Only n-qubit GHZ states are undetermined by their reduced density matrices***,
  arXiv:0707.4428 (https://arxiv.org/abs/0707.4428), y ***The parts determine the whole except for n-qubit GHZ states***,
  arXiv:0808.0859 (https://arxiv.org/abs/0808.0859) · Los estados GHZ generalizados (y sus equivalentes por unitarias
  locales) son los **únicos** estados puros de n cúbits que no quedan determinados por sus marginales de n − 1 cúbits.
  · **Contexto teórico de R15 (anterior a nosotros):** los gatos guardan información en correlaciones de muchos cuerpos.
  Matiz: el teorema habla del compañero con las mismas marginales (el GHZ con fase −), que aquí tiene el mismo C; el
  volteo del anillo de 4 funciona porque las únicas correlaciones de pocos cuerpos que cambia son los propios términos
  del objetivo (ZZ de las aristas), y en el anillo de 6 cambia también ZZ a distancia 3, que es prueba gratis (R16). Así
  que R15 no se deduce directamente del teorema, pero no es un fenómeno nuevo y hay que presentarlo junto a él. **Citar en el paper al
  presentar R15.** (resumen)
- **N-qubit W states are determined by their bipartite marginals**, arXiv:0809.4394 (https://arxiv.org/abs/0809.4394) ·
  Contraste: los W sí quedan fijados por marginales de 2 cúbits. Coherente con que el óptimo de QAOA en el triángulo
  (simétrico, tipo W) sea muy defendible (R14). (resumen)
- **G. Tóth y O. Gühne, *Detecting genuine multipartite entanglement with two local measurements***, quant-ph/0405165
  (https://arxiv.org/abs/quant-ph/0405165), y ***Two measurement settings can suffice to verify multipartite
  entanglement***, quant-ph/0409132 (https://arxiv.org/abs/quant-ph/0409132) · Testigos para estados cercanos a GHZ con
  dos ajustes (todo-X y todo-Z). · Encaja con el blindaje de R16: hicieron falta ajustes de peso completo (XYYX, XXXX).
  Los resultados de búsqueda atribuyen a Zhu y Hayashi la verificación de GHZ con dos ajustes; no he localizado la
  referencia exacta. (resumen)
- **M. Weber, A. Anand, A. Cervera-Lierta, J. Kottmann, T. H. Kyaw, B. Li, A. Aspuru-Guzik, C. Zhang, Z. Zhao, *Toward
  reliability in the NISQ era: robust interval guarantee for quantum measurements on approximate states***,
  arXiv:2110.09793, Phys. Rev. Research 4, 033217 (2022) — https://arxiv.org/abs/2110.09793 · Cotas (SDP con solución
  cerrada, y método de Gram) del valor esperado de un observable sobre el estado ideal conociendo la fidelidad del
  aproximado. · **Herramienta matemática muy cercana** (SDP para acotar un valor esperado) pero en otro problema: no hay
  adversario, ni pruebas con tolerancia δ, ni capas ni tipo de ruido. **Citar en Related Work.** (resumen)
- **QubitHammer**, arXiv:2504.07875 (https://arxiv.org/abs/2504.07875) · Ataque remoto con pulsos en IBM que altera
  estados de cúbits; afecta a un QAOA de 4 cúbits con solo 4 pulsos. · Motivación (ataques reales sobre QAOA). (resumen)
**Conclusión:** sigo sin encontrar trabajos que calculen el daño máximo indetectable de pruebas ligeras por capa, ruido y
profundidad. El fallo del gato (R15) es una consecuencia de un teorema conocido (Walck–Lyons) y debe presentarse así.

## Iteración 30 (revisión de dirección)
Búsquedas: "undetectable manipulation noisy quantum circuit verification lightweight tests worst-case damage semidefinite
program"; "arXiv 2026 untrusted quantum cloud provider tampering detection error mitigation adversary"; "error mitigation
adversarial provider amplifies tampering zero-noise extrapolation security quantum".
- **G. Zhang, K. Zhao, X. Cui, H. Heng, X. Chu, A. J. Blanken, *When Error Mitigation Makes Things Worse: Budget-Aware
  Evaluation, Extrapolation Failure, and the Calibration Trust Boundary***, arXiv:2609.38713 (30 sep. 2026; taller SaTQuML
  de NeurIPS 2026) — https://arxiv.org/abs/2609.38713 · ZNE peor que no mitigar en 38–63 % de casos simulados con mala
  calibración (80–88 % de 18 casos en Heron); perturbar la calibración que declara el proveedor multiplica ×8,1 el error de
  un corrector neuronal y evade su monitor en la mitad de los casos. · Cercano a R9/R17 en espíritu (la mitigación como
  superficie de ataque), pero empírico: no hay pruebas con tolerancia ni cota del daño indetectable. **Citado en Related
  Work (v4).** (solo resumen)
- **Noise-Robustness for Delegated Quantum Computation in the Circuit Model**, arXiv:2511.22844 —
  https://arxiv.org/abs/2511.22844 · Delegación verificable con ruido del lado del servidor (protocolo especial). Los
  autores que da el buscador no los he comprobado. **Citado en Related Work (v4).** (solo título y fragmento del buscador)
- Ya conocidos y reencontrados: Trinetra.Q (2611.05722; ahora citado en el paper), QuanGuard, Upadhyay–Ghosh, QNBAD,
  2406.01470.
- **Nuevo aquí:** S. Ferracin, T. Kapourniotis, A. Datta, *Accrediting outputs of noisy intermediate-scale quantum
  computing devices*, arXiv:1811.09709 — https://arxiv.org/abs/1811.09709 · Acreditación con circuitos trampa que acota la
  distancia entre salida ruidosa e ideal; protocolo especial, sin pruebas ligeras ni daño por capa. **Citado en Related Work (v4)**
  junto a Jackson (2409.03995). (fragmento del buscador)
**Conclusión:** sigo sin encontrar trabajos que calculen el daño máximo indetectable de pruebas ligeras por capa, ruido y
profundidad, ni que relacionen la mitigación por reescalado con la pérdida de capacidad de detección de forma cuantitativa.

## Iteración 31 (2026-12-03) — valores de IBM Heron en fuente primaria
Lecturas con la herramienta de descarga web (que resume las páginas largas; no he podido leer el PDF directamente porque
no hay extractor de PDF instalado):
- **arXiv:2407.17405** (Robertson, Pokharel, Fuller et al., *Tensor Network enhanced Dynamic Multiproduct Formulas*, v3),
  https://arxiv.org/html/2407.17405v3, apéndice D, fig. 11 (ibm_torino, tipo Heron): T1 = 160 µs y T2 = 130 µs (media y
  mediana), error 2Q 0,51 % mediana (4,3 % media), error 1Q 0,034 % mediana, lectura 2,1 % mediana. **Aviso:** la parte del
  apéndice la obtuve como resumen de la herramienta, no como texto literal; sin fecha de calibración ni duración de puertas.
- **arXiv:2407.14431** (Yoshioka et al.), https://arxiv.org/html/2407.14431: Heron R1 (ibm_montecarlo); dice que las
  puertas de 2 cúbits de Heron duran algo parecido a las de 1 cúbit; ninguna cifra.
- **Documentación de IBM**, https://quantum.cloud.ibm.com/docs/en/ibm-quantum-compute/qpu-information, "Instruction
  properties": ejemplo de salida `duration=6.8e-08, error=0.00233` para la CZ de una arista (el backend del ejemplo parece
  ibm_marrakesh, Heron r2; es una arista de un ejemplo, no una mediana).
- **Documentación de IBM**, processor-types: Heron r1 (dic. 2023, 133 cúbits), r2 (jul. 2024, 156 cúbits), r3 (jul. 2025,
  mejoras de coherencia y fidelidad); sin cifras.
**Conclusión:** los valores usados desde la it. 16 (γ ≈ 4·10⁻⁴, T2/T1 = 0,7, p_dep = 0,002) están dentro de lo que dicen
las fuentes para una capa de una CZ; con capas más largas γ puede ser el doble. Lo que falta: la fecha de calibración y
confirmar la figura 11 en el PDF.

## Iteración 35 (revisión de dirección)
Búsquedas: "verification checks two-body correlators decay faster than signal noise depth error mitigation
detectability adversary quantum"; "\"maximum undetectable\" OR \"undetectable deviation\" expectation value quantum circuit
tolerance checks noisy 2026 arXiv". Resúmenes leídos con la herramienta de descarga web.
- **H. Pettugani, M. Aguado-Yáñez, A. Park, D. Bultrini, J. R. Wootton, *QPU-scale randomized benchmarking via Bell-pair
  injection***, arXiv:2606.20123 (jun. 2026) — https://arxiv.org/abs/2606.20123 · Mirror RB con pares de Bell inyectados;
  sigue la información mutua por arista con la profundidad y halla una profundidad crítica (≈ 50 en ibm_fez) a partir de la
  cual la mitigación sencilla falla. · Paralelo indirecto de R18 (las correlaciones de dos cúbits se pierden con la
  profundidad), sin adversario ni pruebas. Posible cita en la discusión de R18. (resumen)
- **P. Niroula, S. Gopalakrishnan, M. J. Gullans, *Error Mitigation Thresholds in Noisy Random Quantum Circuits***,
  arXiv:2302.04278, Phys. Rev. B 112, 024206 (2025) — https://arxiv.org/abs/2302.04278 · Umbrales de PEC/TEM cuando el ruido
  está mal caracterizado; en 1D la mitigación falla en tiempo O(1). · Contexto de los límites de la mitigación. (resumen)
- **Q. Langfitt et al., *Extrapolating Pauli Checks for Expectation Value Estimation on Noisy Quantum Devices***,
  arXiv:2406.14759 — https://arxiv.org/abs/2406.14759 · Comprobaciones de Pauli intercaladas + extrapolación (como ZNE). ·
  Detección de errores, no de manipulación. (resumen)
- Otros resultados no leídos: arXiv:2603.07495 (desviación de fidelidad, cotas de peor caso de errores de puerta).
**Conclusión:** sin solapamiento encontrado con D(k) ni con R17/R18.
