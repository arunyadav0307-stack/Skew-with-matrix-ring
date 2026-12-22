# Phase 9 — Structure of splitting for the outer-skew ring with c = −1

Labels: **PROVED** (hand proof given), **COMPUTED** (exact finite-field enumeration; script named), **CONJECTURE**, **REFUTED**.
Phase 8 files are unchanged. This is not a manuscript.

## Setting
R = A_k[z;τ]/(z²−1), A_k = F_p[u]/(u^k), τ(u)=cu, p odd, c ∈ {1, −1}. Relation z a = τ(a) z.
e=(1+z)/2, f=(1−z)/2. Ambient module M = R^m (row vectors, left R-action componentwise).
Annihilator A(N) = {y : Σ_j x_j y_j = 0 for all x ∈ N} (the convention of outer_twist_intrinsic.ann_of).
Dual-containing: A(N) ⊆ N. Split: N e ⊆ N.

## Theorem 1 (PROVED): structure of R and its e/f-pieces, c = −1
(a) J = uR is a two-sided nilpotent ideal (zu = −uz), R/J ≅ F_p[z]/(z²−1) ≅ F_p × F_p (p odd).
(b) Re = A_k·e and Rf = A_k·f, each of F_p-dimension k. z acts on u^t e by (−1)^t and on u^t f by −(−1)^t.
    Hence Re and Rf are uniserial R-modules, with simple layers alternating in sign, and opposite sign patterns.
(c) Peirce: eRe ≅ F_p[u²]/(u^k) (even part), eRf = odd part · f, fRe = odd part · e, fRf ≅ F_p[u²]/(u^k).

## Theorem 2 (PROVED): splitting = gluing
Let N ⊆ M be a left submodule. Then
  (i) N is split (N e ⊆ N) iff N = (N∩Re^m) ⊕ (N∩Rf^m);
  (ii) δ(N) := dim N − dim(N∩Re^m) − dim(N∩Rf^m) = dim G(N), where G(N) := N/(N∩Re^m ⊕ N∩Rf^m);
  (iii) G(N) ≅ Ne/(N∩Re^m) (a subquotient of Re^m) and G(N) ≅ Nf/(N∩Rf^m) (a subquotient of Rf^m).
Proof: x ↦ xe is an R-endomorphism of M (right multiplication commutes with left action), idempotent, with image Me^m = Re^m; so (i). (ii),(iii) follow from the exact sequences. ∎

