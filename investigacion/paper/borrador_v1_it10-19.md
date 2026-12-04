# Maximum undetectable damage of adversarial manipulation in noisy quantum circuits

*Draft v1 (iteration 10, 2026-12-03). Author: Daniel Ramírez Atienza.*
*Status labels used in this draft: **proved**, **numerically checked**, **conjecture**. Numbers refer to the
experiments in `investigacion/experimentos/` and to the results list `investigacion/RESULTADOS.md` (R1–R6).*

## Abstract
A user who runs a circuit on an untrusted quantum cloud provider can usually afford only light-weight checks: a few
expectation values compared against reference values with tolerance δ. We ask how far a provider can shift the
observable the user actually cares about while passing those checks, and how this maximum undetectable damage D(k)
depends on the layer k at which the manipulation is inserted and on the type of hardware noise. For mixed-unitary
attackers (a random gate chosen per shot) D(k) is an exact semidefinite program; for general channels it is an upper
bound; for a single fixed gate we obtain lower bounds by non-convex optimisation. We prove that under global
depolarizing noise the attacked layer is irrelevant, D(k) = (1−p)^L D₀(δ/(1−p)^L), and we give a closed-form test-free
bound whose behaviour separates unital from non-unital noise. Numerically, with 2–4 qubits, amplitude damping (non-unital)
makes late attacks markedly more damaging than early ones (D(L)/D(1) up to 1.74 on average for 4 qubits at p = 0.1,
versus 1.33 for local depolarizing noise). Local single-qubit tests barely protect a two-qubit correlation (undetectable
shift ≈ 0.85 of a range of 2 without noise); adding the correlations that come for free from the same measurement
settings lowers the worst-case damage by 19–51%. A single fixed gate achieves 77–100% of the randomized attacker's
damage. We release `qguard`, a small Python tool that computes D(k) per layer for a given circuit, noise model and test
set, and recommends extra tests with their shot cost.

## Introduction
Cloud access is today the main way to run quantum circuits, and the user cannot inspect what the provider executes.
A dishonest or compromised provider (or a compromised compiler stage) could insert operations into the circuit. Previous
work has shown that such insertions are feasible and stealthy in practice [Roy et al. 2402.01552; Quantum Trojan
Insertion 2502.08880], and has proposed detection based on measurement statistics [QML-PipeGuard 2605.25066] or on
device fingerprints [QuanGuard 2408.11203]. Strong guarantees exist through cryptographic verification of delegated
computation [2510.08548; 2005.01510], but they require special protocols that most users do not run.

We study the intermediate, practical setting: the user keeps the circuit as it is and checks a few expectation values
M_i against trusted reference values, accepting the run if every check agrees within δ (δ is set by the shot budget,
shots ≈ (z/δ)² per measurement setting). The question is quantitative: **what is the largest change in the target
observable O that passes all checks, and where in a noisy circuit should an attacker act to maximise it?** Noise matters
twice: it damps whatever the attacker does before it reaches the output, and it changes the state the attacker acts on.

Contributions:
1. A formulation of D(k) as convex programs (mixed-unitary attacker: exact SDP via majorization; general channel:
   SDP upper bound) and non-convex lower bounds for a single gate (Section Model).
2. **Lemma 1 (proved):** under global depolarizing noise D(k) is independent of k and given by a single noiseless SDP.
3. **Lemma 2 (proved):** a closed-form test-free bound per layer; its "leverage" term grows with k for any noise, while
   its "material" term (the order of the attacked state) decreases with k only for unital noise. This gives a partial
   mechanism for why non-unital noise favours late attacks.
4. **Numerical evidence** (2–4 qubits) that amplitude damping makes late attacks more harmful than early ones, that
   free correlation checks reduce the worst case by 19–51%, and that a single fixed gate is nearly as strong as a
   per-shot randomized attacker.
5. `qguard`, an open defensive tool implementing these computations.

## Related Work
*Hardware Trojans and gate insertion.* Roy et al. (2402.01552) insert single-gate Trojans at different positions and
measure their effect experimentally; Quantum Trojan Insertion (2502.08880) hides gates in idle slots. These works show
feasibility; they do not bound the damage that remains undetected by a given test set.

*Detection with measurement statistics.* QML-PipeGuard (2605.25066) detects channel substitution in cloud pipelines with
local and correlation tests, gives shot bounds and notes that substitutions changing only correlations are invisible to
local tests. Its Theorem 5.1 bounds the deviation on the tests themselves; it does not compute the worst-case shift of an
unchecked target observable, nor its dependence on depth or noise type, and it lists entangling and non-unitary
substitutions as open. Fernández-Barrios et al. (2609.17150) define "integrity blind regions" set-theoretically, without
hardware noise. In entanglement swapping, 2611.26436 shows that an untrusted relay that calibrates the noise level
can hide a deviation of order Δ/(1−γ_max) inside it, so the noise floor must come from outside the data; this is the
same trusted-reference issue we list in Limitations (read from search summary only). We are not aware of work that computes the magnitude of the undetectable change as a function of the
attacked layer (searches documented in `investigacion/BIBLIOGRAFIA.md`; not a systematic review).

