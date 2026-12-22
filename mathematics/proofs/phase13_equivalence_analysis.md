# Phase 13 — Equivalence analysis, frame-orbit theorem, and evaluation of the candidate statement (Tasks 2 and 4)

Labels: **PROVED**, **EXACT COMPUTATION**, **SAMPLED COMPUTATION**, **STANDARD** (classical fact used without
re-proof; no specific reference is cited unless verified in `literature/verified_references.bib`), **CONJECTURE**, **OPEN**.

## 1. Definitions (used in this file and in the Phase 13 scripts)

* **Ambient.** V = F_p^n with the standard form x·y = Σ x_j y_j. A *frame* for a Gram matrix G (symmetric,
  nondegenerate) is M ∈ M_n(F_p) with MᵀM = G. F(G) denotes the set of frames.
* **Ideal side.** For a left ideal N ⊆ R_c^m (viewed as F_p^n through the basis u^t z^i in each block),
  N^B := {w ∈ F_p^n : N G wᵀ = 0}. N is *dual-containing* if N^B ⊆ N.
* **CSS code from (N, M).** C := M N (column space, so C = {Mv : v ∈ N}); its standard dual is D := C^⊥ = M N^B
  (Lemma T1 below). The quantum code is the CSS pair (C, C) with C^⊥ ⊆ C, parameters
  [[n, 2 dim C − n, d]], d := min wt(C ∖ C^⊥). Writing r := dim D = n − dim N, k = n − 2r.
* **Classical monomial equivalence.** Linear codes A, B ⊆ F_p^n are monomially equivalent if B = A·P for a monomial
  matrix P (permutation times nonzero diagonal scalars). Hamming weight is invariant under this.
