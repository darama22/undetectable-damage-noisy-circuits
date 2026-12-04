# How much can light-weight checks miss? Maximum undetectable damage in noisy quantum circuits

*Draft v2 (iteration 20, 2026-12-03). Author: Daniel Ramírez Atienza.*
*v1 (iterations 10–19) is kept in `borrador_v1_it10-19.md`. Status labels: **proved**, **numerically checked**,
**conjecture**. R-numbers refer to `investigacion/RESULTADOS.md`; data in `investigacion/experimentos/`.*

## Abstract
A user who runs a circuit on an untrusted quantum cloud provider can usually afford only light-weight checks: a few
expectation values compared with reference values within a tolerance δ set by the shot budget. We quantify how far a
provider can shift the observable the user actually cares about while passing those checks, the *maximum undetectable
damage* D(k) of a manipulation inserted at layer k. For an attacker that draws a gate at random in every shot
(mixed-unitary) D(k) is an exact semidefinite program, and a single fixed gate already achieves 77–100% of it. With
single-qubit checks the damage on a correlation is large (≈1 of a range of 2 for three qubits); with the noise of a current
superconducting processor and practical depths, neither the attacked layer (≤12% variation) nor the noise type (2–5%)
changes it much, whereas adding the correlations that come for free from the same measurement settings lowers the
worst case by 41–55% (41–62% including the noiseless reference). We then study how noise shapes D(k). Under depolarizing noise the damage vanishes as (1−p)^L at
every layer (exactly under global noise, Lemma 1; as a bound under local noise, Lemma 3), but this is not protection:
if the user rescales the noisy estimate to correct the noise, the damage on the corrected value grows with depth up to
the test-free maximum. Under non-unital noise (T1 relaxation, also with realistic T2 and gate errors) the damage of a
last-layer attack does not vanish with depth; it saturates at a level that scales as √γ with the relaxation per layer γ,
small for current hardware. We release `qguard`, a Python tool that computes D(k) per layer for a given circuit, noise
model and test set, and recommends extra tests with their shot cost.

## 1. Introduction
Cloud access is today the main way to run quantum circuits, and the user cannot inspect what the provider executes. A
dishonest or compromised provider, or a compromised compiler stage, could insert operations into the circuit; such
insertions have been shown to be feasible and stealthy [Roy et al. 2402.01552; Quantum Trojan Insertion 2502.08880].
Detection proposals compare measurement statistics against expectations [QML-PipeGuard 2605.25066] or fingerprint the
device [QuanGuard 2408.11203]. Strong guarantees exist through cryptographic verification of delegated computation and
observable estimation [2510.08548; 2005.01510], now also combined with error mitigation [verifiable blind PEC,
2607.25704], but they require special protocols (traps, blindness) that most users do not run.

We study the intermediate, practical setting: the user keeps the circuit as it is and checks a few expectation values
M_i against trusted reference values, accepting the run if every check agrees within δ (δ ≈ z/√N for N shots per
measurement setting). The question is quantitative: **what is the largest change in the target observable O that passes
all checks, where in a noisy circuit should an attacker act, and which checks help most?**

Contributions:
1. **Formulation.** D(k) as convex programs: exact SDP for the mixed-unitary attacker (via majorization), SDP upper bound
   for general channels, non-convex lower bounds for a single gate (Section 3). A per-shot random gate is trivial for a
   provider to implement, and a single fixed gate reaches 77–100% of it (R6).
2. **Practical regime (R13, R5).** With IBM-Heron-like noise and depths 10–200, the damage is decided by the checks, not
   by the layer or the noise type; free correlation checks remove 41–55% of the worst case at zero shot cost (49–62% in the noiseless reference).
3. **Unital noise (Lemmas 1, 3; R9).** Depolarizing noise makes D(k) vanish as (1−p)^L at every layer, but with
   mitigation by rescaling, depth helps the attacker: the corrected damage is non-decreasing in L (proved for global
   noise).
4. **Non-unital noise (R8, R10–R12; Lemma 2).** The last layers stay attackable at any depth, with a residual damage that
   scales as √γ (numerical; heuristic random-walk explanation), small for current hardware.
5. **Structure matters at short depth (R4, R7)**, so the most vulnerable layer has to be computed per circuit; `qguard`
   does it and recommends checks with their shot cost.

## 2. Related Work
*Hardware Trojans and gate insertion.* Roy et al. (2402.01552) insert single-gate Trojans at different positions and
measure their effect experimentally; Quantum Trojan Insertion (2502.08880) hides gates in idle slots; Upadhyay and Ghosh
(2209.11872, 2305.01826) show measurement-stage tampering hidden within normal error rates and propose adaptive shot
allocation. These works show feasibility; they do not bound the damage that remains undetected by a given test set.

