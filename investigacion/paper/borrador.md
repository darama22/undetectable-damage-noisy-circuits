# How much can light-weight checks miss? Maximum undetectable damage in noisy quantum circuits

*Draft v4 (iteration 30, 2026-12-03). Author: Daniel Ramírez Atienza.*
*v1 (iterations 10–19), v2 (20–25) and v3 (26–29) are kept in `borrador_v1_it10-19.md`, `borrador_v2_it20-25.md` and
`borrador_v3_it26-29.md`. Proofs are in Appendix A. Status labels: **proved**, **numerically checked**,
**conjecture**. R-numbers refer to `investigacion/RESULTADOS.md`; data in `investigacion/experimentos/`.*

## Abstract
A user who runs a circuit on an untrusted quantum cloud provider can usually afford only light-weight checks: a few
expectation values compared with reference values within a tolerance δ set by the shot budget. We quantify how far a
provider can shift the observable the user actually cares about while passing those checks, the *maximum undetectable
damage* D(k) of a manipulation inserted at layer k. For an attacker that draws a gate at random in every shot
(mixed-unitary) D(k) is an exact semidefinite program, and a single fixed gate already achieves 77–100% of it.
With single-qubit checks the damage is large: about half the range of a three-qubit correlation in random circuits, and
enough to turn the best QAOA cut into the worst one. With the noise of a current superconducting processor and practical
depths, the attacked layer and the noise type matter little; what decides the damage is which checks are made, and how
much they help depends on the honest state. Correlations that come for free from the same measurement settings remove
41–55% of the worst case in random circuits at moderate total noise (but only 4% once a 200-layer circuit is almost fully
mixed), 91–94% for QAOA on a triangle, where we prove that the free XX and YY checks
bound each ZZ term through the identity XX + YY + ZZ = 2·SWAP − I, and nothing for QAOA on a 4-cycle, whose optimal
state is a cat state: two X gates turn the best cut into the worst one without changing any correlation measurable in
those settings. We then study how noise shapes D(k). Under depolarizing noise the damage vanishes as (1−p)^L at every
layer (Lemmas 1 and 3), but if the user rescales the estimate to correct the noise, the damage on the corrected value grows
with depth. Under non-unital noise the damage of a last-layer attack saturates at a level that scales as √γ with the
relaxation per layer, small for current hardware. We release `qguard`, a Python tool that computes these quantities for a
given circuit at three costs (an instant bound, a search over Pauli attacks, and the exact SDP), also on the
noise-corrected value, and recommends checks.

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
   by the layer or the noise type; in random circuits free correlation checks remove 41–55% of the worst case at zero
   shot cost (49–62% in the noiseless reference) while the total noise is moderate; the advantage fades when the circuit
   is almost fully mixed.
3. **The defence depends on the honest state (R14–R16, Lemma 4).** For QAOA the same free checks remove 0–96% of the
   worst case depending on the graph: almost all of it when the honest state is symmetric in each pair (Lemma 4, proved),
   none of it for the cat state of the 4-cycle, where a two-gate attack flips the answer. A search over Pauli attacks
   finds such failures without an SDP and suggests the checks that close them.
4. **Unital noise (Lemmas 1, 3; R9).** Depolarizing noise makes D(k) vanish as (1−p)^L at every layer, but with
   mitigation by rescaling, depth helps the attacker: the corrected damage is non-decreasing in L (proved for global
   noise).
5. **Non-unital noise (R8, R10–R12; Lemma 2).** The last layers stay attackable at any depth, with a residual damage that
   scales as √γ (numerical; heuristic random-walk explanation), small for current hardware.
6. **Structure matters at short depth (R4, R7)**, so the most vulnerable layer has to be computed per circuit; `qguard`
   does it and recommends checks with their shot cost.