*Noise-induced shallowness.* Mele et al. (2403.13927) show that, on average over 2-design circuits and for any
non-unitary local noise, expectation values depend only on the last O(log) layers. Their results are average-case and
do not separate unital from non-unital noise in the main theorem; our Lemma 2 is worst-case per circuit and does
separate them. The global depolarizing approximation (2601.16317) suggests why local depolarizing noise behaves almost
like global noise in our random circuits.

*Verification.* SDP-based state verification with noisy measurements (2406.01470) and cryptographic verification of
observable estimation (2510.08548) provide the convex-optimisation tools and the strong-guarantee alternative,
respectively. Shot cost of program tests is studied in 2510.22418.

## Model
*Circuit.* n qubits start in |0…0⟩. Each of L layers applies a gate U_j (in the experiments, Haar-random on the full
2ⁿ-dimensional space) followed by a noise channel N: global depolarizing ρ ↦ (1−p)ρ + p I/d; local depolarizing on
each qubit; or amplitude damping on each qubit (T1, non-unital). The target observable is O (here Z₁Z₂ or Z^{⊗n}); the
tests are Paulis M_i (default: the 3n single-qubit Paulis).

*Attack.* The attacker applies a channel A right after the gate of layer k. Writing ρ_k for the state at that point and
Φ_k for the rest of the circuit, the change in an observable X is Tr[Φ_k†(X)(A(ρ_k) − ρ_k)] (Heisenberg picture). Then

D(k) = max_A |Tr[O_k(A(ρ_k) − ρ_k)]| subject to |Tr[M_{i,k}(A(ρ_k) − ρ_k)]| ≤ δ for all i,

with X_k = Φ_k†(X). Attacker classes: *unitary* (a fixed gate), *mixed-unitary* (a gate drawn at random for each shot;
by Uhlmann's theorem the reachable states are exactly those majorized by ρ_k, which gives an exact SDP with Ky Fan sum
constraints), and *general channel* (any CPTP map, possibly with ancillas; SDP upper bound). The provider can implement
the mixed-unitary attacker trivially, so we treat it as the realistic worst case.

*Solvers.* cvxpy with CLARABEL, falling back to SCS (eps 1e-9) when CLARABEL fails or reports low accuracy. Unitary
attacker: two independent local optimisers (constrained SLSQP; quadratic penalty with L-BFGS-B), 10–25 restarts each.

## Results
**R1 — Lemma 1 (proved; numerically checked).** Under global depolarizing noise, for mixed-unitary (resp. unitary)
attackers, D(k) = (1−p)^L D₀(δ/(1−p)^L) for every k, where D₀ is the noiseless damage at the ideal output state
(resp. restricted to pure states). The noise after the attack damps the damage by (1−p)^{L−k}, and the noise before it
mixes the attacked state by (1−p)^k; the two effects cancel exactly. Checked to 9×10⁻⁸ on 400 two-qubit and 48 three-qubit
cases; local noise violates the formula by ≈0.2 (negative control). Consequence: one SDP instead of L.

**R2 (proved).** At k = 1 the attacked state is pure, and a general channel is no stronger than a mixed-unitary one.

**R3 — Lemma 2 (proved; numerically checked).** Without tests, D_mu(k) = max(M_k − t_k, t_k − m_k), where t_k = Tr(O_kρ_k)
and M_k, m_k are the von Neumann trace-inequality extremes over unitaries of ρ_k; D_gen(k) = max(λ_max(O_k) − t_k,
t_k − λ_min(O_k)). With tests these are upper bounds. (ii) The spread λ_max(O_k) − λ_min(O_k) is non-decreasing in k for
any noise. (iii) For unital noise the spectrum of ρ_{k+1} is majorized by that of ρ_k (the state only gets more mixed);
for amplitude damping this fails (57 of 190 steps checked). The test-free bound explains 1.54× of the 1.96× late/early
ratio observed with amplitude damping, so the mechanism is only partial.

**R4 — Noise type decides the most dangerous layer (numerically checked).** Two qubits, L = 20, δ = 0.02, local tests,
target Z₁Z₂ (5 circuits): D(k) is flat for global noise (R1), almost flat for local depolarizing noise (≤15% variation),
and grows with k for amplitude damping (D(20)/D(1) ≈ 2.4 at p = 0.1). With L = 8 and n = 2, 3, 4 (3 circuits each),
D(L)/D(1) is larger for amplitude damping than for local depolarizing noise in 11 of 12 paired comparisons; at n = 4,
p = 0.1 the means are 1.74 vs 1.33, with absolute damage at the last layer ≈0.39 vs ≈0.14. *Conjecture (H10):* with
local depolarizing noise the most vulnerable layer is intermediate.

**R5 — Defence (numerically checked).** Without noise, local tests leave an undetectable shift of ≈0.85 on Z₁Z₂.
Adding the correlations obtained from the same three measurement settings (zero extra shots) reduces max_k D(k) by
19–51% (averages over 9 configurations: 2 qubits × 3 noises × 2 values of p, 3 circuits each, L = 8; and 3 qubits ×
3 noises, 2 circuits each, L = 4); the best single extra test reduces it by 14–43% and the
worst by ≈0%, and which test is best depends on the circuit. The residual damage is still 0.25–0.49. Tests that commute
with the target and with each other reinforce each other (XX alone: 0–3%; XX+YY: 21–51%; conjecture H11).