*Detection with measurement statistics.* QML-PipeGuard (2605.25066) detects channel substitution with local and
correlation tests and notes that substitutions changing only correlations are invisible to local tests. Its Theorem 5.1
bounds the deviation on the tests themselves; it does not compute the worst-case shift of an unchecked target observable,
nor its dependence on depth or noise type, and it lists entangling and non-unitary substitutions as open.
Fernández-Barrios et al. (2609.17150) define "integrity blind regions" set-theoretically, without hardware noise. In
entanglement swapping, 2611.26436 shows that a relay that calibrates the noise level can hide a deviation inside it, so
the noise floor must come from outside the data (abstract only).

*Verification and mitigation.* Cryptographic verification of observable estimation (2510.08548), anti-forging (2005.01510),
accreditation against adversarial noise (Jackson, 2409.03995) and verifiable blind probabilistic error cancellation
(Yang, Kashefi, Ollivier, 2607.25704) give strong guarantees with special protocols; according to their abstracts they do
not compute the maximum undetectable damage of light-weight checks nor its dependence on layer or noise type. Our
Corollary (R9) gives a simple quantitative reason why mitigation without such protocols weakens detection.
SDP-based state verification with noisy measurements (2406.01470) provides the convex tools; shot cost of program tests
is studied in 2510.22418.

*Noise-induced shallowness.* Mele et al. (2403.13927) show that, on average over 2-design circuits and for any
non-unitary local noise, expectation values depend only on the last O(log n) layers, in contrast to unital noise
without such structure. Our results are worst-case per circuit and per attack, include the user's checks as constraints,
and quantify the residual (√γ). The global depolarizing approximation (2601.16317) suggests why local depolarizing noise
behaves almost like global noise in full-register Haar circuits (R7, conjecture H13).

We are not aware of work that computes the magnitude of the undetectable change as a function of the attacked layer,
noise type and depth (searches documented in `investigacion/BIBLIOGRAFIA.md`; not a systematic review).

## 3. Model
*Circuit.* n qubits start in |0…0⟩. Each of L layers applies a gate U_l followed by a noise channel N. Gates: either a
Haar-random unitary on the full register ("Haar"), or a brickwork layer of Haar-random 1- and 2-qubit gates between
neighbours ("brickwork"). Noise per layer and qubit: global or local depolarizing (p); amplitude damping (γ); or a
realistic model "t1t2": amplitude damping γ, pure dephasing such that coherences decay as exp(−t/T2) for a given
T2/T1, and a local depolarizing gate error p_dep. IBM Heron medians give T1 ≈ 160–250 µs, T2 ≈ 130–250 µs, 2-qubit gates
≈ 70–90 ns and gate error ≈ 0.2%, i.e. γ ≈ 4·10⁻⁴, T2/T1 ≈ 0.6–1.1, p_dep ≈ 5γ per layer (values to be checked against a
specific calibration before submission). Target O: Z^{⊗n}; tests: the 3n single-qubit Paulis, optionally plus the
weight-2 correlations measurable in the same three settings ("free correlations").

*Attack.* The attacker applies a channel A right after the gate of layer k. With ρ_k the state at that point and
Φ_k the rest of the circuit, the change of an observable X is Tr[Φ_k†(X)(A(ρ_k) − ρ_k)]. Then

D(k) = max_A |Tr[O_k(A(ρ_k) − ρ_k)]| subject to |Tr[M_{i,k}(A(ρ_k) − ρ_k)]| ≤ δ for all i, with X_k = Φ_k†(X).

Attacker classes: *unitary* (a fixed gate), *mixed-unitary* (a gate drawn at random for each shot; by Uhlmann's theorem
the reachable states are exactly those majorized by ρ_k, giving an exact SDP with Ky Fan constraints) and *general
channel* (any CPTP map with ancillas; SDP upper bound). At k = 1 the state is pure and the general channel is no stronger
than the mixed-unitary one (R2, proved).

*Numerics.* cvxpy with CLARABEL, falling back to SCS (eps 10⁻⁹) when CLARABEL fails or reports low accuracy; every reported
value was checked against the closed-form test-free bound of Lemma 2 (no violation in any experiment). Unitary attacker:
two independent local optimisers (SLSQP; penalty + L-BFGS-B), 10–25 restarts. δ = 0.02 throughout.

