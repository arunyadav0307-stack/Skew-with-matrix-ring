# Phase 16: Theorem W — exact hypotheses, conclusion, and scope

Status labels: **PROVED** (argument written out here), **EXACT** (exact computation over F_p), **COMPUTED** (finite exact enumeration of selected cases), **STANDARD** (textbook result, cited by name; no reference verified here), **OPEN**.

## 1. Setting

- p odd. V = F_p^n with the standard form ⟨v,w⟩ = v·w. Iso_r := totally isotropic r-subspaces of V for ⟨,⟩.
- G ∈ M_n(F_p) symmetric and nondegenerate; B_G(x,y) = x G yᵀ.
- F(G) := { M ∈ M_n(F_p) : MᵀM = G }  (frames).
- For a subspace N ⊆ F_p^n: N^B := { w : x G wᵀ = 0 for all x ∈ N }. Dual-containing: N^B ⊆ N. Put r := n − dim N.
- N need not be a ring ideal. In the application N is a left R-submodule of R^{1×m} (R = R_c), n = 2km, G = the Gram matrix of Phase 15.

## 2. Theorem W (corrected statement)

**Theorem W (PROVED).** Assume, in addition to Section 1, **(F) F(G) ≠ ∅**. Let N be a subspace with N^B ⊆ N and r = n − dim N. Then
  { M N^B : M ∈ F(G) } = Iso_r.

**Correction.** The Phase 13 statement omitted hypothesis (F). The proof uses a frame M_0 ∈ F(G) (Phase 13 Lemma F), so the theorem is void when F(G) = ∅. Hypothesis (F) is satisfied for every G arising in this project (Section 3).

## 3. Hypothesis (F) holds for every G in this project (PROVED, Lemma G)

**Lemma G (PROVED).** For the u^t z^i basis of R_c^{1×m} (index block j, then i, then t, with R-basis u^t z^i, i ∈ {0,1}, 0 ≤ t < k), the Gram matrix of B(x,y) = ε(x σ(y)), where σ(u)=u, σ(z)=z (an anti-automorphism with σ²=id), and ε(u^a z^b) = [a=k−1][b=0], is

  G_uz = I_m ⊗ I_2 ⊗ J_k,  J_k = k×k anti-identity (ones on the anti-diagonal).

*Proof.* σ(u^{t'} z^{i'}) = z^{i'} u^{t'}. So u^t z^i σ(u^{t'}z^{i'}) = u^t z^{j} u^{t'} with j ≡ i+i' (mod 2), using z² = 1. Since z u^{t'} = c^{t'} u^{t'} z, this equals c^{j t'} u^{t+t'} z^{j}. Applying ε gives [t+t'=k−1]·[j=0]·c^{0} = [t+t'=k−1][i=i'], because j = 0 forces i = i' ∈ {0,1}. This is independent of c. ∎

Consequences: G_uz is symmetric; det G_uz = (det J_k)^{2m} = ((−1)^{k(k−1)/2})^{2m} = 1; G is nondegenerate. Over F_p (p odd), nondegenerate symmetric forms are classified by dimension and discriminant (STANDARD), so G_uz ~ I_n and (F) holds. The z^i u^t basis differs by a ±1 diagonal change D, so det G is unchanged.

**Check (EXACT).** `computations/python/phase16_gram_lemma.py` → `results/outer_twist/phase16_gram_lemma_check.json`: G_uz = I_m ⊗ I_2 ⊗ J_k holds exactly and det = 1 mod p for all 22 committed u^t z^i inputs (p ∈ {3,5}, k ≤ 6, m ≤ 3).

## 4. Proof of Theorem W (checked step by step)

Fix M_0 ∈ F(G) (exists by (F)).

(i) F(G) = { Q M_0 : Q ∈ O(I) }, O(I) = {Q: QᵀQ = I}. If M ∈ F(G), Q := M M_0^{-1} satisfies QᵀQ = M_0^{-T} G M_0^{-1} = I. Conversely (QM_0)ᵀ(QM_0) = G. ✓

(ii) D_0 := M_0 N^B is totally isotropic of dimension r. Dimension: N^B is the annihilator of N under the nondegenerate form B_G, so dim N^B = n − dim N = r. Isotropy: for w, w' ∈ N^B, (M_0w)·(M_0w') = w G w'ᵀ = 0, because w ∈ N^B ⊆ N and w' ∈ N^B. This is where dual-containment is used. ✓

(iii) Given D_1 ∈ Iso_r, the linear map D_0 → D_1 sending a basis to a basis is an isometry between subspaces with zero form on both sides. Witt's extension theorem for nondegenerate symmetric bilinear forms in characteristic ≠ 2 (STANDARD) extends it to Q ∈ O(I). Then M := QM_0 ∈ F(G) and M N^B = Q D_0 = D_1. ✓

(iv) Conversely every M N^B is in Iso_r by (ii). ∎

**Remark (scope of the proof).** The proof uses only: a symmetric nondegenerate G with (F), a subspace N with N^B ⊆ N, and Witt's theorem. The ring structure is not used. The ring enters only through n, the Gram matrix G, and dim N.

## 5. What is and is not established (separated)

