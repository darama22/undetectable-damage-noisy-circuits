# How Much Can Light-Weight Checks Miss? Maximum Undetectable Damage in Noisy Quantum Circuits

**Daniel Ramírez Atienza**  
daniramirezatienza@gmail.com

*Preprint, December 2026. Code and data: https://github.com/darama22/undetectable-damage-noisy-circuits.*

---

## Abstract

Users of untrusted quantum clouds can usually afford only light-weight checks: a few expectation values compared with
trusted reference values within a shot-limited tolerance. We ask how far a provider can
shift the observable the user cares about while passing every check, for a manipulation inserted at any layer of a noisy
circuit. For an attacker that applies a random gate in each shot, this maximum undetectable damage is an exact
semidefinite program; a single fixed gate reaches 77–100% of it. On small instances (2–4 qubits, IBM-Heron-like noise)
we find that single-qubit checks are weak: they let the provider turn the best QAOA cut into the worst. Correlations
that come for free from the same measurement settings remove 41–55% of the worst case in random circuits and 91–94% for
QAOA on a triangle, where we prove that the free XX and YY checks bound every ZZ term. This defence is not guaranteed: it
fades with total noise, and for the cat state that QAOA prepares on a 4-cycle, two X gates flip the best cut to the
worst without changing any correlation measurable in those settings. Nor does noise protect: if the user
corrects depolarizing noise by rescaling, the undetectable damage on the corrected value grows with depth (proved for
global noise). We release `qguard`, a Python tool that computes these quantities for a given circuit.

**Keywords:** quantum cloud security, untrusted provider, verification, noisy quantum circuits, semidefinite
programming, error mitigation, QAOA.

---

## 1. Introduction

Cloud access is today the main way to run quantum circuits, and the user cannot inspect what the provider executes. A
dishonest or compromised provider, or a compromised compiler stage, could insert operations into the circuit; such
insertions have been shown to be feasible and stealthy [1, 2]. Detection proposals compare measurement statistics against
expectations [3] or fingerprint the device [4]. Strong guarantees exist through cryptographic verification of delegated
computation and observable estimation [5, 6], now also combined with error mitigation [7], but they require special
protocols (traps, blindness) that most users do not run.

We study the intermediate, practical setting. The user keeps the circuit as it is and checks a few expectation values
M_i against trusted reference values, accepting the run if every check agrees within δ (δ ≈ z/√N for N shots per
measurement setting). The question is quantitative: **what is the largest change in the target observable O that passes
all checks, where in a noisy circuit should an attacker act, and which checks help most?**

**Contributions.**

1. **Formulation (Section 3).** D(k) as convex programs: an exact SDP for the mixed-unitary attacker (via
   majorization), an SDP upper bound for general channels, and non-convex lower bounds for a single gate. A per-shot
   random gate is trivial for a provider to implement, and a single fixed gate reaches 77–100% of it (Appendix C.1).
2. **Single-qubit checks are weak (Section 4.1).** With IBM-Heron-like noise and depths 10–200, the damage is decided by
   the checks rather than by the layer or the noise type, and single-qubit checks leave a large part of the range open.
3. **Free correlation checks, and their limits (Section 4.2, Lemma 4).** Correlations measurable in the same settings
   remove 41–55% of the worst case in random circuits and 91–94% for QAOA on a triangle, where Lemma 4 explains why. In
   random circuits the advantage fades when about a quarter of the signal is left.
4. **A cat-state counterexample (Section 4.3).** For the QAOA cat state of the 4-cycle, a two-gate attack flips the best
   cut to the worst and no free check moves. A search over Pauli attacks finds such failures without an SDP.
5. **Noise is not a protection (Section 4.4; Lemmas 1, 3; Corollary).** Depolarizing noise makes D(k) vanish as
   (1−p)^L at every layer, but with mitigation by rescaling the corrected damage is non-decreasing in L (proved for
   global noise; observed for local noise and QAOA).
6. **A tool (Section 5).** `qguard` computes all of the above for a user's circuit and recommends checks.

Further results (the non-unital √γ residual at the end of deep circuits, and which layer is most vulnerable at short
depth) are in Appendix C.

The rest of the paper is organised as follows. Section 2 reviews related work, Section 3 defines the model, Section 4
presents the main results, Section 5 describes the tool, and Sections 6–8 discuss practical consequences, limitations and
conclusions. Proofs are in Appendix A, a summary of the status of every result in Appendix B, and further results in
Appendix C.

## 2. Related Work

**Hardware Trojans and gate insertion.** Roy, Das and Ghosh [1] insert a single-qubit Trojan (an H or X gate) at
different positions of benchmark circuits without changing the depth, measure the degradation of the output and detect
it with a classifier. John, Golla and Wang [2] propose a Trojan that activates only under specific inputs. Upadhyay and
Ghosh [8, 9] model a provider that tampers with input parameters and measurement outcomes, and propose splitting shots or
iterations across providers with a run-adaptive heuristic. QubitHammer [10] changes the output distribution of a victim
circuit remotely with custom control pulses on IBM and Rigetti devices. These works show feasibility; they do not bound
the damage that remains undetected by a given test set.

**Detection with measurement statistics.** QML-PipeGuard [3] detects channel substitution with local and correlation
tests and notes that substitutions changing only correlations are invisible to local tests. Its Theorem 5.1 bounds the
deviation on the tests themselves; it does not compute the worst-case shift of an unchecked target observable, nor its
dependence on depth or noise type, and it lists entangling and non-unitary substitutions as open. Fernández-Barrios et al.
[11] define structural "integrity blind regions" of hybrid workflows from observational indistinguishability. In entanglement swapping, Gragera Garces et
al. [12] show that a node that misreports outcomes cannot be told apart from readout noise, so only the error above an
agreed noise level can be certified. Trinetra.Q [13] builds statistical detectors for
attacks on the error-correction layer and the classical control stack, evaluated on IBM Heron devices; it detects
deviations from an honest baseline but does not bound what passes undetected. Wu, Hu and Li [4] detect machine substitution and
fabricated device profiles with a noise fingerprint obtained from a single probing circuit.

