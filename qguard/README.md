# qguard

Herramienta defensiva para **auditar** circuitos cuánticos propios que se ejecutan en un proveedor no fiable.
Responde a: *si solo compruebo estas medidas con tolerancia δ, ¿cuánto puede alguien cambiar el resultado
que me importa sin que yo lo note, y en qué capa del circuito le conviene hacerlo?*

Solo contiene capacidades basadas en resultados verificados de `investigacion/RESULTADOS.md`.
Los ataques existen únicamente como peor caso dentro de la optimización, para medir la defensa.

## Estado (iteración 36)

| Capacidad (objetivo del proyecto) | Estado | Resultado en que se basa |
|---|---|---|
| 1. Analizar: daño máximo indetectable por capa | **hecho** (`analizar`, `dano_en_capa`) | formulación del exp. 001; R2 |
| 1b. Atajo exacto para ruido despolarizante global | **hecho** (`dano_ruido_global`) | R1 (Lema 1) |
| 2. Señalar capas/observables vulnerables, informe | parcial: capa más vulnerable + informe Markdown | — |
| 3. Recomendar pruebas extra baratas, con coste en shots | **hecho** (`recomendar`, `python -m qguard recomendar`) | R5 (exp. 005) |
| 3b. Cota instantánea sin pruebas por capa (sin SDP) | **hecho** (`cota_sin_pruebas`, `python -m qguard cota`) | R3 (Lema 2) |
| 3c. Cota del Lema 3 (ruido despolarizante, todas las capas, sin simular) | **hecho** (`cota_ruido_unital`, `cota_lema3_sin_simular`, `profundidad_minima`, `python -m qguard profundidad`) | R8 (Lema 3) |
| 2b. Aviso según el tipo de ruido en el informe | **hecho** (`informe.aviso_ruido`) | R1, R8 |
| 1c. Ruido realista T1 + T2 + error de puerta (`--ruido t1t2 --t2-t1 0.7 --p-dep 0.002`) | **hecho** (`ruido.prob_desfase`, modelo `t1t2`) | R10, R11 |
| 3d. Garantía instantánea del Lema 4 (XX, YY acotan ZZ; cualquier atacante y capa) | **hecho** (`cota_lema4`, en `python -m qguard cota`) | R14 (Lema 4) |
| 1d. Objetivos como suma de Paulis (`--objetivo "ZZI+IZZ-0.5*ZIZ"`) | **hecho** (`paulis.terminos`, `paulis.observable`) | — |
| 5. Buscar ataques de Pauli que no mueven las pruebas y blindar contra ellos (sin SDP) | **hecho** (`ataques_pauli`, `python -m qguard pauli`) | R15, R16 |
| 6. Daño sobre el valor corregido con mitigación por reescalado (`analizar --mitigacion global|calibrado`) | **hecho** (`mitigacion`) | R9, R17 |
| 7. Ruido desde datos de hardware: `--perfil heron` o `--t1-us/--t2-us/--capa-ns` (γ = 1 − e^{−t/T1}) y meseta estimada en el aviso | **hecho** (`hardware`) | R12 (it. 31) |
| 8. Aviso de ruido total alto (señal restante η < 0,3), aviso si η ∉ (0, 1] (ruido no unital: reescalar no corrige) y rango físico del valor corregido | **hecho** (`mitigacion`) | R18 |
| 4. Verificar una ejecución real | pendiente | — |
| Importar `QuantumCircuit` de Qiskit | pendiente (Qiskit no instalado); hoy: lista de unitarias en JSON | — |

## Instalación y pruebas
```
pip install numpy scipy cvxpy pytest
cd qguard
python -m pytest -q tests          # 60 pruebas, ~40 s
```

## Uso