## 2. Related Work
*Hardware Trojans and gate insertion.* Roy et al. (2402.01552) insert single-gate Trojans at different positions and
measure their effect experimentally; Quantum Trojan Insertion (2502.08880) hides gates in idle slots; Upadhyay and Ghosh
(2209.11872, 2305.01826) show measurement-stage tampering hidden within normal error rates and propose adaptive shot
allocation; QubitHammer (2504.07875) perturbs qubits remotely with pulses and affects a 4-qubit QAOA run with only
four pulses. These works show feasibility; they do not bound the damage that remains undetected by a given test set.

*Detection with measurement statistics.* QML-PipeGuard (2605.25066) detects channel substitution with local and
correlation tests and notes that substitutions changing only correlations are invisible to local tests. Its Theorem 5.1
bounds the deviation on the tests themselves; it does not compute the worst-case shift of an unchecked target observable,
nor its dependence on depth or noise type, and it lists entangling and non-unitary substitutions as open.
Fernández-Barrios et al. (2609.17150) define "integrity blind regions" set-theoretically, without hardware noise. In
entanglement swapping, 2611.26436 shows that a relay that calibrates the noise level can hide a deviation inside it, so
the noise floor must come from outside the data (abstract only). Trinetra.Q (2611.05722) builds statistical detectors
for attacks on the error-correction layer and the classical control stack, evaluated on IBM Heron devices (abstract
only); it detects deviations from an honest baseline but does not bound what passes undetected.

*Verification and mitigation.* Cryptographic verification of observable estimation (2510.08548), anti-forging (2005.01510),
accreditation of noisy outputs with trap circuits (Ferracin, Kapourniotis, Datta, 1811.09709) and against
adversarial noise (Jackson, 2409.03995) and verifiable blind probabilistic error cancellation
(Yang, Kashefi, Ollivier, 2607.25704) give strong guarantees with special protocols; according to their abstracts they do
not compute the maximum undetectable damage of light-weight checks nor its dependence on layer or noise type. Our
Corollary (R9) gives a simple quantitative reason why mitigation without such protocols weakens detection. Empirically,
Zhang et al. (2609.38713) find that zero-noise extrapolation can be worse than no mitigation under miscalibration, and
that perturbing provider-reported calibration data inflates the error of a learned corrector while evading its
disagreement monitor; QNBAD (NDSS 2026) plants backdoors that ZNE's noise scaling activates. These are attacks or failure
studies, not bounds on what a set of checks lets through. Delegated computation robust to server-side noise is studied in
2511.22844 (abstract only).
Weber et al. (2110.09793) bound the expectation value of an observable on an ideal state from an approximate state of
known fidelity with an SDP that has a closed-form solution; the convex tool is close to ours, but there is no adversary,
no test set with tolerance, and no dependence on layer or noise. SDP-based state verification with noisy measurements
(2406.01470) provides further convex tools; shot cost of program tests
is studied in 2510.22418.

*Marginals and cat states.* Generalized GHZ states (and their local-unitary equivalents) are the only n-qubit pure
states not determined by their (n−1)-qubit marginals (Walck and Lyons, 0707.4428, 0808.0859), whereas W states are fixed
by their two-qubit marginals (0809.4394); states close to GHZ can be certified with two full-weight measurement settings
(Tóth and Gühne, quant-ph/0405165, quant-ph/0409132). Our cat-state failure (R15) belongs to this picture, with a nuance:
the attack works because the few-body correlations it changes are exactly the target terms, and whether this happens
depends on the graph (it does not for the 6-cycle, R16).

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
specific calibration before submission). Targets: Z^{⊗n} for random circuits and the MaxCut cost C = Σ_edges Z_iZ_j for
QAOA (layers: H^{⊗n}, one RZZ layer per edge and an RX mixer per round, optimal noiseless angles). Tests: the 3n
single-qubit Paulis, optionally plus the weight-2 correlations measurable in the same all-X, all-Y and all-Z settings
("free correlations"), excluding the target's own terms.

