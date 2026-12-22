# Phase 15: reassessment of Claim G (twist comparison) after the exact (3,3,2) result

Labels: PROVED / EXACT COMPUTATION / CONJECTURE / OPEN. Parameter equality and code equivalence are kept separate throughout.

## 1. Setting
n = 2km = dim_{F_p} R^m. Gram G is the σ-form of Phase 13 (standard basis u^t z^i; G identical for c = ±1 there, verified in
all tested cases, phase15_basis_uz.json; det G = 1, so frames M with MᵀM = G exist). N ranges over left R_c-submodules with
N^B ⊆ N ("dual-containing"); δ = dim N, r = n − δ. D := M N^B, and the CSS code is C = D^⊥ (so D ⊆ D^⊥ under the standard
dot product, because MᵀM = G).

Define, for each twist c:
- S_c = { dim N : N dual-containing, N ≠ 0, N ≠ R^m } (proper dimensions; the whole module is always dual-containing);
- Fam_c(δ) = { (M N^B)^⊥ : N dual-containing, dim N = δ, M ∈ F(G) }, where F(G) = {M : MᵀM = G}.
- Fam_c = ⋃_{δ∈S_c} Fam_c(δ).

## 2. Theorem W (from Phase 13; re-derived here, uses only dual-containment and dimension)
**Claim (PROVED).** For every dual-containing subspace N of dimension δ (any ring, any c), the set
{ M N^B : M ∈ F(G) } equals Iso_r := { all totally isotropic subspaces of dimension r for the standard dot product }, r = n−δ.
*Proof.* (i) For v ∈ N and w ∈ N^B: (Mv)·(Mw) = vᵀ MᵀM w = vᵀ G w = 0, and for w, w' ∈ N^B: (Mw)·(Mw') = wᵀ G w' = 0 because
N^B ⊆ N and N^B is G-orthogonal to N. So M N^B is totally isotropic of dimension r. (ii) Conversely, fix M_0 ∈ F(G) (exists since
det G is a square; for these G, det G = 1). By Witt's theorem for nondegenerate symmetric bilinear forms over F_p (p odd), the
orthogonal group of the standard form acts transitively on totally isotropic r-subspaces; any D_1 ∈ Iso_r is Q·M_0 N^B for some
Q in the standard orthogonal group, and Q M_0 ∈ F(G). ∎
The standard facts (existence of M_0; Witt) are cited, not re-derived. (Phase 13 Lemma F, Theorem W.)

**Corollary W1 (PROVED).** Fam_c(δ) = { D^⊥ : D ∈ Iso_{n−δ} } does not depend on c, on the ring, or on the particular ideal N.
**Corollary W2 (PROVED).** Every CSS code obtained from any R_c^m (any twist, any frame, any dual-containing N) is a classical
Euclidean CSS code of length n over F_p with the standard Hamming metric. The ring contributes only the dimension δ.
**Corollary W3 (PROVED).** Frame-optimised quantum parameters ([[n, n−2r, d]] with d = min wt(D^⊥ ∖ D)) depend only on (n, r).

## 3. Assessment of Claim G (Task 5)
**(a) S_- ⊆ S_+.** Exact at (3,3,2): S_- = S_+ = {8,9,10,11} (EXACT COMPUTATION). Equal as sets in all 11 twist-pairs
computed (phase15_exact_counts.json, twist_comparison). General (p,k,m): **OPEN**.
**(b) Converse S_+ ⊆ S_-.** Same status: equal in all computed pairs; general OPEN.
**(c) Frame-optimised maximum-distance families coincide.** PROVED for each δ ∈ S_+ ∩ S_- (Corollary W1). For any (p,k,m) with
S_- = S_+, the families Fam_- and Fam_+ are identical, so the frame-optimised maxima coincide. For the computed pairs with equal sets,
the maxima coincide (Phase 13 exact d_max for n ≤ 8; these are instances of Corollary W3).
**(d) Individual codes monomial-equivalent?** Stronger than needed. Corollary W1 gives something stronger: for a given ideal N_-
with frame M_-, the code (M_- N_-^B)^⊥ equals (M_+ N_+^B)^⊥ for some frame M_+ and some dual-containing N_+ of the same dimension (when
S_- = S_+ and δ ∈ S_+). So the codes coincide as sets, not only up to monomial maps. Monomial equivalence is then automatic for those
pairs. Caveat: the statement is about the frame-union family; a fixed frame for N_+ may not give the same code.
**(e) Stronger family-equivalence claims.** None is needed or justified beyond (c)–(d). Any claim about weights of Gray images, or a
twist-dependent metric, is outside this analysis (Phase 11: the homogeneous Gray isometry is obstructed; not re-examined here).

## 4. Parameter equality versus code equivalence (kept separate)
- The NUMBER of dual-containing ideals is NOT an invariant of the code family. Multisets of dimensions differ in computed
  cases: (3,4,1) c=−1 has 12 ideals, c=+1 has 8; (5,2,2) c=−1 has 25/132/138/12 in dims 4/5/6/7 vs 9/36/42/12 for c=+1; likewise
  (3,5,1), (3,6,1), (5,4,1). The families are still equal there (their dimension SETS agree). So the multisets do NOT matter for
  Claim G, and Phase 13's wording "multisets coincide in every tested case" is WRONG and is corrected in
  audit/phase15_final_research_decision.md.
- Monomial class (Phase 13, E1, exact at (3,8), r=2): the family Fam(n,r) contains several monomial classes (4 classes of
  totally isotropic 2-subspaces of F_3^8 with respect to monomial maps). Being in the same family does not make two codes
  monomially equivalent in general. Corollary W1 gives identity of families, not single-class equivalence.

## 5. Conclusion for Claim G
- Proved: the CSS families depend only on (n, δ) (Theorem W); every ring-based CSS code is classical (Corollary W2).
- Exact computations: S_- = S_+ in all 11 computed twist-pairs (including (3,3,2)); the multisets differ in five pairs.
- Open: S_- = S_+ in general; therefore the general family-equivalence statement is conditional on this dimension identity.
- The twist cannot produce a CSS code family that is not already the classical family Fam(n,r) for the same (n, δ). This is
  the decisive fact for the research decision (phase15_final_research_decision.md).