## 4. Results
### 4.1 The attacker and the practical regime
**R6 (numerically checked).** Over 27 cases (2 qubits, three noises, k ∈ {1, 5, 10}) D_unitary/D_mixed ∈ [0.77, 1.00],
mean 0.955–0.999; the two optimisers agree in every case; the gap is largest for pure attacked states and vanishes at
k = L (9/9). We therefore use the mixed-unitary value, exact and realistic, as the risk measure.

**R13 — Checks decide (numerically checked).** n = 3, brickwork, L ∈ {10, 50, 200}, 5 circuits, Heron-like noise
(γ = 4·10⁻⁴, T2/T1 = 0.7, p_dep = 0.002), compared with an equivalent local depolarizing noise and no noise. With local
checks the damage on ⟨ZZZ⟩ (mean over 5 circuits, first, middle and last layer) is 0.92–0.94 (L = 10), 0.76–0.80 (L = 50) and 0.33–0.36 (L = 200); it varies by at most 12%
across layers and by 2–5% between the realistic and the depolarizing noise. Adding the free correlations reduces the
worst case by 41–55% under Heron-like noise and by 41–62% over all three settings (no extra shots). 270 SDPs, no violation of Lemma 2; adding checks never increased the damage.
*[Figure 1: `experimentos/013_regimen_practico/figura_r13.png`.]*

**R5 — Defence across noise models (numerically checked).** Without noise, local checks leave an undetectable shift of
≈0.85 on Z₁Z₂ (2 qubits). Over 9 configurations (2–3 qubits, three noises, Haar layers) the free correlations reduce
max_k D(k) by 19–51%; the best single extra test by 14–43%, the worst by ≈0%, and the best test depends on the circuit.
Commuting tests reinforce each other (XX alone 0–3%, XX + YY 21–51%; conjecture H11). The `qguard` recommender
("free correlations + one recommended test") cuts the worst case by 51.5% on average on 18 two-qubit circuits, versus
8.6% for a random extra test at the same shot cost.

### 4.2 Unital noise: the damage vanishes, but this is not protection
**Lemma 1 (R1; proved, numerically checked).** Under global depolarizing noise, for mixed-unitary (resp. unitary)
attackers, D(k) = (1−p)^L D₀(δ/(1−p)^L) for every k, with D₀ the noiseless damage at the ideal output state. The noise
after the attack damps the damage by (1−p)^{L−k+1}, the noise before it mixes the attacked state by (1−p)^{k−1}, and the
two cancel exactly. Checked to 9·10⁻⁸ on 448 cases; local noise violates it by ≈0.2 (negative control).

**Lemma 3 (R8a; proved, numerically checked 90/90).** Under local (or global) depolarizing noise, for any gates and any
layer, with or without tests, D_mu(k) ≤ 2(1−p)^L ‖O − Tr(O)I/d‖₂ ‖ρ_1 − I/d‖₂. Proof: a mixed-unitary attack fixes I/d;
Cauchy–Schwarz; each noise layer contracts the traceless part by (1−p). The bound is loose (real damage 1–14% of it).

**Corollary (R9; proved for global noise, numerically checked 10/10).** If the user corrects the noise by rescaling
the estimate by (1−p)^{−L}, the damage on the corrected value is D₀(δ/(1−p)^L): non-decreasing in L and equal to the
test-free damage once δ/(1−p)^L exceeds the range of the tests (L ≈ 32–40 for n = 3, p = 0.1). Keeping the protection
requires shots ∝ (1−p)^{−2L}, the known exponential cost of mitigation seen as a loss of detection power. Without
mitigation the worst damage exceeds the honest |⟨ZZZ⟩| in 60/60 random circuits.

### 4.3 Non-unital noise: the end of the circuit stays attackable, by a √γ residual
**Lemma 2 (R3; proved).** Without tests, D_mu(k) = max(M_k − t_k, t_k − m_k) with t_k = Tr(O_kρ_k) and M_k, m_k the
von Neumann extremes over the unitary orbit of ρ_k; D_gen(k) = max(λ_max(O_k) − t_k, t_k − λ_min(O_k)). The spread of
O_k is non-decreasing in k for any noise; under unital noise the spectrum of ρ_{k+1} is majorized by that of ρ_k, which
fails under amplitude damping (57/190 steps). Also, D_mu(k) ≤ amp(O_k)·‖ρ_k − I/d‖₁ (180/180 checks).