**Verification and mitigation.** Cryptographic verification of observable estimation [5], anti-forging [6],
accreditation of noisy outputs with trap circuits (Ferracin, Kapourniotis and Datta [14]), accreditation against
adversarial noise (Jackson [15]), verifiable blind probabilistic error cancellation (Yang, Kashefi and Ollivier [7]) and
noise-robust delegated computation (Broadbent and Nevin [16]) give strong guarantees with special protocols. According to their abstracts they
do not compute the maximum undetectable damage of light-weight checks, nor its dependence on layer or noise type. Weber
et al. [17] bound the expectation value of an observable on an ideal state from an approximate state of known fidelity with
an SDP that has a closed-form solution; the convex tool is close to ours, but there is no adversary, no test set with
tolerance, and no dependence on layer or noise. Quantum state verification under noisy measurements is analysed in [18], and the shot cost of program tests is studied by Miranskyy [19]. On the mitigation side, Zhang et al. [20] find
empirically that zero-noise extrapolation can be worse than no mitigation under miscalibration, and that perturbing
provider-reported calibration data inflates the error of a learned corrector while evading its disagreement monitor; QNBAD
[21] plants backdoors that the noise scaling of zero-noise extrapolation activates. These are attacks or failure studies,
not bounds on what a set of checks lets through. Our Corollary gives a simple quantitative reason why mitigation without
special protocols weakens detection.

**Marginals and cat states.** Generalized GHZ states (and their local-unitary equivalents) are the only n-qubit pure
states not determined by their (n−1)-qubit marginals (Walck and Lyons [22, 23]), whereas W states are fixed by their
two-qubit marginals (Parashar and Rana [24]). States close to GHZ can be certified with two full-weight measurement settings (Tóth and Gühne
[25, 26]). Our cat-state failure belongs to this picture, with a nuance: the attack works because the few-body
correlations it changes are exactly the target terms, and whether this happens depends on the graph (it does not for the
6-cycle).

**Noise-induced shallowness and critical depths.** Mele et al. [27] show that, on average over 2-design circuits and for
any non-unitary local noise, expectation values depend only on the last O(log n) layers. Our results are worst-case per
circuit and per attack, include the user's checks as constraints, and quantify the residual (√γ). The global depolarizing
approximation of Li et al. [28] suggests why local depolarizing noise behaves almost like global noise in full-register Haar circuits.
Pettugani et al. [29] locate, on IBM hardware, a critical depth beyond which simple error mitigation fails, by following
two-qubit correlations with depth; this parallels our observation that weight-2 checks lose their power with total noise,
in a benchmarking setting without an adversary.

We are not aware of work that computes the magnitude of the undetectable change as a function of the attacked layer,
noise type and depth. Our literature searches are documented in the repository but are not a systematic review.

## 3. Model and Method

**Circuit.** n qubits start in |0…0⟩. Each of L layers applies a gate U_l followed by a noise channel N. Gates are either a
Haar-random unitary on the full register ("Haar"), or a brickwork layer of Haar-random 1- and 2-qubit gates between
neighbours ("brickwork"). Noise per layer and qubit is one of:

- global or local depolarizing noise with parameter p;
- amplitude damping with parameter γ;
- a realistic model "t1t2": amplitude damping γ, pure dephasing such that coherences decay as exp(−t/T2) for a given
  T2/T1, and a local depolarizing gate error p_dep.

**Hardware parameters.** For IBM Heron we use T1 = 160 µs and T2 = 130 µs (T2/T1 = 0.81) and a median two-qubit error of
0.51%, reported for ibm_torino [30], and a 68 ns CZ gate with error 0.23% from an example in IBM's documentation [31]. A
layer of 68 ns (one CZ) or 136 ns (CZ plus a single-qubit gate) gives γ = 1 − exp(−t/T1) = 4.3·10⁻⁴ or 8.5·10⁻⁴, and
p_dep = 0.0023 or 0.0051. Earlier experiments used γ = 4·10⁻⁴, T2/T1 = 0.7 and p_dep = 0.002, within this range.

