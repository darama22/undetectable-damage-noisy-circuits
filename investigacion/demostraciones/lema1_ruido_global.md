# Lema 1 — Con ruido despolarizante global, el daño indetectable no depende de la capa atacada

**Estado:** demostrado (prueba completa abajo) y comprobado numéricamente (experimento 002).
**Iteración:** 1 (2026-12-03).

## Enunciado

Sea un circuito de n cúbits (dimensión d = 2ⁿ) que parte de un estado puro ρ₀ = |0…0⟩⟨0…0|.
Tiene L capas; la capa l aplica una puerta unitaria U_l y después el ruido despolarizante global

    N(A) = η·A + (1 − η)·Tr(A)·I/d,        η = 1 − p,  0 ≤ p < 1.

Un atacante actúa con un canal 𝒜 justo después de U_k y antes del ruido de la capa k
(1 ≤ k ≤ L). El usuario quiere estimar ⟨O⟩ y acepta la ejecución si |Δ⟨M_i⟩| ≤ δ para
todas sus pruebas M_i (observables hermíticos cualesquiera, en número cualquiera).

Sea |ψ_L⟩ = U_L ⋯ U_1 |0…0⟩ el estado final **ideal, sin ruido**, y ψ_L = |ψ_L⟩⟨ψ_L|. Para ε ≥ 0 se define
el daño del caso sin ruido:

    D₀(ε)      = max_{τ estado}  |Tr(O(τ − ψ_L))|   s.a. |Tr(M_i(τ − ψ_L))| ≤ ε  ∀i
    D₀ᵖᵘʳᵒ(ε)  = lo mismo, pero con τ restringido a estados puros.

Entonces:

1. **Atacante mixto-unitario** (mezclas aleatorias de puertas): para todo k,
   **D_mu(k) = η^L · D₀(δ / η^L).**
2. **Atacante unitario** (una sola puerta): para todo k,
   **D_u(k) = η^L · D₀ᵖᵘʳᵒ(δ / η^L).**

En particular, ninguno de los dos depende de k, del número de cúbits ni de las puertas
intermedias salvo a través del estado ideal final ψ_L.

## Hechos previos (con prueba)

**F1 (conmuta con unitarios).** Para toda matriz A y unitario U: N(UAU†) = U·N(A)·U†.
*Prueba.* N(UAU†) = η UAU† + (1−η) Tr(UAU†) I/d. Como Tr(UAU†) = Tr(U†UA) = Tr(A) y
I = U I U†, esto es U[ηA + (1−η)Tr(A) I/d]U† = U N(A) U†. ∎

**F2 (composición).** Para m ≥ 0: N^m(A) = η^m A + (1 − η^m) Tr(A) I/d.
*Prueba por inducción.* m = 0 es la identidad. Si vale para m, como N es lineal, conserva la traza
y N(I/d) = η I/d + (1−η) I/d = I/d:
N^{m+1}(A) = N(η^m A + (1−η^m)Tr(A) I/d) = η^m[ηA + (1−η)Tr(A) I/d] + (1−η^m)Tr(A) I/d
= η^{m+1} A + (η^m − η^{m+1} + 1 − η^m) Tr(A) I/d = η^{m+1} A + (1 − η^{m+1}) Tr(A) I/d. ∎

## Demostración

**Paso 1: el estado justo antes del ataque.** Sea 𝒰_l(A) = U_l A U_l†. El estado tras U_k es
ρ_k = 𝒰_k ∘ N ∘ 𝒰_{k−1} ∘ N ∘ ⋯ ∘ N ∘ 𝒰_1 (ρ₀), con k − 1 aplicaciones de N. Por F1 cada N puede
moverse a la izquierda de cualquier 𝒰; moviéndolas todas: ρ_k = N^{k−1}(V_k ρ₀ V_k†) con
V_k = U_k⋯U_1. Por F2, y como Tr ρ₀ = 1:

    ρ_k = a·ψ_k + (1 − a)·I/d,      a = η^{k−1},   ψ_k = V_k ρ₀ V_k† (puro).

**Paso 2: el resto del circuito.** Tras el ataque quedan el ruido de la capa k y las capas
k+1,…,L: R_k = N ∘ 𝒰_L ∘ N ∘ ⋯ ∘ 𝒰_{k+1} ∘ N, con L − k + 1 ruidos. Igual que antes, con
W = U_L⋯U_{k+1} (W = I si k = L) y b = η^{L−k+1}:

    R_k(σ) = b·WσW† + (1 − b)·Tr(σ)·I/d.

Para cualquier observable A y estados σ, ρ (traza 1), el término de la identidad se cancela:

    Tr(A R_k(σ)) − Tr(A R_k(ρ)) = b·Tr(A W(σ − ρ)W†).            (∗)

**Paso 3: lo que puede producir el atacante.**
*Mixto-unitario:* σ = Σ_j q_j V_j ρ_k V_j† (q_j ≥ 0, Σq_j = 1). Sustituyendo el Paso 1, y como
V_j I V_j† = I: σ = a·τ + (1−a)·I/d con τ = Σ_j q_j V_j ψ_k V_j†.
El conjunto de τ alcanzables es **todo** el conjunto de estados: τ es siempre un estado, y al revés,
dado un estado τ = Σ_j λ_j |φ_j⟩⟨φ_j| (descomposición espectral), basta tomar q_j = λ_j y unitarios
V_j con V_j|ψ_k⟩ = |φ_j⟩ (existen porque ambos vectores tienen norma 1; se completan bases ortonormales).
*Unitario:* σ = Vρ_kV† = a·VψV† + (1−a)I/d, y VψV† recorre exactamente todos los estados puros.
En ambos casos: **σ − ρ_k = a·(τ − ψ_k)**.