*Attack.* The attacker applies a channel A right after the gate of layer k. With ρ_k the state at that point and
Φ_k the rest of the circuit, the change of an observable X is Tr[Φ_k†(X)(A(ρ_k) − ρ_k)]. Then

D(k) = max_A |Tr[O_k(A(ρ_k) − ρ_k)]| subject to |Tr[M_{i,k}(A(ρ_k) − ρ_k)]| ≤ δ for all i, with X_k = Φ_k†(X).

Attacker classes: *unitary* (a fixed gate), *mixed-unitary* (a gate drawn at random for each shot; by Uhlmann's theorem
the reachable states are exactly those majorized by ρ_k, giving an exact SDP with Ky Fan constraints) and *general
channel* (any CPTP map with ancillas; SDP upper bound). At k = 1 the state is pure and the general channel is no stronger
than the mixed-unitary one (R2, proved).

*Numerics.* cvxpy with CLARABEL, falling back to SCS when CLARABEL fails or reports low accuracy (since iteration 23 a
fast SCS run at eps 10⁻⁷ is accepted if it agrees with CLARABEL within 10⁻⁵, otherwise SCS at eps 10⁻⁹); every reported
value was checked against the closed-form test-free bound of Lemma 2 (no violation in any experiment). For 4 qubits and
mixed attacked states the mixed-unitary SDP is slow, so we report the general-channel value there (an upper bound; gap
0.006 in the one case we could compute). Unitary attacker:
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
With the sourced Heron parameters (T1 = 160 µs, T2/T1 = 0.81; Section 4.4) and a 68 ns layer with p_dep = 0.0023 the
picture is the same (reduction 38–55%, layer ≤ 13%). With a 136 ns layer and the median ibm_torino two-qubit error
(p_dep = 0.0051), the reduction drops to 51%, 36% and 4% for L = 10, 50, 200 and the layer matters up to 18%: once the
circuit is almost fully mixed the weight-2 checks lose their power, as with mitigation under local noise (R17), although the
raw damage is then small (0.09). R13 therefore holds at moderate total noise (p_dep·L ≲ 0.25), not in general. 180 SDPs,
no violation of Lemma 2. **R18 (numerically checked).** Sweeping L = 10–300 on the same circuits with the noisier
parameters, the reduction stays at 41–51% up to p_dep·L ≈ 0.4, drops to 28% at p_dep·L ≈ 0.5, when 25% of the signal
is left, and to ≈0 for p_dep·L ≥ 1; meanwhile the damage on the rescaled value grows (0.40 → 1.04 → 1.70 with free checks
at L = 10, 100, 150; indicative only, since with non-unital noise rescaling is not a valid correction: it adds a
bias, and in one 300-layer circuit the honest signal even changed sign). The cheap defence is lost while there is still
signal worth correcting. 240 SDPs.
*[Figure 1: `experimentos/013_regimen_practico/figura_r13.png`.]*

**R5 — Defence across noise models (numerically checked).** Without noise, local checks leave an undetectable shift of
≈0.85 on Z₁Z₂ (2 qubits). Over 9 configurations (2–3 qubits, three noises, Haar layers) the free correlations reduce
max_k D(k) by 19–51%; the best single extra test by 14–43%, the worst by ≈0%, and the best test depends on the circuit.
Commuting tests reinforce each other (XX alone 0–3%, XX + YY 21–51%; conjecture H11). The `qguard` recommender
("free correlations + one recommended test") cuts the worst case by 51.5% on average on 18 two-qubit circuits, versus
8.6% for a random extra test at the same shot cost.