**R8b, R10, R11 (numerically checked).** With amplitude damping the damage of a last-layer attack does not vanish with
depth (n = 3, L up to 24: 0.21–0.29, versus 0.005–0.010 for local depolarizing noise; damping larger in 20/20 paired cases
with L ≥ 16, Haar and brickwork). The same holds with realistic dephasing (T2/T1 = 0.2–2, plateau 0.13–0.25 up to L = 56)
and with a depolarizing gate error up to p_dep = 10γ (plateau lowered but not removed). Early attacks vanish quickly.
*[Figure 2: `experimentos/008_profundidad/figura_profundidad.png`.]*

**R12 — The residual scales as √γ (numerically checked).** For γ from 0.1 to 0.001 (L up to 10 000), the plateau scales
as γ^α with α = 0.45–0.52 (Haar and brickwork, with and without gate error) and equals ‖ρ_L − I/d‖₁ within 0.85–1.32.
A random-walk heuristic — order ≈γ injected per layer in random directions, relaxed at rate ≈(1 + p_dep/γ)γ — predicts
√(γ/(1 + p_dep/γ)); the measured ratio between p_dep = 5γ and 0 is 0.37–0.45 vs 0.41 predicted (conjecture H18, not
proved). Extrapolated to Heron (γ ≈ 4·10⁻⁴, p_dep ≈ 5γ) the residual is ≈0.006, below δ: in absolute terms the effect is
small on current hardware, although it equals the whole remaining signal (20/20 cases).

### 4.4 At short depth the most vulnerable layer depends on the circuit
**R4, R7 (numerically checked).** With full-register Haar layers and L = 8, D(L)/D(1) is larger under amplitude damping
than under local depolarizing noise (11/12 paired cases, n = 2–4). With brickwork circuits this no longer holds (6/15;
n = 4: 2.38 local vs 2.21 damping), and the most vulnerable layer under local noise moves from intermediate to last.
Global noise stays exactly flat (Lemma 1). Conjecture H13: full-register Haar layers scramble like a 2-design and make
local noise act as global noise. Hence the dangerous layer must be computed per circuit.

### 4.5 Tool
`qguard` (Python, 33 tests, CLI `python -m qguard`) computes D(k) per layer for a given circuit (unitaries in JSON),
noise model (including t1t2 with T2/T1 and gate error) and test set; uses Lemma 1 for global noise (35–75× faster);
gives the Lemma 2 and Lemma 3 bounds instantly; warns according to the noise type; and recommends checks with their shot
cost. It contains no attack beyond the worst case inside the optimisation.

## 5. Discussion
For a user of current hardware the main message is defensive: light-weight single-qubit checks let a provider shift a
correlation by about half of its range, wherever it acts and whatever the noise, and the cheapest fix is to also compute
the correlations already available from the same measurement settings, which removes about half of the worst case at no
cost (41–55% under Heron-like noise); choosing one more check per circuit, as `qguard` does, removes more. Noise is not a defence: under depolarizing noise
the damage shrinks only together with the useful signal, and correcting the signal by rescaling makes the checks
proportionally weaker (R9). Non-unital noise changes the structure — the end of a deep circuit always keeps some
manipulable order, of size √γ — but with present relaxation rates this residual is below typical tolerances. The convex
mixed-unitary value is the right risk number: exact, cheap, realistic (a random gate per shot) and nearly attained by a
single fixed gate.

## 6. Limitations
- Small systems (2–4 qubits): the SDP grows as 4ⁿ; beyond ~5 qubits a different formulation is needed.
- Random circuits (Haar and brickwork); no specific algorithm (QAOA, VQE), where the honest signal is not ≈0.
- Noise without spatial correlations or drift; Heron parameters taken from search results, to be verified.
- The unitary-attacker values are lower bounds; Lemma 3 is loose; the √γ law (R12) is numerical with a heuristic
  explanation; the non-unital plateau (H14) is not proved.
- The user is assumed to know the honest values of the tests (a trusted reference; the "circularity" noted by PipeGuard).
- Literature searches are documented but not systematic; related abstracts (2607.25704, 2409.03995, 2611.26436) were read
  only as abstracts.
- No hardware validation.

## Figures (planned)
1. R13: damage with local vs local + free checks, three noise settings, L = 10/50/200
   (`experimentos/013_regimen_practico/figura_r13.png`).
2. Depth: D(1) and D(L) vs L for local depolarizing and amplitude damping, Haar and brickwork
   (`experimentos/008_profundidad/figura_profundidad.png`).
3. √γ scaling of the residual (to be drawn from `experimentos/012_escala_gamma/resumen.json`).
4. R9: corrected damage vs L for fixed ideal states (to be drawn from `experimentos/009_dano_relativo/corolario.json`).
