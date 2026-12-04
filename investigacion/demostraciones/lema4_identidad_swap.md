# Lema 4 — Las correlaciones XX e YY acotan cuánto puede subir una ZZ (identidad del SWAP)

**Iteración 21, 2026-12-03. Estado: demostrado (prueba abajo) + comprobado numéricamente (exp. 014, 81/81; exacto sin ruido).**

## Enunciado
Para dos cúbits i, j, SWAP_ij = (I + X_iX_j + Y_iY_j + Z_iZ_j)/2. Sea σ el estado final del circuito (atacado en
cualquier capa y con cualquier canal) y h los valores honestos de las pruebas. Si las pruebas X_iX_j e Y_iY_j pasan con
tolerancia δ, entonces

    ⟨Z_iZ_j⟩_σ − ⟨Z_iZ_j⟩_h ≤ 2(1 − ⟨SWAP_ij⟩_h) + 2δ.

Para un objetivo C = Σ_{aristas} Z_iZ_j, comprobando XX e YY en cada arista (salen gratis con los ajustes todo-X y todo-Y):

    D ≤ max( Σ_aristas 2(1 − ⟨SWAP_e⟩_h) + 2δ·|aristas| ,  ⟨C⟩_h − λ_min(C) ).

## Prueba
1. SWAP tiene autovalores +1 (triplete) y −1 (singlete), así que SWAP ≤ I, es decir X X + Y Y + Z Z = 2·SWAP − I ≤ I.
   La desigualdad de operadores vale igual sobre n cúbits (tensor con la identidad en los demás).
2. Tomando el valor esperado en σ: ⟨ZZ⟩_σ ≤ 1 − ⟨XX⟩_σ − ⟨YY⟩_σ.
3. Las pruebas dan ⟨XX⟩_σ ≥ ⟨XX⟩_h − δ y ⟨YY⟩_σ ≥ ⟨YY⟩_h − δ. Sustituyendo:
   ⟨ZZ⟩_σ − ⟨ZZ⟩_h ≤ 1 − ⟨XX⟩_h − ⟨YY⟩_h − ⟨ZZ⟩_h + 2δ = 2(1 − ⟨SWAP⟩_h) + 2δ.
4. Sumando sobre aristas se acota la subida de C. La bajada no puede pasar de λ_min(C): ⟨C⟩_σ ≥ λ_min(C). ∎

Solo usa el estado final, así que vale para cualquier atacante (unitario, mixto, canal general) y cualquier capa.

## Qué dice y qué no
- Si el estado honesto es simétrico en la pareja (⟨SWAP⟩_h = 1), la ZZ solo puede subir 2δ: las pruebas gratis XX e YY
  vigilan la ZZ casi tan bien como medirla. Es el caso del óptimo de QAOA en el triángulo (estado uniforme sobre los 6
  cortes, XX = YY = 2/3, ZZ = −1/3, SWAP = 1): D = 6δ = 0,12 exacto, y el SDP da 0,120 (exp. 014).
- Con ruido ⟨SWAP⟩_h < 1 y la cota se afloja (Heron: 0,20–0,32 frente a 0,17–0,28 medido; ×10: 0,83–1,62 frente a
  0,38–0,76).
- **No** acota la bajada: ahí manda λ_min(C). En el triángulo el honesto ya está en el mínimo, así que no hay bajada.
- La desigualdad XX + YY + ZZ ≤ I es elemental (descomposición singlete/triplete) y conocida; lo que aporta es leerla
  como garantía de las pruebas gratis. No he buscado si alguien la ha usado así.
