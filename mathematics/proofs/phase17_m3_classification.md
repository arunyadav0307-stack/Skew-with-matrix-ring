# Phase 17 — m = 3 (matrix size 3) classification: structural reduction and what is computed

Scope: S_k = M_3(B), B = F_3[u]/u^k, k ∈ {2, 3}. Here "m = 3" is the matrix size of the Joshi et al. setting, S = M_3(A_k).

Relation to the Phase 13–16 enumerations (corrected in Phase 17). The Phase 15 objects are R_c = A_k[z;τ_c]/(z² − 1), with R_c-submodules of R_c^m enumerated for m the matrix size (`computations/python/phase15_ring_export.py`: dim_F_p R_c = 2k, dim R_c^m = 2km). By Theorem O1 and Corollary O2 these are left ideals of M_m(R_c) ≅ S[x;Θ]/(x²−1), i.e. outer-twisted cyclic codes of length n = 2 over M_m(A_k). The Phase 15 exact runs cover m ≤ 2 for the (p,k) cases listed there; the m = 3, n = 2 case is the open gap recorded in Phase 16 (the (3,2,3) run is incomplete). The Phase 13–15 objects are NOT the product ring R^m, the caveat that said so was withdrawn in Phase 16.

The objects in this document are different: untwisted cyclic codes of length n over M_3(B) (n = 1 here). They are not the Phase 15 R_c objects and are not used to fill the Phase 15 gap.

## 1. Structural reduction (PROVED)

**Lemma M′ (rows).** Let 𝓜 = M_{3×m}(B) with the left action of S = M_3(B). Then N ↦ L_N = {X ∈ 𝓜 : every row of X lies in N} is a bijection from the B-submodules N ⊆ B^{1×m} onto the left S-submodules of 𝓜.

*Proof.* Same argument as Lemma M in `phase17_gray_map_audit.md` §5: for X ∈ L_N, X = Σ_i E_ii Z_i with Z_i ∈ L having row i equal to row i of X, and E_ii Z_i ∈ L. The reverse inclusion is by definition. For a left submodule L, N_L := span of rows of elements of L is a B-submodule, and L = L_{N_L}. ∎

**Corollary (cyclic codes).** The left S-module S^n is identified with 𝓜 = M_{3×3n}(B) by concatenating the n column blocks (c_0 | c_1 | … | c_{n−1}). Left S-submodules of S^n ↔ B-submodules of B^{1×3n}.

**Untwisted cyclic codes.** The cyclic shift is right multiplication by the block permutation Π_n (cyclic on the n blocks of three columns). It commutes with the left S-action. So untwisted cyclic left codes of length n ↔ B-submodules N ⊆ B^{1×3n} with N·Π_n = N. (PROVED.)

**Outer-twisted cyclic codes (c = ±1, n even).** The twisted shift T is Θ-semilinear: on [c_0|…|c_{n−1}] it sends X to P · τ_c(X) · Q_n with Q_n = Π_n · diag(P, …, P) (using P^{−1} = P). Row i of T(X) equals p_i · τ_c(row_i X) · Q_n, so (since row signs do not change a span) L is T-invariant iff τ_c(N)·Q_n = N. Here T² = id, so "⊆" is equality. (PROVED; the sign step uses only that N is a span.)

Consequence: **the m = 3 classification of cyclic codes over M_3(B) with the Lee-type maps reduces to finite linear-algebra problems over B-submodules of B^{1×3n}.** This is structural and not a computation.

## 2. Computed (EXACT, n = 1)

For n = 1, Π_1 = I and the twist is not defined (n must be even for Θ_c ≠ id, §Lemma C). Hence the n = 1 case is the untwisted, unconstrained case:

| k | B-submodules of B^3 = left ideals of S_k | right ideals | dual-containing left (C^⊥ ⊆ C in S) | dual-containing right | T15 holds (left / right) |
|---|---|---|---|---|---|
| 2 | 445 | 445 | 28 | 418 | 3 / 3 |
| 3 | 5,776 | 5,776 | 28 | 5,358 | 4 / 4 |

Source of numbers: `phase17_theorem15_n1.json` (left, right, T15 tallies), `phase17_convention_robustness.json`. Dual-containing counts are the (True,…,True)+(False,False,True) and (False,True,True)+(True,True,True) cells of the tallies (EXACT, combinatorial). The lattice sizes are EXACT (enumerated by containment-pruned BFS; the k = 3 enumeration took ≈5 min).

The left/right asymmetry is EXACT and noteworthy: for right ideals φ(C) is F_27-linear in every case tested (445/445 and 5,776/5,776), while for left ideals only 3 (k = 2) and 4 (k = 3) of the images are F_27-linear. Theorem 14 of the source claims F_27-linearity without a side condition.

## 3. Not computed (NOT COMPLETED)

- Cyclic codes of length n ≥ 2 over M_3(B): the reduction in §1 applies, but B-submodules of B^{3n} for n = 2, k = 2 (B^6, dimension 12 over F_3) were not enumerated.
- Outer-twisted m = 3, n = 2 codes, which are exactly the open Phase 15/16 gap (the (3,2,3) case): the condition τ_c(N)Q_2 = N on B^6 was derived but not enumerated. This is a possible alternative route to the gap, not yet executed; the Phase 15 C enumerator (fixed ring R_c, dimension 2km) was not rerun in Phase 17.
- Gray/Lee minimum distances of m = 3 codes beyond the sampled runs in `phase17_outer_twist_lee_metric.md`.
- Any classification up to monomial equivalence, or any Hamming-metric m = 3 statement.

## 4. Assessment (what m = 3 does and does not show)

- At n = 1 the m = 3 case is finite and fully classified as a lattice (445 and 5,776 ideals). The Joshi Theorem-15 claim already fails there (`phase17_theorem15_verification.md`). Structurally: at n = 1 the relevant objects are B-submodules of B^3, and the Gray map does not respect the containment that the claim needs.
- The Phase 16 Hamming statements about frame-CSS codes are not transferred to the Lee/Gray metric and are not used here.
- The m = 3, n = 2 outer-twisted case (the Phase 15/16 gap) is not settled by anything in this document.
- Data from m ≤ 2 are not used for m = 3. The classification of m = 3 for n ≥ 2 is OPEN.

## 5. Reproducibility

`python computations/python/phase17_theorem15_check.py` (enumerates both lattices and computes the tallies), `computations/python/phase17_gray_verify.py` (model checks). Tests: `computations/tests/test_phase17.py::test_B_submodule_count_k2` and the Theorem-15 test.