Línea de comandos (desde `qguard/`):
```
# Circuito aleatorio de 2 cúbits y 8 capas con amortiguamiento T1, informe capa a capa
python -m qguard analizar --aleatorio 2 8 --semilla 1 --ruido amortiguamiento --p 0.1 --objetivo ZZ --atacante mixto general

# Circuito propio (JSON: {"ruido": ..., "p": ..., "puertas": [{"re": [[...]], "im": [[...]]}, ...]})
python -m qguard analizar --circuito mi_circuito.json --pruebas XI YI ZI IX IY IZ --delta 0.01 --json informe.json

# Recomendar pruebas: correlaciones gratis + hasta 2 pruebas extra elegidas de forma voraz, con shots (z = 3)
python -m qguard recomendar --aleatorio 2 8 --semilla 1 --ruido amortiguamiento --p 0.1 --max-extra 2 [--presupuesto-fijo]

# Cota sin pruebas por capa (Lema 2), instantánea
python -m qguard cota --aleatorio 3 6 --semilla 1 --ruido amortiguamiento --p 0.1

# Coste de QAOA en el triángulo: Lema 4 con las correlaciones XX, YY (gratis con los ajustes todo-X y todo-Y)
python -m qguard cota --circuito qaoa.json --objetivo "ZZI+IZZ+ZIZ" --pruebas XXI IXX XIX YYI IYY YIY

# Ruido de un procesador real: perfil con fuente o tus propios tiempos (T1, T2 en µs; capa en ns)
python -m qguard analizar --aleatorio 3 20 --perfil heron
python -m qguard analizar --aleatorio 3 20 --t1-us 200 --t2-us 150 --capa-ns 100 --p-dep 0.003

# Daño sobre el valor corregido si mitigas el ruido reescalando (R9, R17)
python -m qguard analizar --aleatorio 3 6 --semilla 2 --ruido global --p 0.05 --objetivo ZZZ --mitigacion calibrado

# Ataques de Pauli (producto de X, Y, Z al final) que mueven el objetivo sin mover las pruebas, y prueba que los delata
python -m qguard pauli --circuito qaoa_anillo4.json --objetivo "ZZII+IZZI+IIZZ+ZIIZ" --gratis

# Lema 3 sin simular (solo ruido despolarizante): cota para L dada y L mínima para un daño tolerable
python -m qguard profundidad --n 20 --p 0.01 --L 500 --eps 0.1

# Ruido global: una sola SDP (Lema 1), válida para todas las capas
python -m qguard global --aleatorio 3 6 --semilla 11 --ruido global --p 0.05 --objetivo ZZZ --delta 0.01
```

Python:
```python
from qguard.circuito import circuito_aleatorio, analizar
from qguard.informe import informe_markdown
c = circuito_aleatorio(n=2, L=8, semilla=1, ruido="amortiguamiento", p=0.1)
print(informe_markdown(analizar(c, objetivo="ZZ", delta=0.02, atacantes=("mixto", "general"))))
```

Circuitos de ejemplo: `circuito_aleatorio` (una unitaria de Haar sobre todo el registro por capa) o
`circuito_ladrillo` (puertas de 1 y 2 cúbits entre vecinos, más realista; añadido en la it. 11). **Aviso (R7):** cuál
capa es la más peligrosa depende de la estructura del circuito; calcúlalo para tu circuito, no lo extrapoles.

Modelo: estado inicial |0…0⟩; cada capa = puerta unitaria y ruido (`global`, `local`, `amortiguamiento`,
`ninguno`); el ataque ocurre tras la puerta de la capa k. Atacante `mixto` (mezcla de puertas, valor exacto por
SDP con mayorización) y `general` (cualquier canal con auxiliares, cota superior). Si CLARABEL falla o da una
solución inexacta, se repite con SCS y se registra en `incidencias`: desde la it. 23, primero SCS con precisión 10⁻⁷
(rápido) y, si coincide con CLARABEL en 10⁻⁵, se acepta; si no, SCS con precisión 10⁻⁹ como antes. Con estado puro se
omiten las restricciones de mayorización (no restringen nada; mixto = general, R2). **Límite:** con 4 cúbits y estado
mezcla la SDP mixta tarda ≥ 20 s y a veces más de 9 min; ahí conviene usar `general` (cota superior, < 1 s). Una GPU no
ayuda con matrices tan pequeñas (16 × 16).

## Evaluación honesta (`evaluacion/evaluar_capacidad1.py`, `evaluacion/capacidad1.json`)

