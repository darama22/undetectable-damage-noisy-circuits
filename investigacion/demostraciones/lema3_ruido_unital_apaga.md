# Lema 3 — Con ruido despolarizante el daño indetectable se apaga con la profundidad total, en todas las capas

**Iteración 12, 2026-12-03. Estado: demostrado (prueba corta abajo) + comprobado numéricamente (exp. 008, 90/90).**

## Enunciado
Circuito de n cúbits (d = 2ⁿ), estado inicial puro, L capas "puerta U_l (cualquiera) + ruido N", con N despolarizante
**local** de parámetro p en cada cúbit (o global de parámetro p). Para el atacante mixto-unitario (y por tanto también el
unitario) en cualquier capa k, con o sin pruebas:

    D_mu(k) ≤ 2 (1 − p)^L · ‖O − Tr(O) I/d‖₂ · ‖ρ_1 − I/d‖₂  ≤  2 (1 − p)^L · ‖O − Tr(O) I/d‖₂,

con ‖·‖₂ la norma de Hilbert–Schmidt y ρ_1 = U_1|0⟩⟨0|U_1†. Para O = Z⊗…⊗Z: D_mu(k) ≤ 2 (1 − p)^L √(d − 1).

**No vale para el atacante con canal general** (que no deja fijo I/d) ni para ruido no unital.

## Prueba
1. *El ataque deja fijo I/d.* A(ρ) = Σ_i q_i V_i ρ V_i† cumple A(I/d) = I/d, así que A(ρ) − ρ = (A − id)(X) con
   X = ρ − I/d, sin traza. Como A es una mezcla de unitarias, ‖A(X)‖₂ ≤ ‖X‖₂ y ‖(A − id)(X)‖₂ ≤ 2‖X‖₂; además
   (A − id)(X) no tiene traza.
2. *Cauchy–Schwarz.* Δ⟨O⟩ = Tr[O_k (A − id)(X_k)] = Tr[(O_k − c I)(A − id)(X_k)] para cualquier c (la traza de
   (A − id)(X_k) es 0). Con c = Tr(O_k)/d: |Δ⟨O⟩| ≤ ‖O_k − Tr(O_k) I/d‖₂ · 2 ‖ρ_k − I/d‖₂. Las pruebas solo pueden
   reducir el máximo, así que vale con cualquier conjunto de pruebas y cualquier δ.
3. *El ruido encoge la parte sin traza.* En la base de Pauli, una capa de ruido despolarizante local multiplica cada
   cadena de peso w por (1 − p)^w ≤ (1 − p) si w ≥ 1, y deja la identidad. (Global: multiplica por (1 − p) toda la
   parte sin traza.) Las puertas conservan la norma ‖·‖₂ y la parte sin traza. El canal es autoadjunto, así que lo mismo
   vale para la evolución de Heisenberg del observable.
4. *Contar capas de ruido.* Antes del ataque en la capa k hay k − 1 capas de ruido (sobre ρ); después, L − k + 1 (sobre O).
   Por 3: ‖ρ_k − I/d‖₂ ≤ (1 − p)^{k−1} ‖ρ_1 − I/d‖₂ y ‖O_k − Tr(O_k)I/d‖₂ ≤ (1 − p)^{L−k+1} ‖O − Tr(O)I/d‖₂.
   Multiplicando: (1 − p)^L, **independiente de k**. Además ‖ρ_1 − I/d‖₂ = √(1 − 1/d) ≤ 1. ∎

## Qué dice y qué no
- Con ruido unital de este tipo, **ninguna capa** es segura para el atacante en circuitos profundos: el máximo daño
  indetectable cae como (1 − p)^L. Es el mismo factor que el Lema 1 da exactamente para ruido global.
- Es una cota **floja**: en el exp. 008 (n = 3, p = 0,1) el daño real es entre el 1 % y el 14 % de la cota; el daño real
  cae ≈ 0,83 por capa frente al 0,9 de la cota (el ruido local encoge más las cadenas de peso alto).
- Con **amortiguamiento** el paso 1 sigue valiendo, pero el paso 3 no: el ruido no unital no lleva el estado a I/d
  (empuja hacia |0…0⟩), y numéricamente ‖ρ_L − I/d‖₁ se queda en ≈ 0,27–0,35 con L = 24 y D(L) en ≈ 0,21–0,29
  (exp. 008). Que D(L) no se apague con amortiguamiento es **conjetura** (H14), no demostrado.
- La desigualdad del paso 1–2 es elemental (contractividad de canales unitales y Cauchy–Schwarz); lo que aporta es su
  uso para el daño indetectable por capa. No he buscado si alguien la ha publicado en este contexto.
