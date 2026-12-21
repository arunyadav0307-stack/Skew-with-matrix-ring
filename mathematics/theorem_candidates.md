# Theorem candidates and status

Labels: **PROVEN** (proof in `mathematics/proofs/`), **COMP** (computationally verified, not a proof), **CONJ** (conjecture), **OBS** (numerical observation), **LIT** (literature claim not re-verified here).

| ID | Statement | Status | Where |
|---|---|---|---|
| T0 | Jitman et al. Example 2.1: x^6 − 1 = (x+1)^3(x+2)^3 = (x²+ux+2)^3 in (F_3+uF_3)[x;Θ_{id,2}] | COMP (exact computation) | `computations/python/paper1_example_check.py` |
| T1 | Lemma C: x^n − λ central in S[x;Θ] iff Θ^n = id and λ ∈ Z(S). Corrects Jitman et al. Prop. 2.2 for non-commutative coefficient rings. | PROVEN (and a counterexample witness is COMP) | `proofs/`, `algebraic_framework.md §3` |
| T2 | Theorem R: for inner Θ = Ad(Q), Q^m = 1, m dividing n, z = Q^{-1}x gives S[x;Θ]/(x^n−λ) ≅ S[t]/(t^n−λ); codes are monomially equivalent to ordinary codes; Euclidean duals transform compatibly. | PROVEN; ring-iso and dual transfer COMP | `proofs/pilot_reduction_proof.md` |
| T3 | Corollary R1: the pilot (P = diag(1,−1,1), λ=1, n even) gives no new codes beyond ordinary cyclic codes over M_3(A_k). | PROVEN (from T2) | `algebraic_framework.md §4` |
| T4 | Prop O: Ad(Q)∘τ_c with c ≠ 1 is not inner. | PROVEN | `algebraic_framework.md §2` |
| T5 | dim S^{Ad P} = 5k. | PROVEN (Lemma 2); COMP for k ≤ 2 | `proofs/` |
| T6 | Theorem R, Hermitian version. | CONJ (open OQ2) | — |
| C1 | **Candidate new direction.** Classify skew codes over S = M_3(A_k) with outer Θ = Ad(P)∘τ_c (or Θ = τ_c), i.e. the matrix-ring analogue of Jitman et al.'s Θ_{θ,β}-twists (Paper 1, Sec. 4), with λ ∈ Z(S)^Θ and n a multiple of ord Θ. | CONJ (research question) | `open_questions.md` |
| C2 | For k = 2 and Θ = τ_{−1} (c = −1, p odd, involution), λ = 1, n = 2: the quotient ring S[x;Θ]/(x²−1) is not isomorphic to S[t]/(t²−1) as S-algebras-with-central-z (to be tested: is there a central z with z²=1 and S-linear splitting?). | CONJ — test first computationally | `open_questions.md` |
| C3 | Dual-containing (C^⊥ ⊆ C) outer-twisted codes give quantum codes [[mn,2K−mn,d]] with d computed exactly by MacWilliams for small cases. | CONJ (depends on C1) | — |
| O1 | Joshi et al. Table 4 parameters for k=2, n=2 (e.g. [12,8,4]_27) can be checked by constructing the Gray image and running MacWilliams on the dual of dimension 4. | OBS (planned, Phase 6–7) | — |
| L1 | Joshi et al. Theorem 16: [[3kn,2K−3kn,d_H]]_27 quantum codes. | LIT — audit issues A2–A4 | `audit/unresolved_issues.md` |
