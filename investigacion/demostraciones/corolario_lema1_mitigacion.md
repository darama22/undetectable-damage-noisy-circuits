# Corolario del Lema 1 — Con mitigación por reescalado, la profundidad no protege: ayuda al atacante

**Iteración 14, 2026-12-03. Estado: demostrado (consecuencia directa del Lema 1) + comprobado numéricamente (exp. 009).**

## Enunciado
Ruido despolarizante global de parámetro p en cada una de las L capas, η = 1 − p, objetivo O sin traza (p. ej. una
Pauli), pruebas M_i sin traza con tolerancia δ. El valor honesto ruidoso es ⟨O⟩_ruido = η^L ⟨O⟩_ideal, y un usuario que
corrige el ruido estima ⟨O⟩_ideal ≈ ⟨O⟩_ruido / η^L (mitigación por reescalado, exacta con este ruido). Entonces, para el
atacante mixto-unitario (o unitario) en cualquier capa:

1. el daño sobre el valor corregido es **D_corr = D(k)/η^L = D₀(δ/η^L)**, con D₀ el daño sin ruido sobre el estado ideal;
2. D_corr es **no decreciente en L** (para el mismo estado ideal);
3. cuando δ/η^L ≥ max_i (λ_max(M_i) − λ_min(M_i)) las pruebas ya no restringen nada y D_corr es el **daño sin pruebas**
   (Lema 2 sobre el estado ideal puro).

## Prueba
(1) es el Lema 1 dividido por η^L. (2): D₀(δ') es el máximo de un problema cuyo conjunto factible crece con δ', y δ/η^L
crece con L. (3): |Δ⟨M_i⟩| nunca supera la amplitud de M_i, así que con esa tolerancia toda restricción se cumple. ∎

## Lectura
- Las pruebas del usuario se hacen sobre valores ruidosos con tolerancia δ fija (la que dan sus shots). Referidas al
  cálculo ideal, equivalen a tolerancia δ/η^L, que crece exponencialmente: **cada capa de ruido debilita las pruebas**.
  Para mantener la misma protección sobre el valor corregido hace falta δ ∝ η^L, es decir, shots ∝ η^{−2L}. Es el mismo
  coste exponencial conocido de la mitigación de errores (no es nuevo como coste; lo nuevo es verlo como pérdida de
  capacidad de detección).
- Concilia con el Lema 3: el daño absoluto se apaga como η^L, pero la señal también; en relativo el atacante gana.
- Solo está demostrado para ruido global y mitigación por reescalado; con ruido local o amortiguamiento y otras
  mitigaciones (ZNE, PEC) es conjetura (los datos del exp. 009 (a) apuntan en la misma dirección).