**Paso 4: juntar.** Por (∗), para el objetivo y para cada prueba:

    Δ⟨O⟩   = b·a·Tr(O W(τ − ψ_k)W†)   = η^L · Tr(O(τ' − ψ_L)),
    Δ⟨M_i⟩ = η^L · Tr(M_i(τ' − ψ_L)),

porque b·a = η^{L−k+1}·η^{k−1} = η^L, Wψ_kW† = ψ_L y τ' := WτW†. La aplicación τ ↦ WτW† es una
biyección del conjunto de estados (y del de estados puros) en sí mismo. Luego

    D(k) = max_{τ'} η^L |Tr(O(τ' − ψ_L))|   s.a.  η^L |Tr(M_i(τ' − ψ_L))| ≤ δ  ∀i.

Dividiendo la restricción entre η^L > 0 queda |Tr(M_i(τ' − ψ_L))| ≤ δ/η^L, y sacando η^L del
objetivo se obtiene D_mu(k) = η^L D₀(δ/η^L) (τ' cualquier estado) y D_u(k) = η^L D₀ᵖᵘʳᵒ(δ/η^L)
(τ' puro). Ninguna expresión contiene k. ∎

## Consecuencias

- **C1 (decaimiento exponencial con la profundidad).** Como |Tr(O(τ' − ψ_L))| ≤ λ_max(O) − λ_min(O),
  D(k) ≤ η^L (λ_max(O) − λ_min(O)); para O = Z₁Z₂: D ≤ 2(1−p)^L, sea cual sea k y δ.
- **C2 (el ruido "agranda" la tolerancia).** Con ruido global, el problema es el del circuito sin
  ruido con la tolerancia inflada δ/η^L, y el resultado se reescala por η^L. Como D₀ es no decreciente
  en ε, más ruido = el usuario efectivamente tolera más, pero el efecto visible se comprime.
- **C3 (el atacante unitario puede ser estrictamente más débil).** D₀ᵖᵘʳᵒ ≤ D₀ y puede ser menor:
  en el experimento 002 (2 cúbits, L = 8, p = 0,05) D_u = 0,660 < D_mu = 0,683. Así que una diferencia
  unitario < mixto **no es necesariamente un fallo del optimizador**.

## Observación (demostrada): en k = 1 el canal general no es más fuerte

Con cualquier modelo de ruido, el ataque en k = 1 actúa sobre ρ_1 = U_1ρ₀U_1†, que es puro. Desde un
estado puro, un mixto-unitario alcanza cualquier estado (Paso 3), igual que un canal general. Por tanto
D_gen(1) = D_mu(1). Comprobado en los tres barridos del experimento 001: |gen − mixto| ≤ 3,2·10⁻⁸ en k = 1.

## Qué NO dice el lema (límites)

- No vale para el **canal general** con k > 1: entonces σ − ρ_k no tiene por qué ser múltiplo de a
  (el atacante puede "purificar" el estado), y en el experimento 001 D_gen crece con k.
- No vale para ruido **local** ni **amortiguamiento**, que no conmutan con puertas entrelazantes
  (control negativo del experimento 002: con ruido local la fórmula falla por ≈ 0,2).
- Hecho conocido (no demostrado aquí): los únicos canales que conmutan con **todos** los unitarios
  de dimensión d son de la forma ηA + (1−η)Tr(A)I/d. Por eso el lema caracteriza exactamente el caso
  en que la capa no importa por la razón "trivial" de conmutación.

## Comprobación numérica (experimento 002)

| Prueba | Casos | Error máx. |fórmula − SDP directa| |
|---|---|---|
| A. 400 valores del barrido global del exp. 001 (2 cúbits, L = 20) | 5 semillas × 4 p × 20 k | 9,1·10⁻⁸ |
| B. 3 cúbits, L = 6, O = Z₁Z₂Z₃, 9 pruebas locales | 2 semillas × p∈{0,05; 0,2} × δ∈{0,01; 0,05} × 6 k | 2,3·10⁻⁸ |
| C. Control negativo: ruido local, mismos casos | 8 × 6 | 0,20–0,23 (la fórmula falla, como debe) |
| D. Atacante unitario, 2 cúbits, L = 8, k ∈ {1,4,8} | p ∈ {0,05; 0,1} | D_u idéntico en los 3 k (diferencias < 10⁻¹¹) |

## Relación con la literatura

La conmutación de F1 es estándar (se usa en mitigación de errores, p. ej. arXiv:2204.09725 y
arXiv:2307.11740). No he encontrado (2 búsquedas, ver BIBLIOGRAFIA.md) que se haya aplicado al daño
indetectable por capa. El lema es corto y casi directo: su papel en el paper es de **caso de referencia**
(baseline) que explica por qué la dependencia con k observada con otros ruidos es un efecto del tipo de
ruido y no del modelo.
