# Exp. 016 — Mitigación por reescalado con QAOA: el daño corregido crece con L, y con ruido local la defensa gratis se pierde antes

**Iteración 27, 2026-12-03.** Pregunta: ¿se cumple R9 (con mitigación, la profundidad ayuda al atacante) con QAOA, donde
la señal honesta es grande, y también con ruido local?

- `mitigacion.py`: ataque al final del QAOA ideal y luego L capas de ruido despolarizante (global o local, p = 0,01). Una
  Pauli de peso w se multiplica por (1−p)^L (global) o (1−p)^{wL} (local); el usuario divide cada valor por su factor y
  compara las pruebas en crudo con δ = 0,02. Equivale a tolerancia δ/η_M sobre el valor corregido (SDP de qguard con
  pruebas reescaladas η_M·M). 5 estados (óptimos p = 1 de triángulo, camino de 4, ciclo de 4, cuadrado con diagonal; gato
  del ciclo de 4 con p = 2) × global/local × locales/gratis × L ∈ {0, 10, 25, 50, 100, 200}: 120 SDP.
- `analizar.py` → `salida.txt`, `resumen.json`; `romper.py` → `salida_romper.txt`; `figura.py` → `figura5.png`
  (figura 5 del paper: (a) reducción frente a ⟨SWAP⟩, exp. 014–015; (b) ventaja de las pruebas gratis frente a L).

## Resultados
- **El daño corregido nunca baja con L: 20/20 series no decrecientes**, también con ruido local (no cubierto por el
  corolario, que es para ruido global).
- Con solo pruebas locales apenas crece (triángulo 3,06 → 3,39 con L = 200): ya estaba cerca del máximo.
- **Con pruebas gratis crece mucho y más con ruido local:** las correlaciones de peso 2 se apagan el doble de rápido que
  las locales. Ventaja de las gratis con L = 0 / 100 / 200: global 63–96 % / 56–90 % / 43–74 %; local 63–96 % / 40–72 % /
  **0 %** (con L = 200, (1−p)^{400} ≈ 0,018 y la tolerancia efectiva de las pruebas de peso 2 pasa de 1).
- Gato: 8,00 (todo el rango) con cualquier L, como en R15.

## Intento de romperlo
El atajo (pruebas reescaladas sobre el estado ideal) coincide con la simulación completa en qguard (QAOA en una capa + 49
capas identidad, ruido en cada capa, ataque antes del primer ruido, D_crudo/η) con diferencia ≤ 3,6·10⁻⁷ (4 casos).

## Límites
Sin ruido antes del ataque (el corolario del Lema 1 lo incluye para ruido global; con ruido local no está comprobado
aquí); el usuario conoce el factor de cada Pauli (mitigación ideal); p = 0,01 y δ = 0,02 fijos.
