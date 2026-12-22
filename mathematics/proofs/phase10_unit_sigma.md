# Phase 10 — Unit-splitting, unit-orbit classification, sigma-duality, quantum candidates

Labels: **PROVED** (hand proof given), **COMPUTED** (exact enumeration; script named), **SAMPLED**, **CONJECTURE**, **LITERATURE** (search snippet only, not read in full).
Phase 8 and Phase 9 artifacts are unchanged. Corrections to earlier phases are in `audit/phase10_corrections.md`.

## 0. Setting and actions (precise)
R = A_k[z;τ]/(z²−1), A_k = F_p[u]/(u^k), τ(u)=cu, c = −1 (p odd). Relation z a = τ(a) z.
e=(1+z)/2, f=(1−z)/2. Left R-module R^m (row vectors, componentwise left action).

* **Admissible ambient transformations (unit action).** For g = (g_1,...,g_m) with g_j ∈ R^× we define
  N ↦ N·g := {(x_1 g_1,...,x_m g_m)} (diagonal, "monomial-type"), and more generally for g ∈ GL_m(R), x ↦ x g.
  Each such map is an automorphism of the left module R^m (PROVED: right multiplication commutes with left multiplication; the inverse is right multiplication by g^{-1}).
  For m = 1, End_R(_R R) = {x ↦ xg : g ∈ R^×}, so the unit action is exactly the set of all ambient module automorphisms (PROVED).
* **Split ideal.** N is split iff N e ⊆ N (PROVED: x ↦ xe is an idempotent R-endomorphism with image Re^m; N = (N∩Re^m)⊕(N∩Rf^m) ⇔ Ne ⊆ N).
* **Equivalence.** N ~ N' iff N' = N g for some admissible g.
* PROVED: N g is split ⇔ N is stable under g e g^{-1} (as a right operator). So "unit-splitting" means: every left ideal is stable under some unit-conjugate of e.

## 1. Task 1 — Unit-splitting conjecture
**Conjecture U (m=1).** Every left ideal N ⊆ R is ~ to a split ideal.

Status:
* **PROVED**: structural facts. J = uR is a two-sided nilpotent ideal, R/J ≅ F_p×F_p (p odd); Re = A_k e and Rf = A_k f are uniserial, with layer u^t e having z-sign (−1)^t and layer u^t f having sign −(−1)^t. Hence the submodules of Re are exactly u^a A e (a=0..k), and likewise for Rf. Consequently the **split left ideals are exactly N_{a,b} = u^a A e ⊕ u^b A f**, 0 ≤ a,b ≤ k, with N_{0,0}=R and N_{k,k}=0 excluded from the nontrivial count.
* **PROVED (gluing length)**: for a nonsplit m=1 ideal the gluing G(N)=N/(N∩Re⊕N∩Rf) is a common uniserial subquotient of Re and Rf, hence ≅ A/u^ℓ with a sign; so 1 ≤ ℓ ≤ k−1 (Phase 9, Corollary 3).
* **COMPUTED (exhaustive over all left ideals; full unit group R^×, `phase10_classification.py`)**: Conjecture U holds for (p,k) ∈ {(3,2), (5,2), (7,2), (3,3), (5,3), (3,4)}. In every case every unit orbit contains a split ideal. No counterexample.
* **Status: OPEN in general.** The general proof is not given. The computed evidence is not a proof.

**Hypotheses.** p odd (so e,f exist and R/J is split); c = −1 (for c = +1 every ideal is split in fixed coordinates, by Theorem R of earlier phases); m = 1. Verified only in the listed (p,k) range.

**Smallest counterexample.** None found in the range above. (The fixed-coordinate counterexamples of Phase 9 — 4 at (3,3), 8 at (5,3), 4 at (3,4) — are NOT counterexamples to Conjecture U: each is ~ to a split ideal, see Phase 9 Theorem 5 and Phase 10 classification.)