**Targets and checks.** The target is Z^{⊗n} for random circuits and the MaxCut cost C = Σ_edges Z_iZ_j for QAOA (layers:
H^{⊗n}, one RZZ per edge and an RX mixer per round, with optimal noiseless angles). The checks are the 3n single-qubit
Paulis, optionally plus the weight-2 correlations measurable in the same all-X, all-Y and all-Z settings ("free
correlations"), excluding the target's own terms. We use δ = 0.02 throughout.

**Where the reference values come from.** The model assumes that the user knows the honest values of the checks with an
error small compared with δ. This is a strong assumption and the main limitation of the setting: a user who could compute
every honest expectation value classically would not need to run the circuit. Reference values are nevertheless
available in some practical cases. (i) Symmetries or conservation laws of the problem fix some expectation values
exactly. (ii) Mirror or Clifford versions of the circuit, whose outputs are known, can be interleaved with the real runs;
they check the device and the provider's behaviour rather than the specific state. (iii) Low-weight marginals of shallow
circuits, or of parts with a small light cone, can be simulated classically even when the full output cannot; our checks
are of this kind (weight 1 and 2). (iv) Earlier runs on a trusted device can serve as references, at the cost of trusting
that run. For deep circuits none of these is guaranteed, and in our experiments we simply take the references from
simulation. Our numbers are therefore the best a user can hope for when trusted references exist; with estimated
references the effective tolerance, and with it the damage, grows. We do not study how to obtain the references.

**Attack.** The attacker applies a channel 𝒜 right after the gate of layer k. With ρ_k the state at that point and Φ_k
the rest of the circuit, the change of an observable X is Tr[X_k(𝒜(ρ_k) − ρ_k)] with X_k = Φ_k†(X) (Heisenberg
picture). The maximum undetectable damage is

  D(k) = max_𝒜 |Tr[O_k(𝒜(ρ_k) − ρ_k)]|  subject to  |Tr[M_{i,k}(𝒜(ρ_k) − ρ_k)]| ≤ δ for every check i.

We consider three attacker classes:

- *unitary*: a fixed gate (non-convex; lower bounds from two local optimisers);
- *mixed-unitary*: a gate drawn at random in each shot. By Uhlmann's theorem the reachable states are exactly those
  majorized by ρ_k, which gives an exact SDP with Ky Fan constraints. This is our risk measure;
- *general channel*: any CPTP map with ancillas, an SDP upper bound.

At k = 1 the state is pure and the general channel is no stronger than the mixed-unitary one (proved, Appendix A.1).
A single fixed gate reaches 77–100% of the mixed-unitary damage (Appendix C.1), so we use the mixed-unitary value,
which is exact and realistic, as the risk measure.

**Numerics.** We use cvxpy with the CLARABEL solver, and fall back to SCS when CLARABEL fails or reports low accuracy. A
fast SCS run at eps 10⁻⁷ is accepted if it agrees with CLARABEL within 10⁻⁵; otherwise SCS runs at eps 10⁻⁹. Every reported
value was checked against the closed-form test-free bound of Lemma 2 (Appendix C.2), with no violation in any experiment. For 4 qubits
and mixed attacked states the mixed-unitary SDP is slow, so we report the general-channel value there as an upper bound.
Its gap to the mixed-unitary value was 0.006 in the one case we computed under Heron-like noise, but it can be large under
strong noise (Section 7).

## 4. Results

Each result is labelled **proved** (with a proof in Appendix A), **numerically checked** (exact SDP values on the stated
instances) or **conjecture**.

### 4.1 Single-qubit checks are weak, and the checks decide

**Checks decide (numerically checked).** We take n = 3, brickwork circuits, L ∈ {10, 50, 200}, 5 circuits and Heron-like
noise, and compare with an equivalent local depolarizing noise and with no noise. With single-qubit checks, the damage on
⟨ZZZ⟩ (mean over 5 circuits, at the first, middle and last layers) is 0.92–0.94 for L = 10, 0.76–0.80 for L = 50 and
0.33–0.36 for L = 200, on a range of 2. It varies by at most 12% across layers and by 2–5% between the realistic and the
depolarizing noise. Adding the free correlations reduces the worst case by 41–55% (Figure 1), at no extra shot cost. These
values come from 270 SDPs, with no violation of Lemma 2, and adding checks never increased the damage.

![Figure 1](figures/fig1.png)

*Figure 1. Maximum undetectable damage on ⟨ZZZ⟩ (3 qubits, brickwork, worst of layers 1, L/2 and L, mean of 5 circuits)
with single-qubit checks only (red) and with the free weight-2 correlations (blue), for three noise settings and three
depths. The checks matter much more than the layer or the noise type.*

With a single extra check, the picture is similar across noise models. Without noise, single-qubit checks leave an
undetectable shift of ≈0.85 on Z₁Z₂ (2 qubits). Over 9 configurations (2–3 qubits, three noises) the free correlations
reduce max_k D(k) by 19–51%, the best single extra check by 14–43%, and the worst by ≈0%; the best check depends on the
circuit. Commuting checks reinforce each other: XX alone gives 0–3%, while XX and YY together give 21–51%. The `qguard`
recommender ("free correlations + one recommended check") cuts the worst case by 51.5% on average on 18 two-qubit
circuits, against 8.6% for a random extra check at the same shot cost.

### 4.2 Free correlation checks: when they work, and when they fade

**QAOA on a triangle and Lemma 4 (numerically checked; Lemma 4 proved).** We take QAOA MaxCut on a triangle: 3 qubits,
p = 1–3, L = 5–13, with optimal ⟨C⟩ = −1 on a range [−1, 3]. We attack at every layer (552 SDPs).

- *Single-qubit checks only:* the damage on C is 2.92–3.00 under Heron-like noise (3.06 without noise). The provider can
  move the best cut to almost no cut.
- *Adding the free XX and YY correlations:* the damage drops to 0.17–0.28, a reduction of 91–94% (96% without noise and
  64–83% with ten times the Heron noise). The same defence gives only 8–61% on five random circuits of the same depth.

The reason is an operator inequality. The identity XX + YY + ZZ = 2·SWAP − I is standard; what we add is its use as a
guarantee that free checks give on an unchecked target.

> **Lemma 4 (proved).** For any two qubits, s_X XX + s_Y YY + s_Z ZZ ≤ I whenever s_X s_Y s_Z = +1. (It is 2·SWAP − I up
> to a local Pauli change of basis.) Hence, if the checks fix ⟨XX⟩ and ⟨YY⟩ of a pair within δ around honest values b
> and c′, every final state satisfies |b − c′| − 1 − 2δ ≤ ⟨ZZ⟩ ≤ 1 − |b + c′| + 2δ, for any attacker and any layer.

The optimal triangle state is the uniform superposition of the six cuts, with XX = YY = 2/3 and ⟨SWAP⟩ = 1 on every pair.
So each ZZ can rise by at most 2δ, and D ≤ 6δ = 0.12; the SDP gives 0.120. Under noise the bound loosens (0.20–0.32
against 0.17–0.28 measured, with 0/81 violations). On random circuits it is loose: the real damage is 18–81% of the
bound, median 46%.

**The free defence fades with total noise (numerically checked).** We repeated the experiment with the sourced Heron
parameters of Section 3:

- *68 ns layer, p_dep = 0.0023:* the picture is the same (reduction 38–55%, layer effect ≤ 13%).
- *136 ns layer, p_dep = 0.0051 (the noisier case):* the reduction drops to 51%, 36% and 4% for L = 10, 50 and 200.

A sweep over L = 10–300 on the same circuits (240 SDPs) locates the transition (Figure 2, red). The reduction stays at
41–51% while the noise leaves at least about half of the target signal η = ⟨O⟩_noisy/⟨O⟩_ideal. It drops to 28% when
η ≈ 0.25 and to about 0 when η ≲ 0.06. In these random circuits, then, the cheap defence is lost while there is still
signal that a user would want to measure and correct. With noise this strong the raw damage is small (0.09 at L = 200),
but it is 1.8 times the remaining noisy signal already at L = 50 (median), so the attacker can flip its sign.

The effect depends on the circuit. For the QAOA optimal states used in Section 4.4, under local depolarizing noise (Figure 2, dashed),
the free checks still remove 40–72% with 13% of the signal left, and fail only when about 2% is left. There the target
C = ΣZZ has weight 2, like the free checks, and the two decay together. The two set-ups differ in noise model and in
whether there is noise before the attack, so this comparison is indicative.

![Figure 2](figures/fig6.png)

*Figure 2. Worst-case reduction by the free checks against the fraction η of the target signal left by the noise. Red:
random brickwork circuits, target ZZZ, sourced Heron noise with a 136 ns layer (mean of 5 circuits; individual circuits
vary between 6% and 70% at small depth). Dashed: QAOA optimal states under local depolarizing noise after the attack
(p = 0.01). The point at which the free defence is lost depends on the circuit.*

### 4.3 A cat state defeats the free checks

**Four-qubit QAOA (numerically checked).** We ran QAOA MaxCut with 4 qubits on a 4-cycle, a 4-path
and a 4-cycle with one diagonal, for p = 1, 2 (72 SDPs). In five of six cases the free checks remove 61–89% of the worst
case, and the reduction grows with the mean honest ⟨SWAP⟩ over the edges (Figure 3a).

On the 4-cycle with p = 2, QAOA reaches the exact optimum (|0101⟩ + |1010⟩)/√2, which has ⟨SWAP⟩ = 0 on the edges, and
the free checks remove 0–1%. Applying X to qubits 1 and 3 at the end gives (|0000⟩ + |1111⟩)/√2, the worst cut: C goes
from −4 to +4, the full range. Yet none of the 41 Pauli correlations of any weight measurable in the all-X, all-Y and
all-Z settings changes (≤ 2·10⁻⁸). This is consistent with cat states hiding their information in many-body
correlations [22, 23], but it is not implied by that result alone (see the next paragraph).

**Searching Pauli attacks (numerically checked).** Trying all 4ⁿ − 1 Pauli strings as an attack after the last gate costs
no SDP. For the 4-cycle cat state, the best Pauli attack that passes the checks reaches 98–100% of the SDP damage. In the
other 21 cases of Sections 4.1–4.3 it finds nothing, so it detects a specific failure rather than giving a
general lower bound.

Hardening works step by step: we add the check that best reveals the best attack, one at a time. Two new checks are
needed, because after the first another Pauli attack gives the same flip. They lower the SDP damage from 8.00 to 0.24
without noise, and from 7.65 to at most 0.83 with Heron-like noise.

The optimal states of the 5- and 6-cycles are not vulnerable. For the 6-cycle, which also gives a cat state, the flip
changes ZZ between qubits at distance 3, which is a free check; on the 4-cycle the non-edge pairs are at even distance.

![Figure 3](figures/fig5.png)

*Figure 3. (a) Reduction of the worst case by the free checks against the mean honest ⟨SWAP⟩ over the edges, for QAOA
optimal states (noiseless). The cat state of the 4-cycle (red cross) defeats the free checks. (b) Advantage of the free
checks on the value corrected by rescaling, against the number of depolarizing layers after the attack (p = 0.01).
Dashed: global noise; solid: local noise.*

### 4.4 Noise is not a protection

> **Lemma 1 (proved; numerically checked).** Under global depolarizing noise, for mixed-unitary (respectively unitary)
> attackers, D(k) = (1−p)^L D₀(δ/(1−p)^L) for every k. Here D₀ is the noiseless damage at the ideal output state
> (restricted to pure states for the unitary attacker).

The noise after the attack damps the damage by (1−p)^{L−k+1}, the noise before it mixes the attacked state by
(1−p)^{k−1}, and the two cancel exactly. The formula was checked to 9·10⁻⁸ on 448 cases. Local noise violates it by ≈0.2,
which serves as a negative control.

> **Lemma 3 (proved; numerically checked 90/90).** Under local or global depolarizing noise, for any gates and any layer,
> with or without checks, D_mu(k) ≤ 2(1−p)^L ‖O − Tr(O)I/d‖₂ ‖ρ_1 − I/d‖₂.

The bound is loose: the real damage is 1–14% of it.

> **Corollary (proved for global noise; numerically checked 10/10).** If the user corrects the noise by rescaling the
> estimate by (1−p)^{−L}, the damage on the corrected value is D₀(δ/(1−p)^L). It is non-decreasing in L, and it equals
> the test-free damage once δ/(1−p)^L exceeds the range of the checks.

The checks are still compared on raw values with the tolerance δ that the shots allow. Referred to the ideal computation
they become δ/(1−p)^L, which grows exponentially with L. For n = 3 and p = 0.1 the checks are useless beyond L ≈ 32–40
(Figure 4). Keeping the protection requires shots ∝ (1−p)^{−2L}: the known exponential cost of mitigation, seen here as a
loss of detection power. Without mitigation, the worst damage already exceeds the honest |⟨ZZZ⟩| in 60/60 random
circuits.

![Figure 4](figures/fig4.png)

*Figure 4. Damage on the value corrected by rescaling against the number L of global depolarizing layers (p = 0.1,
δ = 0.02), for ten fixed ideal 3-qubit states. Dashed lines: the damage with no checks at all, reached at L ≈ 32–40.*

**Mitigation with a large signal and with local noise (numerically checked).** We take five QAOA states (the optimal
p = 1 states of four graphs and the 4-cycle cat state) and apply L layers of global or local depolarizing noise after the
attack (p = 0.01). The user divides each Pauli by its known decay factor while comparing raw checks within δ. The damage
on the corrected value is non-decreasing in L in 20/20 series.

Under local noise, weight-2 checks decay twice as fast as single-qubit ones. The advantage of the free correlations
therefore drops from 63–96% at L = 0 to 40–72% at L = 100 and to 0% at L = 200, against 43–74% at L = 200 under global
noise (Figure 3b). This extends the Corollary, proved for global noise only, to local noise and large signals (without
noise before the attack).

**Caveat for non-unital noise.** Rescaling is a valid correction only when the noise shrinks the signal
multiplicatively. Amplitude damping also adds a bias towards |0…0⟩. On two qubits with γ = 0.2 we observed
⟨O⟩_noisy/⟨O⟩_ideal = −3.97 in one circuit and 0.007 in another. Corrected damages under non-unital noise are therefore
only indicative, and `qguard` warns about it.

## 5. The `qguard` Tool

`qguard` is a Python package with a command-line interface (`python -m qguard`) and 60 automated tests. It takes a
circuit (unitaries in JSON, or random Haar or brickwork circuits), a target (a Pauli string or a sum of them), a noise
model and a check set, and computes the risk at three costs:

1. **Instant bounds**, without an SDP: Lemma 2 (test-free damage per layer, Appendix C.2), Lemma 3 (depolarizing noise, without even
   simulating) and Lemma 4 (an exact guarantee from the free XX/YY checks when it applies).
2. **A search over Pauli attacks** (4ⁿ evaluations, no SDP; n = 6 in 5–39 s), which flags failures like the cat state
   and hardens the check set by adding, one at a time, the check that best reveals the best attack.
3. **The exact SDP per layer**, with the Lemma 1 shortcut for global noise (35–75× faster).

The tool also includes:

- recommended checks with their shot cost;
- noise built from hardware data, giving γ = 1 − exp(−t/T1): a device profile (`--perfil heron`; the option
  names are in Spanish, *perfil* = profile) or explicit values (`--t1-us`, `--t2-us` and `--capa-ns`, the layer
  duration in ns);
- the damage on the value corrected by rescaling (`--mitigacion`, i.e. mitigation);
- warnings when the noise is non-unital (√γ residual), when the total noise is high (the free defence fades, Section
  4.2), when rescaling is not a valid correction, and when a corrected value would leave the physical range.

The package contains no attack beyond the worst case inside the optimisation and the Pauli strings used to test the
checks. Its intended use is defensive: estimating, before trusting a cloud run, how much an undetected manipulation could
change the result.

## 6. Discussion: What a User Should Do

For a user of current hardware the main message is defensive, with two caveats.

1. **Single-qubit checks are weak.** They let a provider move the answer a lot, wherever it acts and whatever the noise:
   about half the range of a correlation in random circuits, and from the best to the worst cut in QAOA.
2. **Use the free correlations.** Computing the correlations already available from the same measurement settings costs
   nothing and usually helps: 41–55% in random circuits at moderate noise, and 61–94% in most QAOA instances.
3. **But compute the protection for each circuit.** How much the free checks help depends on the honest state. They
   cover almost everything for states symmetric in each pair (Lemma 4), and nothing for a cat state, which a two-gate
   attack flips. They also fade with total noise, earlier in some circuits than in others. `qguard` checks this cheaply
   first (Lemma 4, Pauli attacks) and exactly when needed (SDP).
4. **Noise is not a defence.** Under depolarizing noise the damage shrinks only together with the useful signal, and
   correcting the signal by rescaling makes the checks proportionally weaker (Corollary). If you mitigate, evaluate the
   risk on the corrected value and budget ≈ 1/η² more shots for the checks.
5. **Non-unital noise changes the structure but not, today, the numbers.** The end of a deep circuit always keeps some
   manipulable order, of size √γ (Appendix C.2), but with present relaxation rates this residual is below typical
   tolerances.

The convex mixed-unitary value is the right risk number: it is exact, realistic (a random gate per shot) and nearly
attained by a single fixed gate. In the cat-state case, a fixed two-qubit Pauli gate attains it exactly.

## 7. Limitations

- **Small systems.** We use 2–4 qubits for the SDP and up to 6 for the Pauli search. The SDP grows as 4ⁿ, and with 4
  qubits and mixed states the mixed-unitary SDP is already slow, so some values are general-channel upper bounds. Under
  strong noise these bounds can be very loose: for the QAOA triangle with p = 2, ten times the Heron noise and a last-layer
  attack, the general channel gives 1.12 against 0.38 for the mixed-unitary attacker.
- **Circuit families.** We study random circuits and QAOA MaxCut on small graphs, with p ≤ 3 and idealised RZZ layers.
  The state dependence and the fading of the free defence are shown on examples, not as laws, and we do not study VQE.
- **Noise and hardware data.** The noise has no spatial correlations or drift. The Heron parameters come from one device
  (ibm_torino [30]) and one documentation example (a 68 ns CZ [31]); the layer duration (68–136 ns) is an assumption, and
  the ibm_torino figures were read from the HTML version of [30], not checked against the PDF figure or a dated calibration.
- **Status of the results.** The unitary-attacker values are lower bounds and Lemma 3 is loose. The √γ law and the
  fading of the free defence are numerical, with a heuristic explanation at best; the non-unital plateau is not proved.
  Corrected damages under non-unital noise are indicative only.
- **Trusted reference.** The user is assumed to know the honest values of the checks. Section 3 discusses when this
  is realistic; in general it is a strong assumption, and we do not study how to obtain the references.
- **Literature.** The literature searches are documented but not systematic, and several related works [7, 12, 15, 17,
  20, 22, 23] were read only as abstracts.
- **No hardware.** There is no validation on real hardware.
- **Lemma 4.** The operator identity behind it is standard; only its use as a guarantee from free checks is ours.

## 8. Conclusion

We asked how much a manipulation can change the result of a noisy quantum circuit without being caught by light-weight
checks, and gave an exact convex answer for a realistic attacker.

Four points summarise what we found:

- The answer is mostly decided by which checks are made, not by where the attacker acts or by the type of noise.
- The cheapest defence, correlations that come for free from the same measurements, is often strong but never guaranteed:
  it depends on the honest state (it fails completely for a cat state) and fades with total noise.
- Noise does not protect a user who corrects it.
- The non-unital residual at the end of deep circuits scales as √γ and is small on current hardware.

Because none of these conclusions holds uniformly, we provide `qguard` to compute the risk for each circuit.

Natural next steps are:

- extending the exact computation to more qubits with symmetry or tensor-network relaxations;
- proving the √γ law and the fading of the free defence;
- validating the predictions on hardware with deliberately inserted, authorised manipulations.

## Data and Code Availability

All experiments (`investigacion/experimentos/001–017`), raw results (JSON), the scripts that produce every figure
(`investigacion/paper/figures/make_figures.py`), the proofs in long form (`investigacion/demostraciones/`) and the
`qguard` package with its tests are in the repository (https://github.com/darama22/undetectable-damage-noisy-circuits). Every number in this paper can be regenerated from
those files.

## References

[1] R. Roy, S. Das and S. Ghosh, Hardware Trojans in Quantum Circuits, Their Impacts, and Defense, arXiv:2402.01552 (2024).  
[2] J. John, L. Golla and Q. Wang, Quantum Trojan Insertion: Controlled Activation for Covert Circuit Manipulation, arXiv:2502.08880 (2025).  
[3] E. Yeniaras, QML-PipeGuard: Detecting Channel-Substitution Attacks on Quantum Machine Learning Pipelines in Untrusted Clouds, arXiv:2605.25066 (2026).  
[4] J. Wu, T. Hu and Q. Li, Detecting Fraudulent Services on Quantum Cloud Platforms via Dynamic Fingerprinting, ICCAD 2024; arXiv:2408.11203. Journal version: QuanGuard: Error Evolution-Based Fingerprinting for Fraud Detection in Quantum Cloud Services, IEEE Trans. Comput. 75(3) (2026).  
[5] B. Yang, E. Kashefi and H. Ollivier, Verifiable blind observable estimation, arXiv:2510.08548 (2025).  
[6] M.-H. Yung and B. Cheng, Anti-Forging Quantum Data: Cryptographic Verification of Quantum Computational Power, arXiv:2005.01510 (2020).  
[7] B. Yang, E. Kashefi and H. Ollivier, Verifiable blind probabilistic error cancellation, arXiv:2607.25704 (2026).  
[8] S. Upadhyay and S. Ghosh, Robust and Secure Hybrid Quantum-Classical Computation on Untrusted Cloud-Based Quantum Hardware, arXiv:2209.11872 (2022).  
[9] S. Upadhyay and S. Ghosh, Trustworthy Computing using Untrusted Cloud-Based Quantum Hardware, arXiv:2305.01826 (2023).  
[10] Y. Tan, N. Choudhury, K. Basu and J. Szefer, QubitHammer: Remotely Inducing Qubit State Change on Superconducting Quantum Computers, arXiv:2504.07875 (2025).  
[11] R. Fernández-Barrios, I. Pastor-López, A. Pikatza-Huerga and P. García Bringas, Observational Indistinguishability and Integrity Blind Regions in Hybrid Quantum-Classical Workflows, arXiv:2609.17150 (2026).  
[12] M. Gragera Garces, C. Heunen and M. K. Marina, When lies look like noise: certifying untrusted entanglement swapping, arXiv:2611.26436 (2026).  
[13] G. Sipani, Trinetra.Q: Statistical and Behavioral Detection of Attacks on the Quantum-Error-Correction Layer and Classical Control Stack of Quantum Computing Systems, arXiv:2611.05722 (2026).  
[14] S. Ferracin, T. Kapourniotis and A. Datta, Accrediting outputs of noisy intermediate-scale quantum computing devices, New J. Phys. 21, 113038 (2019); arXiv:1811.09709.  
[15] A. Jackson, Accreditation Against Limited Adversarial Noise, Adv. Quantum Technol. 9(2), e00337 (2026); arXiv:2409.03995.  
[16] A. Broadbent and J. Nevin, Noise-Robustness for Delegated Quantum Computation in the Circuit Model, arXiv:2511.22844 (2025).  
[17] M. Weber, A. Anand, A. Cervera-Lierta, J. S. Kottmann, T. H. Kyaw, B. Li, A. Aspuru-Guzik, C. Zhang and Z. Zhao, Toward Reliability in the NISQ Era: Robust Interval Guarantee for Quantum Measurements on Approximate States, Phys. Rev. Research 4, 033217 (2022); arXiv:2110.09793.  
[18] L. Zhang, Y. Li, Y.-C. Liu and J. Shang, Verification of entangled states under noisy measurements, Adv. Quantum Technol. 8, 2400575 (2025); arXiv:2406.01470.  
[19] A. Miranskyy, The Cost of Certainty: Shot Budgets in Quantum Program Testing, arXiv:2510.22418 (2025).  
[20] G. Zhang, K. Zhao, X. Cui, H. Heng, X. Chu and A. J. Blanken, When Error Mitigation Makes Things Worse: Budget-Aware Evaluation, Extrapolation Failure, and the Calibration Trust Boundary, arXiv:2609.38713 (2026).  
[21] C. Chu, Q. Lou, F. Chen and L. Jiang, QNBAD: Quantum Noise-induced Backdoor Attacks against Zero Noise Extrapolation, NDSS Symposium 2026.  
[22] S. N. Walck and D. W. Lyons, Only n-Qubit Greenberger-Horne-Zeilinger States are Undetermined by their Reduced Density Matrices, Phys. Rev. Lett. 100, 050501 (2008); arXiv:0707.4428.  
[23] S. N. Walck and D. W. Lyons, The Parts Determine the Whole except for n-Qubit Greenberger-Horne-Zeilinger States, Phys. Rev. A 79, 032326 (2009); arXiv:0808.0859.  
[24] P. Parashar and S. Rana, N-Qubit W States are Determined by their Bipartite Marginals, Phys. Rev. A 80, 012319 (2009); arXiv:0809.4394.  
[25] G. Tóth and O. Gühne, Detecting Genuine Multipartite Entanglement with Two Local Measurements, Phys. Rev. Lett. 94, 060501 (2005); arXiv:quant-ph/0405165.  
[26] G. Tóth and O. Gühne, Two measurement settings can suffice to verify multipartite entanglement, AIP Conf. Proc. 734, 234 (2004); arXiv:quant-ph/0409132.  
[27] A. A. Mele, A. Angrisani, S. Ghosh, S. Khatri, J. Eisert, D. Stilck França and Y. Quek, Noise-induced shallow circuits and absence of barren plateaus, Nature Physics 22, 751 (2026); arXiv:2403.13927.  
[28] J. Li, X. Wang, M. Huber, N. Friis and P. Bakhshinezhad, Exploring Noisy Quantum Thermodynamical Processes via the Depolarizing-Channel Approximation, Phys. Rev. Lett. 137, 190401 (2026), doi:10.1103/wg2x-z2vm; arXiv:2601.16317.  
[29] H. Pettugani, M. Aguado-Yáñez, A. Park, D. Bultrini and J. R. Wootton, QPU-scale randomized benchmarking via Bell-pair injection, arXiv:2606.20123 (2026).  
[30] N. F. Robertson, B. Pokharel, B. Fuller, E. Switzer, O. Shtanko, M. Amico, A. Byrne, A. D'Urbano, S. Hayes-Shuptar, A. Akhriev, N. Keenan, S. Bravyi and S. Zhuk, Tensor Network enhanced Dynamic Multiproduct Formulas, PRX Quantum 6, 020360 (2025); arXiv:2407.17405 (Appendix D: ibm_torino device properties).  
[31] IBM Quantum documentation, QPU information, https://quantum.cloud.ibm.com/docs/en/ibm-quantum-compute/qpu-information (accessed December 2026; example of instruction properties).  

## Appendix A. Proofs

Notation. n qubits, d = 2ⁿ, pure initial state, L layers; layer l applies a unitary U_l and then a noise channel N. The
attacker acts with a channel 𝒜 right after U_k and before the noise of layer k. ρ_k is the state right before the attack,
O_k = Φ_k†(O) the target seen from layer k (rest of the circuit in the Heisenberg picture), t_k = Tr(O_kρ_k) its honest
value. The user accepts if |Δ⟨M_i⟩| ≤ δ for every check M_i. λ↓, λ↑ denote eigenvalues in decreasing / increasing order
and amp(A) = λ_max(A) − λ_min(A). Longer versions, in Spanish, are in the repository (`investigacion/demostraciones/`).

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

## Appendix B. Status of Every Result

| Result | Statement (short) | Status | Where |
|---|---|---|---|
| Lemma 1 | Global depolarizing noise: D(k) = (1−p)^L D₀(δ/(1−p)^L), the same at every layer | Proved; checked to 9·10⁻⁸ (448 cases) | §4.4, A.1 |
| R2 | At k = 1 the general channel is no stronger than the mixed-unitary one | Proved | §3, A.1 |
| Corollary | With rescaling, the corrected damage is D₀(δ/(1−p)^L), non-decreasing in L | Proved (global noise); checked 10/10 | §4.4, A.2 |
| Lemma 2 | Closed-form test-free damage; spread of O_k grows; unital noise majorizes | Proved; checked (1200 pairs, 570 steps) | §C.2, A.3 |
| Lemma 3 | Depolarizing noise: D_mu(k) ≤ 2(1−p)^L ‖O − Tr(O)I/d‖₂ ‖ρ_1 − I/d‖₂ | Proved; checked 90/90 | §4.4, A.4 |
| Lemma 4 | s_X XX + s_Y YY + s_Z ZZ ≤ I if s_X s_Y s_Z = +1; two-sided bound on ZZ | Proved; checked (8 sign patterns, 20 000 states, 81 QAOA cases) | §4.2, A.5 |
| Unitary vs mixed | A single gate reaches 77–100% of the mixed-unitary damage | Numerical (27 cases) | §C.1 |
| Checks decide | Layer ≤ 12%, noise type 2–5%, free checks −41–55% (moderate noise) | Numerical (270 + 180 SDPs) | §4.1 |
| Free defence fades | Reduction 41–51% → 28% (η ≈ 0.25) → ≈0 (η ≲ 0.06) in random circuits; in QAOA it lasts until η ≈ 0.02 | Numerical (240 SDPs + exp. 016) | §4.2 |
| QAOA triangle | Free checks −91–94%; D = 6δ exactly without noise | Numerical (552 SDPs) + Lemma 4 | §4.2 |
| Cat state | 4-cycle p = 2: two X gates flip C from −4 to +4, no free check moves | Numerical (72 SDPs) | §4.3 |
| Pauli search | Detects the cat failure (98–100%); two checks close it (8.00 → 0.24) | Numerical | §4.3 |
| Mitigation, QAOA | Corrected damage non-decreasing in L (20/20); local noise erases the free advantage at L = 200 | Numerical | §4.4 |
| Non-unital plateau | Last-layer damage does not vanish with depth under damping/T1–T2 | Numerical; not proved (conjecture) | §C.2 |
| √γ law | Plateau ∝ γ^α, α = 0.45–0.52; Heron 0.004–0.012 | Numerical; heuristic explanation (conjecture) | §C.2 |
| Layer structure | Haar vs brickwork change which layer is worst | Numerical; 2-design explanation is a conjecture | §C.3 |

## Appendix C. Further Results

### C.1 Which attacker to use

**Unitary vs. mixed-unitary (numerically checked).** Over 27 cases (2 qubits, three noise models, k ∈ {1, 5, 10}) the
ratio D_unitary/D_mixed lies in [0.77, 1.00], with mean 0.955–0.999. The two optimisers agree in every case. The gap is
largest for pure attacked states and vanishes at k = L (9/9). We therefore use the mixed-unitary value, which is exact and
realistic, as the risk measure.

### C.2 Non-unital noise: the end of the circuit stays attackable, by a √γ residual

> **Lemma 2 (proved).** Without checks, D_mu(k) = max(M_k − t_k, t_k − m_k), where t_k = Tr(O_kρ_k) and M_k, m_k are the
> von Neumann extremes over the unitary orbit of ρ_k. For the general channel, D_gen(k) = max(λ_max(O_k) − t_k,
> t_k − λ_min(O_k)). The spread of O_k is non-decreasing in k for any noise. Under unital noise the spectrum of ρ_{k+1}
> is majorized by that of ρ_k.

The majorization fails under amplitude damping (57/190 steps). This is the mechanism behind the next result: unital noise
always wears down the "material" the attacker can manipulate, whereas damping can restore order.

**A plateau at the end of the circuit (numerically checked).** With amplitude damping, the damage of a last-layer attack
does not vanish with depth. For n = 3 and L up to 24 it stays at 0.21–0.29, against 0.005–0.010 for local depolarizing
noise, and damping gives the larger value in 20/20 paired cases with L ≥ 16, for both Haar and brickwork circuits
(Figure 5). The same holds with realistic dephasing (T2/T1 = 0.2–2, plateau 0.13–0.25 up to L = 56) and with a
depolarizing gate error up to p_dep = 10γ, which lowers the plateau but does not remove it. Early attacks vanish quickly.

![Figure 5](figures/fig2.png)

*Figure 5. Damage of an attack at the first (dashed) and last (solid) layer against depth, for local depolarizing noise
and amplitude damping (n = 3, p = γ = 0.1, mean of 5 circuits), with the Lemma 3 bound. Under damping the last layer keeps
a residual.*

**The residual scales as √γ (numerically checked).** For γ from 0.1 to 0.001 (L up to 10 000), the plateau scales as γ^α
with α = 0.45–0.52 (Haar and brickwork, with and without gate error). It equals ‖ρ_L − I/d‖₁ within a factor of
0.85–1.32. A random-walk heuristic predicts √(γ/(1 + p_dep/γ)): order γ is injected per layer in random directions and
relaxed at rate ≈ (1 + p_dep/γ)γ. The measured ratio between p_dep = 5γ and 0 is 0.37–0.45, against 0.41 predicted (a
conjecture, not proved).

Computed directly with the sourced Heron parameters (Figure 6, black markers), the residual is 0.004–0.012 (mean over 5
circuits; maximum 0.014). This is within 10% of the extrapolation and below δ. On current hardware the effect is small in
absolute terms, although it equals the whole remaining signal of the deep circuit.

![Figure 6](figures/fig3.png)

*Figure 6. Last-layer damage plateau against the amplitude damping γ per layer (n = 3, target ZZZ, single-qubit checks,
δ = 0.02). Open markers with p_dep = 5γ at γ ≥ 0.03 (gate error ≥ 0.15 per layer) are excluded from the fit. Black
markers: direct computation with sourced IBM Heron parameters.*

### C.3 At short depth, the most vulnerable layer depends on the circuit

**(Numerically checked.)** With full-register Haar layers and L = 8, D(L)/D(1) is larger under amplitude damping than
under local depolarizing noise in 11/12 paired cases (n = 2–4). With brickwork circuits this no longer holds (6/15; for
n = 4, 2.38 under local noise against 2.21 under damping), and the most vulnerable layer under local noise moves from an
intermediate one to the last. Global noise stays exactly flat (Lemma 1). We conjecture that full-register Haar layers
scramble like a 2-design and make local noise act as global noise. The dangerous layer must therefore be computed for each
circuit.