## Corollary 3 (PROVED): length bound for m = 1
For m = 1, G(N) is a common subquotient of the uniserial modules Re and Rf. Subquotients of Re are u^a A/u^{a+ℓ}A with sign (−1)^a; those of Rf have sign −(−1)^{a'}. Isomorphism needs equal length ℓ and a' ≢ a (mod 2). Hence 1 ≤ δ(N) ≤ k−1 for every nonsplit m=1 N, and for k=2 every gluing is simple (ℓ=1). ∎

## Theorem 4 (COMPUTED): exhaustive census of the conjecture in fixed coordinates
Conjecture tested: "c=−1, dual-containing ⇒ split (in the fixed e/f coordinates)".
  * k=2 (p=3,5,7; m=1): no dual-containing nonsplit left ideal. Counts: 3 dual-containing per case, all split.
  * k=2 (p=3, m=2): 35 dual-containing, all split (matches Phase 8 census).
  * k=3 (p=3, m=1): 4 dual-containing nonsplit of 11 dual-containing (26 nontrivial). δ = 1 for all four.
  * k=3 (p=5, m=1): 8 dual-containing nonsplit of 15. δ = 1.
  * k=4 (p=3, m=1): 4 dual-containing nonsplit of 12. δ = 1.
  * Confirmed by an independent implementation (phase9_counterexample_check.py), same counts.
  **So the conjecture is REFUTED in fixed coordinates for k ≥ 3** (m=1). Witness (p=3,k=3, c=−1; basis order (1,u,u²,z,zu,zu²)):
  N = span{ 1+z+zu, u+zu, u², zu² }, dim 4, A(N) dim 2, A(N) ⊆ N, δ(N) = 1.

## Theorem 5 (COMPUTED): unit equivalence removes the obstruction for m = 1
Right multiplication x ↦ x g by a unit g ∈ R^× is a left R-module automorphism of M (ambient automorphism, and a monomial/diagonal code equivalence when m = 1). N g is split iff N is stable under g e g^{-1}.
  * Every one of the 4+8+4 dual-containing nonsplit counterexamples above becomes split after a single unit multiple (e.g. g = 1 + zu for the witness above).
  * Every nonsplit left ideal (all nonsplit N for (p,k) ∈ {(3,2),(3,3),(5,2),(5,3)}) has a unit multiple that is split.
  * Dual containment was invariant under all 162 units (p=3,k=3) and reported for the full unit orbit counts at (5,3) on sampled units only.
  Conjecture (unproved, computed for these cases): for m = 1, every left ideal of R is unit-equivalent to a split one; the splitting defect is a coordinate artefact.

## Task 2 — Invariance audit of δ (COMPUTED, `computations/python/phase9_invariance_audit.py`)
| Equivalence | δ invariant? | Evidence |
|---|---|---|
| Scalars λ ∈ F_p^× (N ↦ λN) | Yes | 0 changes (26/38 submodules) |
| Ring automorphism u ↦ αu (fixes e,f) | Yes | 0 changes |
| Block permutation (m = 2) | Yes (by definition, δ is a sum over blocks) — not separately run | — |
| Ambient unit multiplication x ↦ xg (m=1) | **No** | p=3,k=3: 144 of 162 units change δ; p=5,k=3: 7200 of 7500 |
| Module isomorphism N ≅ N' (abstract) | **Not well-defined**: δ depends on the embedding; isomorphic submodules (N g) have different δ | Theorem 5 |
| General GL_m(R) ambient automorphisms (m ≥ 2) | No (expected) — not computed | — |

**Appropriate equivalence for coding**: monomial equivalence (coordinate permutation plus diagonal unit scaling; for m=1 all units). Under this, δ is **not** an invariant, so δ is not a code invariant. Witness: N above, g = 1+zu.

## Task 3 — Refined invariants (COMPUTED, `phase9_orbit_classes.py`)
Unit-orbit classes of left ideals of R (m=1, c=−1):
  (p,k)=(3,2): 11 submodules, 7 orbits, 3 dual-containing orbits (dims 2, 3, 3).
  (3,3): 26 submodules, 14 orbits, 7 dual-containing orbits; radical profiles [4,2,1,0], [4,2,0,0], [5,3,1,0], [3,1,0,0].
  (5,2): 15, 7, 3. (5,3): 38, 14, 7.
The radical profile (dim u^t N)_t is invariant under unit equivalence (u^tN g = (u^tN) g, a bijection). It is an intrinsic invariant, but it does not detect the splitting phenomenon (profile [4,2,1,0] occurs in both split and nonsplit orbits in fixed coordinates; after unit equivalence all are split).

## Task 4 — Exact computation
  * `phase9_structure.py` → `results/outer_twist/phase9_structure.json` (exhaustive, all (p,k,m,c) listed): (3,2,1),(5,2,1),(3,3,1),(7,2,1),(5,3,1),(3,4,1),(3,2,2). Exit 0. Reproduces earlier counts (3,2,2: 959/736/35 nontrivial/nonsplit/dual-containing for c=−1; 527/0/35 for c=+1).
  * `phase9_counterexample_check.py` → `phase9_counterexample_check.json` (independent code): (3,2),(3,3),(5,2),(5,3),(3,4).
  * `phase9_invariance_audit.py` → `phase9_invariance.json`.
  * `phase9_orbit_classes.py` → `phase9_orbit_classes.json`.
  * Tests: `computations/tests/test_phase9.py` (5 new tests; all 30 tests in the suite pass).
  * Not run: m=2 unit-orbit equivalence (requires generalising ann and props to m=2; only fixed-coordinate m=2 census was run). Exhaustive for all cases listed; no partial searches.

## Task 5 — Quantum-code relevance
  * **Euclidean CSS**: the qudit CSS theorem needs the Euclidean dual over F_p with a symmetric Gram congruent to I. The annihilator used here is the intrinsic pairing ε(Σ x_j y_j), which is **not symmetric for c = −1** (Phase 7, Cor C(i)). The dual-containing tests above therefore do not establish any Euclidean CSS code. The σ-form (Phase 7, Cor C(ii)) must be used; its dual-containing census was NOT run in Phase 9.
  * **Obstruction from splitting**: none. Splitting is not a code invariant; dual-containing nonsplit codes exist in fixed coordinates but become split under unit equivalence, which preserves dual containment (computed). So nonsplitness cannot obstruct CSS constructions.
  * **Hermitian CSS, twisted-duality CSS, EAQECC**: not analysed in Phase 9; dual-containment or orthogonality conditions not proved for any of them. No quantum parameter is claimed.

## Task 6 — Decision
1. Strongest result: **Theorem 2 (splitting = gluing, PROVED)** with **Corollary 3 (δ ≤ k−1 for m=1, PROVED)**, plus the refutation of the fixed-coordinate conjecture (COMPUTED, Theorem 4).
2. Assumptions: p odd, c = −1 (for the refutation), m=1 for the length bound. Proofs use only the Peirce structure of R.
3. Invariance audit: δ fails under unit equivalence. The splitting invariant is not valid for coding.
4. Computation: exhaustive for listed (p,k,m); independent recheck; orbit counts; tests pass.
5. Literature overlap: not searched in Phase 9. The skew group algebra A_k ⋊ Z/2 (since 2 is invertible, z²=1) is standard; no novelty claim is made. Overlap with Joshi et al. 2026 untested here.
6. Quantum consequence: none established.
7. **Decision: MODIFY.** Abandon δ as a code invariant. Keep Theorem 2 and Corollary 3 as structure results.
8. Next direction (mathematically justified): prove or refute, for m=1, that every left ideal of R is unit-equivalent to a split one (Theorem 5 conjecture). If true, the only unit-invariant splitting data is trivial, and the classification of unit-orbits should be carried out via radical profile plus the σ-form dual containment (Euclidean CSS condition). That is the next phase.

## Honesty notes
* No manuscript drafted. No Q1 claim. No literature claims beyond what is already in the repository.
* The annihilator convention matches earlier phases; it is not the Euclidean CSS dual for c = −1.