**m ≥ 2.** Computed for (p,k,m) = (3,2,2) (`phase10_m2_diag_units.py`, `phase10_m2_gl2_sample.py`):
* Under diagonal unit pairs diag(g_1,g_2) (exhaustive over all 36² pairs, 959 nontrivial submodules, 736 nonsplit): **456** nonsplit submodules have a split diagonal multiple; **280** have none. So the monomial/diagonal version of Conjecture U FAILS at m=2 (COMPUTED, exhaustive over the diagonal group).
* Under GL_2(R) (SAMPLED, random invertible g, cap 3000 per ideal, `phase10_m2_gl2_sample.py`): all 280 are split by some g ∈ GL_2(R). The witnesses are exact (split check and invertibility checked), so for these 280 the statement "is GL_2(R)-equivalent to a split ideal" is verified, though the search was sampled; it does not show that every ideal of R² is GL_2-equivalent to a split one in general.
* **Consequence**: for m ≥ 2 the appropriate equivalence for coding is not the monomial one; the monomial equivalence does not preserve the split property classification.

## 2. Task 2 — Intrinsic classification
* **Module invariant (intrinsic, computed)**: for N, for each radical layer t, the triple (dim u^t N, dim of z=+1 eigen-part of u^tN/u^{t+1}N, dim of z=−1 eigen-part). Since z is the module action, this is an isomorphism invariant. (Implemented in `phase10_classification.py`, function `module_invariant`.)
* **Computed**: for (3,2),(5,2),(7,2),(3,3),(5,3),(3,4):
  - unit orbits of nontrivial left ideals = **(k+1)² − 2** (7, 7, 7, 14, 14, 23);
  - the module invariant is constant on each orbit, and takes exactly (k+1)²−2 distinct values (one per orbit);
  - every orbit contains a split ideal, and the normal forms N_{a,b} lie in pairwise distinct orbits.
* **Classification (CONDITIONAL on Conjecture U, PROVED implication)**: if Conjecture U holds, the unit-orbits of nontrivial left ideals of R (m=1, c=−1) are in bijection with the ordered pairs (a,b) ∈ {0..k}² \ {(0,0),(k,k)} via N_{a,b}. Proof of the implication: each orbit contains some N_{a,b}; N_{a,b} ~ N_{a',b'} implies equal module invariants, and the computed invariant separates the (k+1)²−2 normal forms, so the map is injective on orbits.
* **Composition factors / socle / annihilator profiles**: covered by the layer-sign invariant (composition factors of each layer) and by dim u^t N (radical profile). Socle profile not separately tabulated.
* **Remaining classification problem**: prove Conjecture U for general (p,k) and m=1, and determine the m ≥ 2 orbit structure under GL_m(R).

## 3. Task 3 — Sigma-duality audit
**3.1 Definition, order, hypotheses (PROVED + COMPUTED).**
σ(u)=u, σ(z)=s z, s ∈ {±1}. PROVED on paper (Phase 7, Cor. C(ii)) that σ extends to an anti-automorphism with σ²=id and ε∘σ = ε. COMPUTED (`phase10_sigma_audit.py`, all (p,k) listed, c=±1, s=±1): σ is an involutive anti-automorphism (anti-automorphism checked on 3000 random pairs, SAMPLED, and σ²=id, ε∘σ=ε exhaustively); B_σ(x,y)=ε(xσ(y)) is symmetric and nondegenerate (full Gram rank).
**Correction**: Phase 7 stated det G_σ is a square "for both s". Computed: for (p,k)=(3,3), s=−1, det = 2, a non-square, so B_σ is NOT congruent to I and no Euclidean form is obtained. **Use s = +1 only.**

**3.2 Gram matrix (COMPUTED).** With s=+1, the Gram matrix G of B_σ in the standard basis {u^t z^i} is a **permutation matrix** Π (symmetric, Π²=I) for c=±1 and all (p,k) tested. Hence
  B_σ(x,y) = x Π y^T (per block), and Π is a coordinate permutation.
**PROVED** (given the Gram is Π): N^{B_σ} = Π·N^{⊥E} with ⊥E the standard dot product, so Π is an isometry from the Euclidean dual to the σ-dual, and it preserves Hamming weight.

**3.3 Annihilator-to-dual correspondence (PROVED).** Let B_0(x,y)=ε(Σ_j x_j y_j). For a left submodule N, A(N) := {y : Σ x_j y_j = 0 ∀x∈N} = N^{⊥B_0} (PROVED: N is closed under left R-multiplication and ε is a nondegenerate Frobenius functional). The intrinsic dual A(N) is NOT the Euclidean CSS dual when c=−1 (B_0 is not symmetric). The σ-dual N^{B_σ} is the relevant one for CSS. Phase 8/9 census used A(N)=N^{B_0}; Phase 10 uses N^{B_σ}. Both are reported separately.