### 4.2 The defence depends on the honest state: QAOA
**R14 (numerically checked) and Lemma 4 (proved).** QAOA MaxCut on a triangle (3 qubits, p = 1–3, L = 5–13, optimal
⟨C⟩ = −1 of a range [−1, 3]), attacks at every layer, 552 SDPs. With local checks only, the damage on C is 2.92–3.00
under Heron-like noise (3.06 without noise): the provider can move the best cut to almost no cut. Adding the free XX and
YY correlations brings it to 0.17–0.28 (−91–94%; −96% without noise, −64–83% with ten times the Heron noise), versus
−8–61% for the same defence on five random circuits of the same depth. The reason is an operator inequality.
*Lemma 4.* For any two qubits, s_X XX + s_Y YY + s_Z ZZ ≤ I whenever s_X s_Y s_Z = +1 (it is 2·SWAP − I up to a local
Pauli change of basis). Hence, if the checks fix ⟨XX⟩ and ⟨YY⟩ of a pair within δ around honest values b and c',
every final state satisfies |b − c'| − 1 − 2δ ≤ ⟨ZZ⟩ ≤ 1 − |b + c'| + 2δ, for any attacker and any layer. The optimal
triangle state is the uniform superposition of the six cuts, with XX = YY = 2/3 and SWAP = 1 on every pair, so each ZZ
can rise by at most 2δ: D ≤ 6δ = 0.12, and the SDP gives 0.120. Under noise the bound loosens (0.20–0.32 vs 0.17–0.28
measured; 0/81 violations). On random circuits the bound is loose (real damage 18–81% of it, median 46%).

**R15 — a cat state defeats the free checks (numerically checked).** QAOA MaxCut with 4 qubits on a 4-cycle, a 4-path
and a 4-cycle with one diagonal (p = 1, 2; 72 SDPs). In five of six cases the free checks remove 61–89% of the worst case,
and the reduction grows with the mean honest ⟨SWAP⟩ over the edges (correlation 0.87–0.88 over 6 points; 0.65–0.74 without
the next case). On the 4-cycle with p = 2, QAOA reaches the exact optimum (|0101⟩ + |1010⟩)/√2, with ⟨SWAP⟩ = 0 on the
edges, and the free checks remove 0–1%: applying X to qubits 1 and 3 at the end gives (|0000⟩ + |1111⟩)/√2, the worst
cut (C goes from −4 to +4, the full range), and none of the 41 Pauli correlations of any weight measurable in the all-X,
all-Y and all-Z settings changes (≤ 2·10⁻⁸). This is consistent with cat states hiding their information in many-body
correlations (Section 2), but it is not implied by that result alone (see R16).

**R16 — searching Pauli attacks (numerically checked).** Trying all 4ⁿ − 1 Pauli strings as an attack after the last gate
costs no SDP. The best Pauli attack that passes the checks gives 98–100% of the SDP damage for the 4-cycle cat state and
finds nothing in the other 21 cases of R13–R15 (so it is a detector of a specific failure, not a general lower bound).
Adding the check that best reveals the best attack, one at a time, needs two new checks (one is not enough: another Pauli
attack gives the same flip) and lowers the SDP damage from 8.00 to 0.24 without noise and from 7.65 to at most 0.83 with
Heron-like noise. The optimal states of the 5- and 6-cycles (the uniform superposition of optimal cuts; a cat state for the 6-cycle)
are not vulnerable: for the 6-cycle the flip changes ZZ between
qubits at distance 3, which is a free check; on the 4-cycle the non-edge pairs are at even distance.
*[Figure 5(a): `experimentos/016_mitigacion_qaoa/figura5.png`.]*

### 4.3 Unital noise: the damage vanishes, but this is not protection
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
requires shots ∝ (1−p)^{−2L}, the known exponential cost of mitigation seen as a loss of detection power.
*[Figure 4: `experimentos/009_dano_relativo/figura4.png`.]* Without
mitigation the worst damage exceeds the honest |⟨ZZZ⟩| in 60/60 random circuits.

