# Lema 2 — Daño sin pruebas en forma cerrada y las dos fuerzas que deciden la capa

**Estado:** (i), (ii) y (iii) demostrados; comprobados numéricamente (experimento 003). La explicación de H2
que se deriva es **parcial** (ver "Qué explica y qué no").
**Iteración:** 4 (2026-12-03).

## Notación
Mismo modelo que el Lema 1, pero con cualquier ruido por capa N (canal CPTP: global, local, amortiguamiento…).
- ρ_k: estado justo antes del ataque (tras U_k).
- O_k := Φ_k†(O): el observable objetivo "visto desde la capa k" (resto del circuito en imagen de Heisenberg).
- t_k := Tr(O_k ρ_k): valor honesto (= ⟨O⟩ final sin ataque).
- λ↓(A), λ↑(A): autovalores de A en orden decreciente / creciente. amp(A) := λ_max(A) − λ_min(A).
- M_k := Σ_i λ↓_i(ρ_k) λ↓_i(O_k),   m_k := Σ_i λ↓_i(ρ_k) λ↑_i(O_k).

## Enunciado
**(i) Forma cerrada sin pruebas.** Sin pruebas (o δ = ∞), el daño máximo es exactamente
  - atacante mixto-unitario: T_mu(k) = max(M_k − t_k, t_k − m_k);
  - atacante canal general: T_gen(k) = max(λ_max(O_k) − t_k, t_k − λ_min(O_k)) ≤ amp(O_k).
  Con cualquier conjunto de pruebas y cualquier δ: D_mu(k; δ) ≤ T_mu(k) y D_gen(k; δ) ≤ T_gen(k).

**(ii) El observable "crece" hacia el final, con cualquier ruido.** amp(O_k) ≤ amp(O_{k+1}) para todo k < L.

**(iii) Con ruido unital, el estado "se gasta".** Si N es unital (N(I) = I), λ(ρ_{k+1}) está mayorizado por
λ(ρ_k): para todo j, Σ_{i≤j} λ↓_i(ρ_{k+1}) ≤ Σ_{i≤j} λ↓_i(ρ_k).

## Demostración

**(i)** *Mixto-unitario.* El conjunto alcanzable desde ρ_k es S = {Σ_j q_j V_j ρ_k V_j†}, la envolvente convexa de
la órbita unitaria {Vρ_kV†}. La función f(σ) = Tr(O_k σ) es lineal, así que sobre S toma valores en un intervalo
cuyos extremos se alcanzan en la órbita (el máximo de una función lineal sobre una envolvente convexa se alcanza en
un punto del conjunto generador). Sobre la órbita, por la desigualdad de traza de von Neumann,
Tr(O_k Vρ_kV†) ≤ Σ_i λ↓_i(O_k) λ↓_i(Vρ_kV†) = M_k, con igualdad si V lleva el i-ésimo autovector de ρ_k al i-ésimo
autovector de O_k (ambos ordenados de mayor a menor); igualmente el mínimo es m_k (alineando con el orden creciente).
Luego f(S) = [m_k, M_k]. El daño es |f(σ) − t_k| y t_k = f(ρ_k) ∈ [m_k, M_k], de modo que su máximo es
max(M_k − t_k, t_k − m_k).
*Canal general.* σ recorre todos los estados; f(σ) recorre [λ_min(O_k), λ_max(O_k)] (extremos en los autovectores).
Mismo razonamiento. Además, como t_k está en ese intervalo, T_gen(k) ≤ amp(O_k).
*Con pruebas.* Añadir restricciones |Tr(M_i(σ − ρ_k))| ≤ δ solo reduce el conjunto factible; el máximo no puede
crecer. ∎

**(ii)** Por la definición del circuito, O_k = N†(U_{k+1}† O_{k+1} U_{k+1}) para k < L (el resto del circuito desde
la capa k es: ruido de la capa k, puerta U_{k+1}, y el resto desde la capa k+1). Sea A = U_{k+1}† O_{k+1} U_{k+1};
la conjugación unitaria no cambia los autovalores: λ(A) = λ(O_{k+1}). Como N conserva la traza, su adjunto N† es
unital (N†(I) = I), y como N es completamente positivo, N† es positivo. De λ_min(A)·I ≤ A ≤ λ_max(A)·I se obtiene,
aplicando N† (positivo y unital), λ_min(A)·I ≤ N†(A) ≤ λ_max(A)·I. Así los autovalores de O_k están dentro de
[λ_min(O_{k+1}), λ_max(O_{k+1})] y amp(O_k) ≤ amp(O_{k+1}). ∎