**3.4 Invariance of σ-dual containment under admissible units (COMPUTED).** For the full unit group, m=1: σ-dual-containing status is unchanged by every unit for (3,2),(5,2),(3,3),(5,3),(7,2),(3,4) (`phase10_classification.py`: 0 changes over all tested pairs). No proof yet.

**3.5 Exact classical condition for Euclidean CSS (PROVED).** Let C_1, C_2 ⊆ F_p^n be linear codes with C_2^{⊥E} ⊆ C_1. Then the standard CSS construction (Calderbank–Rains–Shor–Sloane 1998, Thm. 6; cited, not re-derived here) gives [[n, dim C_1 + dim C_2 − n, d]]_p with d = min(wt(C_1 \ C_2^{⊥E}), wt(C_2 \ C_1^{⊥E})). For C_1 = N, C_2 = ΠN and N^{B_σ} = Π N^{⊥E}: C_2^{⊥E} = Π N^{⊥E} = N^{B_σ}, so the condition is exactly **N^{B_σ} ⊆ N**, and d = min wt(N \ N^{B_σ}).

**3.6 Mismatch between ring-module duality and Gray-image duality (PROVED/LITERATURE).** The Hamming weight of the F_p-coordinates is preserved by Π but not by a general unit (Phase 9: unit multiples change the coordinate structure). The Gray-image (Phase 7, Theorem Q) gives no CSS-compatible homogeneous Gray map for t≥2 (proved in Phase 7) and for t=1 for m ≤ 6 (computed). So the quantum parameters are a property of the chosen F_p-coordinates, not of the ring-module structure. Also a 2026 literature result (Joshi–Patel–Prakash; see Task 6) uses a Lee-type Gray map with reversed pairing; Phase 7 found Remark 2 (their θ(C^{R⊥}) ≠ θ(C)^{R⊥} in general).

## 4. Task 4 — Quantum-code search (σ-dual, Euclidean CSS, s=+1)
Method: `phase10_css_search.py`. For every nontrivial left ideal N (exhaustive), test N^{B_σ} ⊆ N (computed from the Gram matrix, not from Π); when true, form C_1=N, C_2=ΠN, verify C_2^{⊥E} = N^{B_σ} (computed), and compute d = min wt(N \ N^{B_σ}) by exhaustive enumeration of N (exact).

| (p,k,m,c=−1) | n | σ-dual-containing N | (k_Q, d) pairs found | valid CSS? |
|---|---|---|---|---|
| (3,2,1) | 4 | 3 | (2,1) | yes |
| (5,2,1) | 4 | 3 | (2,1) | yes |
| (3,3,1) | 6 | 3 | (2,1), (4,1) | yes |
| (5,3,1) | 6 | 3 | (2,1), (4,1) | yes |
| (3,4,1) | 8 | 12 | (2,1), (4,1), (6,1) | yes |
| (3,2,2) | 8 | 35 | (2,1), (4,1), (6,1) | yes |
(k_Q = 2 dim N − n. Pairs with (0, None) are trivial cases where N \ N^B is empty.)

**Result: every verified candidate has minimum distance d = 1.** No candidate with d ≥ 2 exists in the computed range. So **no useful quantum code is found.** The d=1 is exact (witnesses of weight 1 are in N \ N^{B_σ}).

**Coordinate dependence (COMPUTED, a concrete mismatch).** Phase 6 reported [[4,2,2]]_5 for (p,k,m,c)=(5,2,1), c=−1, using M-coordinates from a Gram factorisation (results/outer_twist/quantum_css.json). The present standard-coordinate construction gives d=1 for the same (5,2,1), c=−1 family. Thus the distance depends on the F_p-coordinate choice, as the earlier caveat said. No coordinate-free quantum distance is defined here.

**Gray-map compatibility.** No Gray map is used in the candidates above. The homogeneous-Gray CSS obstruction (Phase 7 Theorem Q) remains.

**Comparison.** Ordinary (untwisted, c=+1) matrix-ring codes give the same kind of parameters (Phase 6 table; Theorem R). The twisted c=−1 case gives the same d=1 pattern in the standard coordinates tested. No advantage over the untwisted case is established.