- **Exactitud:** reproduce los valores de los experimentos 001 (2 cúbits, 3 tipos de ruido, mixto y general) y 002
  (3 cúbits) con error ≤ 10⁻⁵ (pruebas automáticas).
- **Atajo del Lema 1 frente a capa a capa** (ruido global, p = 0,05, δ = 0,02):
  2 cúbits, L = 20: 0,06 s frente a 2,1 s (≈ 35×); 3 cúbits, L = 6: 0,14 s frente a 10,3 s (≈ 75×); diferencia ≤ 1,2·10⁻⁸.
- **Qué aporta frente a no usarla:** sin la herramienta el usuario no sabe que sus pruebas locales dejan pasar un
  cambio grande. Ejemplo (2 cúbits, L = 20, amortiguamiento p = 0,1, semilla 1): las 6 pruebas locales con δ = 0,02
  dejan pasar |Δ⟨ZZ⟩| de hasta **0,257** si el ataque es en la capa 19, frente a 0,070 en la capa 6 (3,6×).
- **Capacidad 3 frente a no usarla y frente al azar** (`evaluacion/evaluar_capacidad3.py`, 18 circuitos de 2 cúbits,
  3 ruidos, p ∈ {0,05; 0,1}, L = 8, δ = 0,02). Reducción media del peor daño indetectable:
  | Estrategia | Shots | Reducción media |
  |---|---|---|
  | Solo pruebas locales (sin qguard) | 67 500 | 0 % |
  | + 1 prueba de peso 2 al azar | 90 000 | 8,6 % |
  | + la mejor prueba única | 90 000 | 24,5 % |
  | + correlaciones gratis (qguard, paso 1) | 67 500 | 37,2 % |
  | **qguard: gratis + 1 prueba extra recomendada** | 90 000 | **51,5 %** |
  Ejemplo: amortiguamiento p = 0,1, semilla 1: 0,654 → 0,562 (gratis) → 0,523 (+YZ) → 0,494 (+ZY).
- **Lema 3 (`evaluacion/evaluar_lema3.py`, `lema3.json`), evaluación honesta:** la cota es correcta (0 violaciones en
  90 casos del exp. 008 y en las pruebas) pero floja: el peor daño real es el 14 %, 7 % y 3 % de la cota con L = 8, 16 y
  24 (n = 3, p = 0,1); con L = 8 ni siquiera es útil (≥ 2). Para garantizar D ≤ 0,1 hacen falta circuitos muy profundos
  (p = 0,01: L ≥ 353 con 2 cúbits, L ≥ 988 con 20), en los que el ruido también habrá borrado el resultado honesto.
  **Úsala como garantía cualitativa** ("con ruido despolarizante, profundizar protege en todas las capas"), no como cifra
  de seguridad para circuitos actuales. Con amortiguamiento no existe garantía análoga y el informe avisa de ello.
- **Lema 4 (`evaluacion/evaluar_lema4.py`, `lema4.json`, `salida_lema4.txt`), evaluación honesta:** 0 violaciones
  (21 casos al azar: 8 objetivos × 3 ruidos, SDP con canal general y mixto en 3 capas; más el exp. 014 y las pruebas). En
  el óptimo de QAOA en el triángulo es **exacta** (6δ = 0,12) y vale lo mismo que la SDP. Pero en circuitos aleatorios
  es **floja**: el peor daño real es el 18–81 % de la cota (mediana 46 %) y apenas mejora la cota sin pruebas del Lema 2
  (cociente 0,77–1,05, mediana 1,00). Es útil cuando el estado honesto es casi simétrico en las parejas del objetivo
  (⟨SWAP⟩ ≈ 1, como en QAOA sobre grafos con simetría); en otro caso, usa `analizar` o `recomendar`. En 3/24 objetivos
  no aplica porque las compañeras de cada término forman parte del propio objetivo.