**(iii)** ρ_{k+1} = U_{k+1} N(ρ_k) U_{k+1}†, y la conjugación unitaria no cambia autovalores, así que basta ver
λ(N(ρ)) ≺ λ(ρ). Sea ρ = Σ_l λ_l |e_l⟩⟨e_l| y N(ρ) = Σ_j μ_j |f_j⟩⟨f_j| (descomposiciones espectrales), N(A) = Σ_i K_i A K_i†
con Σ_i K_i†K_i = I (traza) y Σ_i K_iK_i† = I (unital). Entonces μ_j = ⟨f_j|N(ρ)|f_j⟩ = Σ_l D_{jl} λ_l con
D_{jl} = Σ_i |⟨f_j|K_i|e_l⟩|² ≥ 0. Filas: Σ_l D_{jl} = ⟨f_j|Σ_i K_i K_i†|f_j⟩ = 1. Columnas: Σ_j D_{jl} = ⟨e_l|Σ_i K_i†K_i|e_l⟩ = 1.
D es doblemente estocástica, y por el teorema de Hardy–Littlewood–Pólya μ = Dλ ≺ λ. ∎

## Qué significa (la "explicación" de H2)
El daño máximo que puede producir el atacante mixto-unitario depende de dos cosas:
1. **Material para manipular:** lo ordenado (puro) que está ρ_k. Entra en T_mu a través de λ↓(ρ_k).
2. **Palanca:** cuánto amplifica el resto del circuito lo que el atacante cambie, medido por amp(O_k).

Por (ii), la palanca **siempre** crece al atacar más tarde (menos ruido detrás). Por (iii), con ruido **unital** el
material **siempre** disminuye al atacar más tarde. Son dos efectos en sentidos opuestos: con ruido global se
cancelan exactamente (Lema 1); con ruido local casi. Con ruido **no unital** (amortiguamiento) (iii) deja de valer:
el ruido empuja hacia |0…0⟩, que es puro, y puede **devolver** orden al estado, así que el material no decrece de
forma monótona y gana la palanca. Para el atacante con canal general no hay "material" (puede preparar cualquier
estado), solo palanca: por eso T_gen crece con k con todos los ruidos (H7).

## Qué explica y qué no (comprobado en el experimento 003)
- (i) exacto frente a la SDP sin pruebas: error ≤ 5·10⁻⁹. Cotas D ≤ T: 0 violaciones en los 1200 pares de los 3 barridos.
- (ii): 0 violaciones en 570 pasos k → k+1 (3 ruidos × 10 circuitos × 19).
- (iii): con ruido global y local, las sumas de Ky Fan de ρ nunca crecen (0/190 pasos cada uno). Con amortiguamiento
  crecen en 57/190 pasos (30 %): la condición falla de verdad.
- **Parcial:** la cota sin pruebas sigue la tendencia pero no la magnitud: con amortiguamiento D(20)/D(1) medio = 1,96
  y T(20)/T(1) medio = 1,54; con local 1,11 frente a 1,03. Las pruebas (δ = 0,02) amplifican la diferencia entre capas;
  eso no lo explica el Lema 2.
- No es un teorema de "D crece con k con amortiguamiento": es un mecanismo demostrado (la ruptura de (iii)) más evidencia
  numérica. Falta una cota inferior o una fórmula con pruebas.

## Relación con la literatura
- Desigualdad de von Neumann, Hardy–Littlewood–Pólya, positividad del adjunto y que los canales unitales desordenan:
  resultados clásicos (los uso con prueba incluida o como teoremas de libro).
- Mele et al. (arXiv:2403.13927), Teorema 1: en **promedio** sobre circuitos de 2-diseño, cualquier ruido no unitario
  (unital o no) hace que solo importen las últimas O(log n) capas. Nuestro Lema 2 es de **peor caso**, para un circuito
  concreto, incluye al atacante y distingue unital de no unital. Su Teorema 9 (varianza del gradiente de un parámetro
  en la capa k = exp(−Θ(L−k)), solo para ruido no unital) es la versión "promedio" más cercana a nuestra (ii).