* **Quantum equivalence used.** Two CSS pairs (C,C), (C',C') are called equivalent if C' = C·P for a monomial P. Then
  n, dim and d are equal (weights are monomial-invariant and C'^⊥ = C^⊥·P^{-T}). That this classical equivalence
  lifts to an equivalence of the stabiliser codes (qudit permutation together with per-qudit diagonal Clifford
  operations) is **STANDARD but not re-derived here**; all claims below about equivalence are about the classical
  codes C, and the quantum parameters (k, d) are invariant under them.
* **Weight enumerators** WE(C), WE(C^⊥) are monomial invariants and are used as a *necessary* invariant only.

## 2. Algebraic lemmas

**Lemma G (Gram; PROVED by hand).** For the σ-form with σ(u)=u, σ(z)=z. This is an anti-automorphism for either c:
from z u = c u z we get σ(zu) = σ(cuz) = c·z u = c²·u z = u z = σ(u)σ(z), and σ(z²)=1=σ(z)². For the basis u^t z^i of each block,
B((t,i),(t',i')) = [t+t' = k−1]·[i = i'] (ε picks the z⁰ coefficient; the factor c^{(i+i')t'} equals 1 when i+i' is
even, since c² = 1). So G = I_m ⊗ Π with Π the involution t ↦ k−1−t on each z-layer. G does not depend on c.
*Verified:* independent code (`phase13_ring_independent.py`), tests `test_gram_matches_hand_derivation_for_both_twists`.

**Lemma F (frames exist; PROVED).** det G = +1 for every (p,k,m): Π has ⌊k/2⌋ transpositions on each z-layer and there
are 2m z-layers, so the total number of transpositions is 2m⌊k/2⌋, which is even. Two nondegenerate symmetric bilinear forms
over F_p (p odd) of the same dimension are isometric iff their determinants agree modulo squares (**STANDARD**). Since
det G = 1 = det I is a square, G ≅ I, so F(G) ≠ ∅. *Verified:* frames found by the sampler for all tested cases.

**Lemma T1 (CSS duals; PROVED).** For N ⊆ R^m a left ideal (as a subspace), with C = MN and D = MN^B:
(a) C^⊥ = D; (b) if N is dual-containing then D = C^⊥ ⊆ C, i.e. D is totally isotropic for the standard form;
(c) dim D = n − dim N.
*Proof.* For v∈N, w∈N^B: (Mv)·(Mw) = vᵀ(MᵀM)w = vᵀGw = 0 because N G wᵀ = 0. So M N^B ⊆ C^⊥, and dimensions
give equality (G, hence M, is invertible). Dual containment gives D ⊆ C, i.e. D isotropic (D = C^⊥ ⊆ C). ∎

**Lemma E0 (dual reduction; PROVED).** For monomial P, (A·P)^⊥ = A^⊥·P^{-T}. Hence A and B are monomially equivalent
iff A^⊥ and B^⊥ are. Since a totally isotropic D satisfies D ⊆ D^⊥, the smaller of the two codes is always D, of
dimension r ≤ n/2.

**Lemma E1 (complete invariant for r-dim codes; PROVED).** Let A (r×n) have rank r. For g ∈ GL_r(F_p) write
π(gA) for the multiset of projective classes of the columns of gA (each nonzero column normalised so that its first
nonzero entry is 1; zero columns recorded separately). Then A and B are monomially equivalent in the sense
"B = g A P for some g ∈ GL_r(F_p) and monomial P" iff π(gA) = π(B) for some g.
*Proof.* (⇒) If B = gAP, the column k of B equals λ_k times column σ(k) of gA for a permutation σ and nonzero
scalars λ_k; projective classes are unchanged by the scalars, so π(gA) = π(B). (⇐) If π(gA) = π(B), pick a bijection σ
matching each column of B with a column of gA of the same projective class, and let λ_k be the scalar relating them.
The monomial matrix P with P_{σ(k),k} = λ_k then satisfies B = gAP. ∎
Since the group allowed in the definition is GL_r, the canonical form (minimum over g of the sorted normalised column
encodings) is a complete invariant for this equivalence.
Consequently `canon_monomial` (min over g of the sorted normalised column encoding) is a complete invariant.
*Verified:* a random monomial transform leaves the canonical form unchanged (`test_monomial_canonical_form_invariance...`).

**Theorem W (frame-orbit theorem; PROVED, relying on Witt's extension theorem).** Let G be nondegenerate symmetric over
F_p (p odd), and let N be a left ideal with N^B ⊆ N, r = n − dim N. Then

  { M N^B : M ∈ F(G) }  =  { D ⊆ F_p^n : D totally isotropic for the standard form, dim D = r }.

Consequently { (M N^B)^⊥ : M ∈ F(G) } = { D^⊥ : D totally isotropic, dim r } depends only on n and r (not on G, N,
the twist c, the split status, or the ring).

*Proof.* Fix M0 ∈ F(G) (Lemma F). (i) F(G) = { Q M0 : Q ∈ O(I) } with O(I) = {Q : QᵀQ = I}: if M ∈ F(G) then
Q := M M0^{-1} satisfies QᵀQ = M0^{-T} G M0^{-1} = I, and conversely (QM0)ᵀ(QM0) = G. (ii) By Lemma T1, D_0 := M0 N^B is
totally isotropic of dimension r. (iii) Let D_1 be any totally isotropic subspace of dimension r. The linear map
D_0 → D_1 sending a basis to a basis is an isometry between subspaces (both forms are zero). Witt's extension theorem
for nondegenerate symmetric bilinear forms in odd characteristic (**STANDARD**) extends it to Q ∈ O(I). Then
M := Q M0 ∈ F(G) and M N^B = Q D_0 = D_1. (iv) Conversely each M N^B is totally isotropic of dimension r (Lemma T1). ∎

**Corollary W1 (PROVED).** For any two dual-containing left ideals N_1, N_2 (possibly over different twists c, or
different m, k, provided n = 2km is the same and dim N_1 = dim N_2), the sets of quantum CSS codes obtained over all
frames are identical as sets of subspaces. The ring, the twist c, and the split/nonsplit status have no effect on the
family of frame-optimised CSS codes; only (n, r) matters.

**Corollary W2 (PROVED).** For fixed n and r, the maximum of d over all frame choices, for any dual-containing ideal
of dimension n − r, equals max{ min wt(D^⊥ ∖ D) : D totally isotropic of dimension r }, i.e. the best standard CSS
code over F_p among all dual-containing (Euclidean self-orthogonal) codes with the same parameters. Hence no ring of
this type yields a frame-optimised CSS code with parameters beyond the standard family. (Single fixed frames give
subfamilies, so they cannot exceed the same maximum.)

**Corollary W3 (PROVED).** Phase 11's observation that d depends on the frame is consistent with Theorem W: the frame
moves D within the isotropic family, and the family is the whole isotropic family.

## 3. Exact computations supporting the theorem

* **Exhaustive orbit identity (EXACT COMPUTATION, n=4).** For p ∈ {3,5}, all frames (1152 and 28800; equal to |O_4^±(p)| for
  the relevant form) were enumerated for every dual-containing ideal of the c=±1 rings (`phase13_orbit_check.py`). In
  all 12 checks the set of duals equals the full isotropic family of dimension r (sizes 16, 8, 36, 12 for the cases
  shown). This is the direct check of Theorem W in the smallest cases.
* **Sampled orbit check (SAMPLED COMPUTATION, n=6, 8).** 102 checks (150 frames for n=6; 60 for n=8) found every sampled
  dual totally isotropic and inside the enumerated family (no violations); sampled coverage was at most 0.79 (n=6) and
  about 0.002 (n=8, r=2). Coverage below 1 is expected from sampling and is not evidence against Theorem W.
* **Exact d-maxima over the families (EXACT COMPUTATION)**: Section 3 of `phase13_independent_audit.md`.

## 4. Task 2 — Are the four extra nonsplit c=−1 ideals at (3,4,1) equivalent to c=+1 codes?

**Answer: YES, exactly, for all four.** Evidence:

1. The four ideals have dimension 6, so r = 2 and D is a 2-dimensional totally isotropic subspace of F_3^8
   (Lemma E0: D is the smaller code).
2. **Exhaustive classification of the relevant codes (EXACT COMPUTATION, `phase13_equivalence.py`).** Enumerating all
   36400 totally isotropic 2-subspaces of F_3^8 and canonicalising each (Lemma E1, GL_2(F_3) of order 48) gives exactly
   **4 monomial classes** with sizes 13440, 17920, 4480, 560. Their minimum distances of C = D^⊥ are: class sizes 13440
   (d=2), 17920 (d=1), 4480 (d=1), 560 (d=1).
3. **Both twists hit every class.** Sampling 300 frames for each extra ideal (c=−1) and each dimension-6 c=+1 ideal
   gives samples in all four classes for both twists (`E2` in `phase13_equivalence.json`). By Theorem W, every class
   occurs for every dimension-6 ideal over all frames, so these samples are a lower-bound check of Theorem W, not the
   proof.
4. **Explicit monomial certificates (EXACT, verified by matrix equality).** For each class, a pair (D_extra, D_plus) in
   that class and an explicit (g, P) with D_plus = g·D_extra·P were computed and verified (`E4`: all four verified).
   Each extra code is therefore monomially equivalent to a c=+1 code with the same parameters.

So the extra c=−1 codes add nothing new up to monomial equivalence. The tuple (k, d, WE(C), WE(C^⊥)) also separates
the four classes here (`E3`), but this does not prove equivalence; equivalence is established by the certificates.
Class data (from `E1`): class 0 has size 13440, d = 2; classes 1, 2, 3 have sizes 17920, 4480, 560 and d = 1.

**Sufficiency of the invariant tuple (EXACT COMPUTATION, `phase13_tuple_separation.json`).** The tuple
(k, d, WE(C), WE(C^⊥)) is necessary, not sufficient, in general: for (p,n,r) = (5,6,2) there are **6** monomial classes
but only **5** distinct tuples, so at least one pair of inequivalent codes shares a tuple. The tuple separates
the classes in the other seven completed cases (`phase13_tuple_separation.json`; the case (p,n,r)=(3,8,3) was
**not completed**). So the tuple is not an
equivalence test; the canonical form (Lemma E1) is the exact test. Matching weight enumerators alone is not used
anywhere in this phase as a proof of equivalence.

**Complexity.** For dim D = r, the canonical form costs |GL_r(p)|·n operations. For r ≤ 2, p ≤ 5 this is trivial; r=3
for p=3 (|GL_3(3)| = 11232) is feasible (used for (3,8)); r = 4, n = 8 (|GL_4(3)| ≈ 2.4×10^7) was not computed. Because
D ⊆ D^⊥ always, r ≤ n/2 and the reduction in Lemma E0 always uses the smaller code.

## 5. Task 4 — Evaluation of the candidate statement

**Candidate (S).** Every σ-dual-containing ideal of the c=−1 ring that yields a CSS code under the chosen Gram frame is
equivalent, in the Hamming metric, to a code arising from the c=+1 split construction.

**Evaluation.**
* By Theorem W, the frame-CSS codes from a c=−1 ideal N of dimension δ are exactly the codes {D^⊥ : D ∈ Iso_r} with
  r = n−δ, and the same set arises from any c=+1 dual-containing ideal N' of dimension δ (with a suitable frame).
  Every c=+1 ideal is split (Theorem B, Phase 12, re-proved in `phase13_independent_audit.md`). So (S) holds **whenever
  R_{+1}^m has a dual-containing ideal of dimension δ = dim N**. In the case (3,4,1) every extra nonsplit ideal has
  dimension 6, and c=+1 has three dimension-6 dual-containing ideals (Table 3.1 of the audit file).
* **Dimension hypothesis (EXACT COMPUTATION).** For every tested (p,k,m), the multisets of dimensions of dual-containing
  ideals of c=+1 and c=−1 coincide (Table 3.1 in the audit file), so (S) holds in all tested cases.
  **[CORRECTED in Phase 16 — the sentence above is wrong as to multisets.]** The SETS of dimensions coincide in every
  tested case; the MULTISETS (multiplicities) differ in five pairs: (3,4,1), (5,2,2), (3,5,1), (3,6,1), (5,4,1)
  (exact counts in `results/outer_twist/phase15_exact_counts.json`). Hypothesis (S) as used for the family
  identity needs only the set equality, which is what is computed; see `audit/session3_final_report.md`.
* **Counterexample search.** None found. Cases searched: (3,2,1), (5,2,1), (3,3,1), (5,3,1), (3,4,1), (3,2,2).
  Not searched: k ≥ 5 (R_c has 3^{10} elements for (3,5,1); enumeration was not attempted in Phase 13).
* **General status: OPEN.** The step "R_{+1}^m has a dual-containing ideal of every dimension that R_{−1}^m has" is
  not proved for general (p,k,m).
* **Weakest corrected version supported by the evidence.**
  (S′) *The set of frame-optimised CSS codes obtained from R_c^m depends only on n and on dim N (Theorem W). In particular
  the twist c and the splitting status are invisible to the code family. The twist-independence of the parameter set
  (k,d) holds in all tested cases.*
  Statement (S′) is PROVED for the first sentence and EXACT-COMPUTATION-supported for the second.

## 6. Consequences for the research line

* The outer twist adds no quantum codes beyond the standard F_p family in this frame-optimised setting (Corollary W2).
* The split/nonsplit analysis (Phases 8–10) and the extra ideals of Phase 12 do not change the codes (Corollary W1).
* Phase 11's frame dependence of d is real, but the frame sets are whole isotropic families (Corollary W3).

## 7. Limitations and open items

* Witt's theorem and the classification of forms over F_p are used as STANDARD facts; their textbook citations are not
  verified in this project's bibliography.
* The qudit stabiliser equivalence statement in Section 1 is STANDARD and not re-derived.
* Only Hamming weight is treated. The Lee-type Gray map of Joshi et al. (QIP 2026) changes the metric, and Theorem W does
  not apply to it. Phase 11 showed no homogeneous-weight Gray CSS construction from F_3-linear isometries in the
  tested range.
* Canonical classes were computed only for r ≤ 3 and p^{r²} ≤ 20000; (5,6,r=3) and (3,8,r=4) are not classified.