| Statement | Status | Basis |
|---|---|---|
| (a) For fixed (n, δ), the frame-union family {(M N^B)^⊥ : M ∈ F(G)} equals Fam(n,δ) := {D^⊥ : D ∈ Iso_{n−δ}} for every dual-containing N of dimension δ | **PROVED** | Theorem W + Lemma G |
| (b) Attainable dimension sets S_+ and S_- coincide | **EXACT for 11 computed twist pairs; OPEN in general** | Phase 15 exact counts |
| (c) Frame-optimised maximum distance d_max(n, r) depends only on (n, r) | **PROVED** (Corollary W3) | Theorem W; d = min wt(D^⊥∖D) (standard CSS convention for C_1 = C_2) |
| (d) Dimension multiplicities coincide | **FALSE in 5 of 11 computed pairs** ((3,4,1), (3,5,1), (3,6,1), (5,2,2), (5,4,1)) | EXACT counts; multiplicities are not invariants of the code family (number of ideals ≠ number of codes) |
| (e) Individual codes from N_- and N_+ are monomially equivalent | **NOT PROVED in general.** The family identity gives, for each code from one ring, existence of a code from the other ring that is the same subspace (as a set) when S_- = S_+. It does not match individual ideals. | Corollary W1 (existence form only) |
| (f) Complete code families Fam_c = ∪_{δ∈S_c} Fam(n,δ) coincide | **PROVED: Fam_+ = Fam_- ⇔ S_+ = S_-** (Fam(n,δ) for different δ are different subspace families). The dimension identity S_+ = S_- is EXACT in 11 pairs and OPEN in general. | Corollary W1 |

## 6. Corollaries (restated with hypotheses)

- **W1.** If (F) holds for G_1 and G_2 (same n), and N_1, N_2 are dual-containing with equal dimension, then the frame-union families coincide: both equal Fam(n, n − dim N). The twist c, the ring, and the split status do not enter.
- **W2.** For every R_c^{1×m} (any p odd, k, m, c ∈ {±1}) and every frame M, every CSS code D^⊥ obtained from a dual-containing submodule is an F_p-linear Euclidean CSS code with Hamming weight in frame coordinates. Conversely every such code arises. Therefore no Hamming-metric frame-CSS code from these rings has parameters beyond the standard F_p family for the same (n, r). **Scope:** Hamming weight in frame coordinates only. The Lee-type/Gray metric of Joshi et al. (QIP 2026) and homogeneous weights are NOT covered.
- **W3.** The frame-optimised parameters [[n, n−2r, d]] depend only on (n, r). (Standard CSS convention: d = min wt(D^⊥∖D).)

## 7. Relation to the project's ring (Theorem O1, Corollary O2)

- `mathematics/proofs/outer_twist_reduction.md`: for n even, c^n = 1, S = M_m(A_k), P ∈ GL_m with P² = I, S[x;Θ]/(x^n − 1) ≅ M_m(R), R = A_k[z;τ]/(z^n−1). The repository states this for m = 3; the proof uses only P ∈ GL_m, P² = I, P ∈ M_m(F_p). **Extension to general m: same argument with 3 replaced by m (PROVED by inspection; not separately re-checked by machine).**
- Corollary O2 (PROVED here, row argument): left ideals of M_m(R) correspond bijectively to left R-submodules of R^{1×m} via I ↦ {rows of elements of I} and N ↦ {X: all rows of X lie in N}. Proof: left multiplication by E_{ij} moves row j to row i; left multiplication by matrices with entries r ∈ R mixes rows through left R-combinations, which is closed in N.
- Hence the outer-twisted length-2 codes over M_m(A_k) (with Θ = Ad(P)∘τ_c) are exactly the left R-submodules of R^{1×m}, the module enumerated in Phases 13–15 with diagonal action.
- **Consequence for the earlier "product convention" caveat:** the enumerated objects are R-submodules of R^m with diagonal action, i.e. the M_m(R)-left-ideal objects by Corollary O2. The phrase "componentwise product ring" in earlier notes refers only to the ring product stored in the code; it is not the module action. The caveat that the closure applied only to a product convention is therefore WITHDRAWN. The project's own size is m = 3 (S = M_3(A_k)); the enumerations for m = 1, 2 are the corresponding smaller-matrix outer-twisted cases.
- **Remaining gap:** the project's size m = 3 has no complete enumeration. (3,2,3) c=+1 was stopped; the c=−1 zu-basis input was never generated. Theorem W (any m) does not need this enumeration for the Hamming-metric conclusion (W2), but the dimension sets S_± for m = 3 are not computed.

## 8. Corrections to earlier wording

- Phase 13: "multisets coincide in every tested case" is wrong (differ in five pairs). Dimension sets coincide. Corrected in place in `phase13_equivalence_analysis.md` and `phase13_independent_audit.md`.
- Phase 13 Theorem W statement omitted hypothesis (F). Corrected in Section 2 above.
- Phase 15 "Theorem W (any ring)": W's proof uses no ring structure. Corrected wording: the family depends only on (n, dim N) and on (F).
- Phase 14 B2 was labelled a proof sketch with a numerical correction. It now has a one-line proof: with e = (1+z)/2 and φ: R_+ → A_k, z ↦ 1, B(ea, eb) = ε(e·ab) = ½ ε_A(φ(a)φ(b)). B1: B(ea, fb) = ε(ef·ab) = 0. Both are exact identities. The numerical file `phase14_block_check.json` is reproduced identically, but it covers all pairs only for (p,k) = (3,2) and seeded random subsets for the other cases (labelled "random subset" in the file).