- **Ataques de Pauli (`evaluacion/evaluar_pauli.py`, `pauli.json`, `salida_pauli.txt`; `pauli_6cubits.py`), evaluación
  honesta:** en 23 casos (QAOA de 3 y 4 cúbits, 5 circuitos aleatorios; pruebas locales + gratis) solo encuentra algo en
  el gato del anillo de 4 (QAOA p = 2): ahí da el 98–100 % del daño de la SDP con un ataque de 2 puertas, en 0,1–0,3 s.
  En los otros 21 casos (la it. 24 decía 22 por error) ningún ataque de Pauli pasa las pruebas moviendo el objetivo (la SDP da 0,12–2,5): **no es una
  cota inferior útil en general**, es un detector barato de un fallo concreto. Blindar (`blindar_contra_pauli`) añade 2
  pruebas (p. ej. XYYX y XXXX, otro ajuste de medida) y baja el daño de la SDP de 8,00 a 0,24 (sin ruido) y de 7,65 a
  ≤ 0,83 (Heron, cota del canal general). Un solo detector no basta (otro Pauli da la misma vuelta). Escala: 4ⁿ − 1
  cadenas; n = 6 en 5 s sin ruido y 39 s con ruido de Heron, donde la SDP ya es muy lenta. Blindar contra Pauli **no**
  acota el atacante mixto: hay que confirmarlo con `analizar`.
- **Mitigación (`evaluacion/evaluar_mitigacion.py`, `mitigacion.json`, `salida_mitigacion.txt`):** D sobre el valor
  corregido = D(k)/|η|, exacto por construcción. Reproduce el exp. 016 (4/4 casos, mismas cifras a 4 decimales) y el
  corolario del Lema 1 (prueba automática). Caso nuevo, QAOA con ruido de Heron ×10 en todo el circuito: corregir sube el
  peor daño un 19–77 % (triángulo: 0,38–0,76 → 0,52–1,05, con señal −1). Con estado mezcla y 4 cúbits `analizar` (todas
  las capas, atacante mixto) es lenta; usa `dano_en_capa` en las capas que interesen. **Aviso:** con ruido fuerte el
  canal general puede ser una cota muy floja del mixto (triángulo p = 2, Heron ×10, k = L: 1,12 frente a 0,38).
- **Perfil de hardware (it. 32, `tests/test_hardware.py`):** el perfil `heron` (ibm_torino: T1 160 µs, T2 130 µs; CZ de
  68 ns y p_dep 0,0023 de un ejemplo de la documentación de IBM) reproduce el cálculo directo de la it. 31 (D(L) = 0,00679
  en un circuito de 1835 capas). La meseta del aviso es una heurística ajustada con 3 cúbits y ZZZ (a ≤ 10 % del cálculo
  directo con Heron); no es una cota. La duración de la capa es una suposición del usuario (68 ns por defecto).
- **Ruido total y rango físico (it. 36, `tests/test_ruido_total.py`):** η de un circuito del exp. 017 reproducido a 10⁻⁹.
  Con ruido local fuerte (2 cúbits, p = 0,2) el daño corregido sale del rango físico en 3/5 circuitos; con amortiguamiento
  η puede salir negativo (−3,97) o casi nulo (0,007 ⇒ daño "corregido" 67): ahí reescalar no es una corrección y qguard lo
  avisa. Los umbrales del aviso de R18 son de 3 cúbits y circuitos aleatorios.
- **Lo que todavía NO hace:** no elimina el daño (residual típico 0,25–0,5); con más de ~4 cúbits la SDP crece como
  4ⁿ y se vuelve lenta; las puertas se dan como matrices, no como `QuantumCircuit`.

## En qué se diferencia de herramientas existentes (ver `investigacion/BIBLIOGRAFIA.md`)
- QML-PipeGuard (arXiv:2605.25066) y QCIVET (arXiv:2605.13109): **detectan** desviaciones en las pruebas o el
  pipeline; no calculan el peor cambio que pasa las pruebas sobre un observable no comprobado.
- COBALT QAI (arXiv:2604.06712): análisis estático de vulnerabilidades de software de simuladores; otro nivel.
- "Towards an Antivirus for Quantum Computers" (arXiv:2203.02649): detección de programas maliciosos; otra amenaza.

Autor: Daniel Ramírez Atienza.