**R17 — mitigation with a large signal and with local noise (numerically checked).** For five QAOA states (optimal
p = 1 states of four graphs and the 4-cycle cat state), L layers of global or local depolarizing noise after the attack
(p = 0.01), and a user who divides each Pauli by its known decay factor while comparing raw checks within δ, the damage on
the corrected value is non-decreasing in L in 20/20 series. Under local noise weight-2 checks decay twice as fast as
single-qubit ones, so the advantage of the free correlations drops from 63–96% (L = 0) to 40–72% (L = 100) and 0%
(L = 200), against 43–74% at L = 200 under global noise. This extends the Corollary, proved for global noise only, to
local noise and large signals (without noise before the attack). *[Figure 5(b).]*

### 4.4 Non-unital noise: the end of the circuit stays attackable, by a √γ residual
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
proved). Computed directly with Heron parameters from sources (T1 = 160 µs, T2/T1 = 0.81 and median two-qubit error 0.51% for
ibm_torino [2407.17405, App. D]; a 68 ns CZ with error 0.23% in IBM's documentation example), with a layer of 68–136 ns
(γ = 4.3–8.5·10⁻⁴) and p_dep = 0.0023–0.0051, the residual is 0.004–0.012 (mean over 5 circuits; maximum 0.014), within
10% of the extrapolation and below δ: in absolute terms the effect is
small on current hardware, although it equals the whole remaining signal (20/20 cases).
*[Figure 3: `experimentos/012_escala_gamma/figura3.png`.]*

### 4.5 At short depth the most vulnerable layer depends on the circuit
**R4, R7 (numerically checked).** With full-register Haar layers and L = 8, D(L)/D(1) is larger under amplitude damping
than under local depolarizing noise (11/12 paired cases, n = 2–4). With brickwork circuits this no longer holds (6/15;
n = 4: 2.38 local vs 2.21 damping), and the most vulnerable layer under local noise moves from intermediate to last.
Global noise stays exactly flat (Lemma 1). Conjecture H13: full-register Haar layers scramble like a 2-design and make
local noise act as global noise. Hence the dangerous layer must be computed per circuit.

### 4.6 Tool
`qguard` (Python, 49 tests, CLI `python -m qguard`) computes D(k) per layer for a given circuit (unitaries in JSON),
target (a Pauli string or a sum of them), noise model (including t1t2 with T2/T1 and gate error) and test set, at three
costs: instant bounds (Lemmas 2, 3 and 4), a search over Pauli attacks with hardening by extra checks (4ⁿ evaluations, no
SDP; n = 6 in 5–39 s), and the exact SDP per layer (with the Lemma 1 shortcut for global noise, 35–75× faster), optionally on the value corrected by rescaling (Corollary, R17). It warns
according to the noise type and recommends checks with their shot cost. It contains no attack beyond the worst case
inside the optimisation and the Pauli strings used to test the checks.

## 5. Discussion
For a user of current hardware the main message is defensive, with a caveat. Light-weight single-qubit checks let a
provider move the answer a lot, wherever it acts and whatever the noise: half the range of a correlation in random
circuits, and from the best to the worst cut in QAOA. Computing the correlations already available from the same
measurement settings costs nothing and usually helps (41–55% in random circuits under Heron-like noise at moderate depth, 61–94% in most
QAOA instances), but how much it helps depends on the honest state, from almost everything for states symmetric in each
pair (Lemma 4) to nothing for a cat state, which a two-gate attack flips. So the protection of a given check set has to be
computed for each circuit; `qguard` does it cheaply first (Lemma 4, Pauli attacks) and exactly when needed (SDP).
Noise is not a defence: under depolarizing noise the damage shrinks only together with the useful signal, and correcting
the signal by rescaling makes the checks proportionally weaker (R9). Non-unital noise changes the structure — the end of a
deep circuit always keeps some manipulable order, of size √γ — but with present relaxation rates this residual is below
typical tolerances. The convex mixed-unitary value is the right risk number: exact, realistic (a random gate per shot) and
nearly attained by a single fixed gate; in the cat-state case a fixed two-qubit Pauli gate attains it exactly.

## 6. Limitations
- Small systems (2–4 qubits for the SDP; up to 6 for the Pauli search): the SDP grows as 4ⁿ and, with 4 qubits and
  mixed states, the mixed-unitary SDP is already slow, so some values are general-channel upper bounds.
- Random circuits and QAOA MaxCut on four small graphs with p ≤ 3 and idealised RZZ layers; the state dependence (R15) is
  shown on examples, not as a law; no VQE.
- Noise without spatial correlations or drift. Heron parameters come from one device (ibm_torino, 2407.17405) and one
  documentation example (68 ns CZ); the layer duration (68–136 ns) is an assumption, and the ibm_torino figures were read
  from the HTML version through an extraction tool, not checked against the PDF figure.
- The unitary-attacker values are lower bounds; Lemma 3 is loose; the √γ law (R12) is numerical with a heuristic
  explanation; the non-unital plateau (H14) is not proved.
- The user is assumed to know the honest values of the tests (a trusted reference; the "circularity" noted by PipeGuard).
- Literature searches are documented but not systematic; related works (2607.25704, 2409.03995, 2611.26436, 2110.09793,
  0707.4428, 0808.0859) were read only as abstracts.
- Under strong noise the general-channel SDP can be a very loose upper bound of the mixed-unitary value (QAOA triangle,
  p = 2, ten times the Heron noise, last layer: 1.12 vs 0.38); the 4-qubit mixed-state values reported with the general
  channel are therefore upper bounds whose gap was measured only once under Heron-like noise (0.006).
- No hardware validation.

## Appendix A. Proofs

Notation. n qubits, d = 2ⁿ, pure initial state, L layers; layer l applies a unitary U_l and then a noise channel N. The
attacker acts with a channel 𝒜 right after U_k and before the noise of layer k. ρ_k is the state right before the attack,
O_k = Φ_k†(O) the target seen from layer k (rest of the circuit in the Heisenberg picture), t_k = Tr(O_kρ_k) its honest
value. The user accepts if |Δ⟨M_i⟩| ≤ δ for every check M_i. λ↓, λ↑ denote eigenvalues in decreasing / increasing order
and amp(A) = λ_max(A) − λ_min(A). Longer versions, in Spanish, are in `investigacion/demostraciones/`.

**A.1 Lemma 1 (global depolarizing noise).** Let N(A) = ηA + (1 − η)Tr(A)I/d, η = 1 − p. Let ψ_L be the ideal noiseless
output and D₀(ε) = max_τ |Tr(O(τ − ψ_L))| s.t. |Tr(M_i(τ − ψ_L))| ≤ ε ∀i, over all states τ (D₀ᵖᵘʳᵉ: pure τ only).
Then for every k, D_mu(k) = η^L D₀(δ/η^L) and D_u(k) = η^L D₀ᵖᵘʳᵉ(δ/η^L).

*Proof.* (F1) N(UAU†) = U N(A) U† for every unitary U, since Tr and I are unitarily invariant. (F2) By induction,
N^m(A) = η^m A + (1 − η^m)Tr(A) I/d. Moving every N to the left with F1, ρ_k = a ψ_k + (1 − a) I/d with a = η^{k−1} and
ψ_k = V_kρ₀V_k†, V_k = U_k⋯U_1. Likewise the rest of the circuit is R_k(σ) = b WσW† + (1 − b)Tr(σ)I/d with
W = U_L⋯U_{k+1} and b = η^{L−k+1}, so for any observable A and unit-trace σ, ρ:
Tr(A R_k(σ)) − Tr(A R_k(ρ)) = b Tr(A W(σ − ρ)W†). A mixed-unitary attack gives σ = Σ_j q_j V_jρ_kV_j† = aτ + (1 − a)I/d
with τ = Σ_j q_j V_jψ_kV_j†, and τ ranges over all states (take the spectral decomposition τ = Σ_j λ_j|φ_j⟩⟨φ_j|,
q_j = λ_j and unitaries with V_j|ψ_k⟩ = |φ_j⟩); a unitary attack gives exactly the pure τ. In both cases σ − ρ_k = a(τ − ψ_k),
so every expectation changes by ab Tr(A(τ′ − ψ_L)) with ab = η^L and τ′ = WτW†, a bijection of the (pure) states. Dividing
the constraints by η^L gives the claim, which does not contain k. ∎

*Remark (R2).* At k = 1 the state ρ_1 is pure for any noise model, and from a pure state a mixed-unitary attacker reaches
every state (same construction), so D_gen(1) = D_mu(1). The lemma fails for the general channel at k > 1 (σ − ρ_k need not
be a multiple of a) and for local or non-unital noise, which do not commute with entangling gates.

**A.2 Corollary (mitigation by rescaling).** With global noise, O and M_i traceless, and the user estimating
⟨O⟩_ideal ≈ ⟨O⟩_noisy/η^L, the damage on the corrected value is D_corr = D(k)/η^L = D₀(δ/η^L); it is non-decreasing in L,
and equals the test-free damage once δ/η^L ≥ max_i amp(M_i).

*Proof.* The first claim is Lemma 1 divided by η^L. D₀(ε) is a maximum over a feasible set that grows with ε, and δ/η^L
grows with L. Finally |Tr(M_i(τ − ψ_L))| ≤ amp(M_i), so beyond that tolerance no constraint is active. ∎

**A.3 Lemma 2 (damage without checks; any noise).** (i) Let M_k = Σ_i λ↓_i(ρ_k)λ↓_i(O_k) and m_k = Σ_i λ↓_i(ρ_k)λ↑_i(O_k).
Without checks, D_mu(k) = max(M_k − t_k, t_k − m_k) and D_gen(k) = max(λ_max(O_k) − t_k, t_k − λ_min(O_k)) ≤ amp(O_k); with
any checks these are upper bounds. (ii) amp(O_k) ≤ amp(O_{k+1}). (iii) If N is unital, λ(ρ_{k+1}) ≺ λ(ρ_k).

*Proof.* (i) The mixed-unitary reachable set is the convex hull of the unitary orbit of ρ_k, and the linear function
Tr(O_kσ) attains its extremes on the orbit. By von Neumann's trace inequality Tr(O_kVρ_kV†) ≤ M_k, with equality when V maps
the ordered eigenvectors of ρ_k onto those of O_k; the minimum m_k is analogous. Since t_k lies in [m_k, M_k], the largest
deviation is the stated one. A general channel reaches every state, so the range is [λ_min(O_k), λ_max(O_k)]. Checks only
shrink the feasible set. (ii) O_k = N†(U_{k+1}†O_{k+1}U_{k+1}); conjugation keeps the spectrum, and N† is positive and
unital (N is CP and trace-preserving), so λ_min I ≤ A ≤ λ_max I implies the same for N†(A). (iii) Write N(A) = Σ_i K_iAK_i†
with Σ K_i†K_i = Σ K_iK_i† = I. In the eigenbases {e_l} of ρ and {f_j} of N(ρ), μ_j = Σ_l D_{jl}λ_l with
D_{jl} = Σ_i |⟨f_j|K_i|e_l⟩|², a doubly stochastic matrix, so μ ≺ λ (Hardy–Littlewood–Pólya); conjugation by U_{k+1}
does not change eigenvalues. ∎

**A.4 Lemma 3 (depolarizing noise switches off the damage).** For local (or global) depolarizing noise of parameter p,
any gates, any layer k, with or without checks: D_mu(k) ≤ 2(1 − p)^L ‖O − Tr(O)I/d‖₂ ‖ρ_1 − I/d‖₂.

*Proof.* A mixed-unitary 𝒜 fixes I/d, so 𝒜(ρ_k) − ρ_k = (𝒜 − id)(X_k) with X_k = ρ_k − I/d traceless, and
‖(𝒜 − id)(X_k)‖₂ ≤ 2‖X_k‖₂ because 𝒜 is a mixture of unitary conjugations. As this difference is traceless,
|Δ⟨O⟩| = |Tr((O_k − Tr(O_k)I/d)(𝒜 − id)(X_k))| ≤ 2‖O_k − Tr(O_k)I/d‖₂ ‖ρ_k − I/d‖₂ (Cauchy–Schwarz). In the Pauli basis a
layer of local depolarizing noise multiplies each weight-w string by (1 − p)^w ≤ 1 − p for w ≥ 1 (global noise: every
traceless part by 1 − p), the channel is self-adjoint, and gates preserve ‖·‖₂ and tracelessness. There are k − 1 noise
layers before the attack (acting on ρ) and L − k + 1 after it (acting on O in the Heisenberg picture): the product is
(1 − p)^L, independent of k. Checks can only lower the maximum. ∎

**A.5 Lemma 4 (SWAP identity).** For two qubits, s_X XX + s_Y YY + s_Z ZZ ≤ I if s_Xs_Ys_Z = +1 (and the largest
eigenvalue is 3 otherwise). Consequently, if the checks fix ⟨XX⟩ and ⟨YY⟩ within δ around honest values b and c′, every
final state satisfies |b − c′| − 1 − 2δ ≤ ⟨ZZ⟩ ≤ 1 − |b + c′| + 2δ; with s = (+, +, +), ⟨ZZ⟩_σ − ⟨ZZ⟩_h ≤ 2(1 − ⟨SWAP⟩_h) + 2δ.

*Proof.* XX + YY + ZZ = 2·SWAP − I and SWAP has eigenvalues ±1, so XX + YY + ZZ ≤ I. Conjugating by a Pauli on one
qubit flips the signs of exactly two of the three terms, which gives the four patterns with s_Xs_Ys_Z = +1. For the upper
bound take s_Z = +1, s_X = s_Y = s ∈ {±1}: ⟨ZZ⟩ ≤ 1 − s(⟨XX⟩ + ⟨YY⟩), hence ⟨ZZ⟩ ≤ 1 − |⟨XX⟩ + ⟨YY⟩| ≤ 1 − |b + c′| + 2δ. For
the lower bound take s_Z = −1, s_Y = −s_X: ⟨ZZ⟩ ≥ |⟨XX⟩ − ⟨YY⟩| − 1 ≥ |b − c′| − 1 − 2δ. The last form follows from
⟨XX⟩_σ ≥ b − δ, ⟨YY⟩_σ ≥ c′ − δ and ⟨XX⟩_h + ⟨YY⟩_h + ⟨ZZ⟩_h = 2⟨SWAP⟩_h − 1. The inequality only involves the final
state, so it holds for any attacker and any layer; tensoring with the identity extends it to n qubits. ∎ (Numerical check:
the eight sign patterns give largest eigenvalue 1 or 3 as stated; 0 violations of the two-sided bound on 20 000 random
two-qubit states.)

## Figures
1. R13: damage with local vs local + free checks, three noise settings, L = 10/50/200
   (`experimentos/013_regimen_practico/figura_r13.png`).
2. Depth: D(1) and D(L) vs L for local depolarizing and amplitude damping, Haar and brickwork
   (`experimentos/008_profundidad/figura_profundidad.png`).
3. √γ scaling of the residual: last-layer plateau vs γ, Haar and brickwork, with and without gate error, Heron value
   extrapolated (`experimentos/012_escala_gamma/figura3.png`, drawn in it. 29).
4. Corollary (R9): damage on the corrected value vs L for ten fixed ideal states, with their test-free damage
   (`experimentos/009_dano_relativo/figura4.png`, drawn in it. 29).
5. (a) QAOA: free-check reduction vs mean honest ⟨SWAP⟩, marking the 4-cycle cat state; (b) advantage of the free
   checks on the corrected value vs L, global vs local noise (`experimentos/016_mitigacion_qaoa/figura5.png`, drawn).