**R6 — Fixed gate vs randomized attacker (numerically checked).** Over 27 cases (2 qubits, three noises, k ∈ {1, 5, 10}),
D_unitary/D_mixed lies in [0.77, 1.00], mean 0.955 (amplitude damping), 0.982 (local), 0.999 (global). The two
optimisers agree in every case. The gap is largest when the attacked state is pure (k = 1) and vanishes at k = L
(9/9 cases).

**Tool.** `qguard` (Python, 19 tests) computes D(k) per layer, uses Lemma 1 when noise is global (35–75× faster), gives
the Lemma 2 bound instantly, and recommends extra tests with their shot cost. On 18 two-qubit circuits (three noises,
p ∈ {0.05, 0.1}, L = 8), "free correlations + one recommended test" (90 000 shots) cuts the worst-case damage by 51.5% on
average, versus 8.6% for a random extra weight-2 test at the same cost and 0% for local tests alone (67 500 shots).
These circuits come from the same random ensemble used to develop the method (no structured circuits yet).

**R7 — Correction from iteration 11 (numerically checked).** The dichotomy of R4 depends on circuit structure. With
brickwork layers of 1- and 2-qubit Haar gates (n = 2, 3, 4), global noise still gives a flat D(k) (Lemma 1), but local
depolarizing noise gives D(8)/D(1) as large as amplitude damping or larger (n = 4, p = 0.1: 2.38 vs 2.21; damping
larger in only 6 of 15 paired cases). Late attacks are worse for both local noise models. *The abstract and Discussion
above overstate the unital/non-unital dichotomy and must be rewritten in the next paper update.* Conjecture (H13): full
Haar layers scramble like a 2-design, making local noise act like global noise.

**R8 — Depth dichotomy (iteration 12).** *Lemma 3 (proved):* under local (or global) depolarizing noise, for any gates
and any layer k, D_mu(k) ≤ 2(1−p)^L ‖O − Tr(O)I/d‖₂ ‖ρ_1 − I/d‖₂, with or without tests (the mixed-unitary attack fixes
I/d; Cauchy–Schwarz; Pauli contraction). *Numerically* (n = 3, L ∈ {8, 16, 24}, Haar and brickwork): with amplitude
damping the damage of a last-layer attack stays at 0.21–0.29 at L = 24 while with local depolarizing noise it falls to
0.005–0.010; D(L)/D(1) reaches 6–7 with damping vs 1.2–1.4 with local noise (damping larger in 20/20 paired cases with
L ≥ 16, both structures). The unital/non-unital dichotomy is therefore robust in its depth form; this should replace
the L = 8 ratio claim in the Abstract.

**R9 — With mitigation, depth helps the attacker (iteration 14).** *Corollary of Lemma 1 (proved):* under global noise,
a user who rescales the noisy estimate by η^{−L} suffers damage D₀(δ/η^L) on the corrected value, which is
non-decreasing in L and reaches the test-free damage once δ/η^L exceeds the range of the tests (numerically: 10/10
monotone series, saturation at L ≈ 32–40 for n = 3, p = 0.1). Keeping the protection requires shots ∝ η^{−2L}, the
familiar exponential cost of error mitigation seen here as a loss of detection power. Lemma 3 is therefore not a
security guarantee: the honest signal vanishes at the same rate. Without mitigation, the worst-case damage exceeds the
honest |⟨ZZZ⟩| in 60/60 random circuits (n = 3), although this ratio is noisy because random circuits have tiny signals.

## Discussion
The picture that emerges is a unital / non-unital dichotomy. With unital noise the noise before the attack destroys
exactly (global) or almost exactly (local) the advantage gained by having less noise after it, so the layer hardly
matters. Amplitude damping pushes the state back towards |0…0⟩, restoring order the attacker can rearrange, and late
attacks win. For defenders this means: (i) on hardware dominated by T1, the last layers deserve the most scrutiny;
(ii) single-qubit checks give little assurance about correlations, and the cheapest useful fix is to also compute the
correlations already available from the same settings; (iii) the convex mixed-unitary value is the right risk number,
because it is exact, cheap and nearly attained even by a single gate.

## Limitations
- Small systems (2–4 qubits) and Haar-random layers on the full register; structured circuits (QAOA, VQE ansätze,
  brickwork of 2-qubit gates) and realistic calibrated noise (T1+T2 from public device data) are not yet studied.
- The SDP size grows as 4ⁿ; beyond ~5 qubits the method needs a different formulation.
- The unitary attacker values are lower bounds (non-convex optimisation).
- We assume the user knows the honest values of the tests (a trusted reference); obtaining it is itself non-trivial
  (the "circularity" noted by PipeGuard).
- Literature searches are documented but not systematic; novelty claims are limited to "we are not aware of".
- No hardware validation yet.