## 5. Task 5 — Exact computation summary
* Exhaustive (all left ideals): the σ-dual census for (3,2),(5,2),(7,2),(3,3),(5,3),(3,4) with m=1; the (3,2,2) m=2 census (from earlier phases, unchanged).
* Exhaustive over diagonal unit pairs: (3,2,2) m=2 (`phase10_m2_diag_units.py`).
* Sampled: GL_2(R) witnesses for (3,2,2) (`phase10_m2_gl2_sample.py`), cap 3000 per ideal; all 280 found.
* Independent checks: `phase9_counterexample_check.py` (independent multiplication code) reproduces the Phase 9 counts.
* Regression tests: `computations/tests/test_phase10.py` (5 tests); full suite 35 passed.
* Software: Python 3.11.2, numpy 2.4.6. No Magma/Sage run.

## 6. Literature (Task 6) — SEARCH-ONLY, not fully read
Searches run in this phase (2 queries): 
* Joshi, Patel, Prakash, "Quantum codes construction from cyclic codes over matrix rings", QIP 2026 (DOI 10.1007/s11128-026-05230-0): cyclic codes over M_3(F_p[u]/(u^k)) (untwisted), Gray-image quantum codes. Full text read in an earlier phase (Phase 7). Overlap: the untwisted c=1 case (Theorem R).
* Prakash, Verma, Singh, QIP 2023 (skew constacyclic codes over a finite non-chain ring); Entropy/MDPI 2023 (skew constacyclic over non-chain ring); not read in full.
* Euclidean-hull-based QECC/EAQECC constructions over non-chain rings (QIP 2024, DOI 10.1007/s11128-023-04240-6) — hull dimension and Euclidean CSS are standard in this literature; not read in full.
* 2026 EAQECC/LRC preprint (arXiv:2608.06854): hull dimension and CSS-like constructions (not in our setting).
* Skew constacyclic codes over F_q[v]/(v^q−v) with linear Gray map (arXiv:1902.10477): skew codes plus Gray maps; different ring.

## 7. Final research gate
1. **Unit-splitting**: Conjecture U (m=1) OPEN in general; COMPUTED for (p,k) in listed range; no counterexample. For m=2 the diagonal version FAILS (280 of 736 nonsplit ideals of R² are not diagonal-equivalent to split ones); GL_2-equivalence holds for those 280 in sampling.
2. **Classification**: CONDITIONAL theorem: under Conjecture U, unit-orbits of nontrivial left ideals (m=1, c=−1) ↔ (k+1)²−2 normal forms N_{a,b}; computed for all listed cases; module invariant separates them.
3. **Sigma-duality theorem**: PROVED: B_σ symmetric, nondegenerate (for s=+1; s=−1 fails the Euclidean congruence at (3,3)); N^{B_σ} = Π N^{⊥E}; CSS condition N^{B_σ} ⊆ N gives valid CSS with C_1=N, C_2=ΠN and d = min wt(N \ N^{B_σ}).
4. **Quantum candidates**: 6 cases, all valid CSS, all d = 1. **No useful quantum code found.**
5. **Novelty**: the σ-dual CSS construction for twisted c=−1 is not in the Joshi et al. paper (their setting is untwisted). The Euclidean-hull and skew-constacyclic literature overlaps in general terms. A genuinely new contribution has not been established; the d=1 outcome suggests the construction has no quantum advantage.
6. **Decision: MODIFY** (not CONTINUE, not STOP). The structural results (splitting = gluing; orbit classification under Conjecture U; the monomial vs GL_m distinction) are real and reproducible, but the quantum candidates are all distance 1 and the twisted σ-dual construction gives no advantage.
7. **Next phase**: prove Conjecture U for m=1 (the orbit classification then becomes a theorem), and test whether any σ-dual-containing ideal of R^m with m ≥ 2 attains d ≥ 2 under GL_m-equivalence that preserves Hamming weight (only monomial equivalences do). If none does, STOP the quantum-code line and report the negative result.

## Honesty notes
* No manuscript drafted. No Q1 claim. Nothing here is a quantum-code result beyond the d=1 CSS verifications.
* Sampled results (GL_2 witnesses, anti-automorphism on random pairs) are labelled SAMPLED.
