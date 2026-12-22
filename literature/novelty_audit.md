# Novelty audit (Phase 2) — decision: NO-GO for the proposed pilot; conditional GO for an outer-twist direction

Scope and limits: first-pass audit from 9 web searches plus full reading of the two source papers. See `literature/search_log.md`. A complete audit (zbMATH/MathSciNet, Google Scholar, citation chasing) is still required before any manuscript claim.

## 1. What the project proposed
Skew-constacyclic codes over S = M_3(A_k), A_k = F_p[u]/(u^k), with Θ = Ad(P), P = diag(1,−1,1), λ = 1, n = 2 first; quantum codes via CSS and Gray maps.

## 2. Mathematical finding that decides the pilot
**Theorem R / Corollary R1** (see `mathematics/algebraic_framework.md`): because Θ = Ad(P) is inner with P² = I, the element z = P^{-1}x is central, z² = x² when n = 2, and the skew quotient S[x;Θ]/(x²−1) is isomorphic to the ordinary ring S[z]/(z²−1). Codes correspond up to a coordinate-wise monomial change, preserving Hamming weights and Euclidean duality. **The pilot therefore adds no new code family.** This was verified numerically (`results/pilot/pilot_results.json`).

## 3. Classification of contributions (required categories)
| Candidate contribution | Category | Justification |
|---|---|---|
| "Skew-constacyclic codes over M_3(A_k) with inner twist Ad(P), λ=1, n=2" | **A. Already established (by reduction to cyclic codes over M_3(A_k))** | Corollary R1; the ordinary cyclic theory over M_3(A_k) is in Joshi et al. 2026 (p ∤ n) and Islam–Prakash–Bhunia 2024 (k=1). |
| Same with general inner Ad(Q), λ central | A | Theorem R, same argument. |
| Correction of Jitman et al. Prop. 2.2 for non-commutative coefficients (λ must be central) | B. Minor correction / extension | Lemma C; no effect on the commutative results of Paper 1. |
| Monomial/CSS transfer of Joshi et al. dual-containing results under the inner twist | A | Follows from Theorem R. |
| Skew codes over M_m(A_k) with **outer** twist Θ = Ad(P)∘τ_c (c ≠ 1) | **C. Potentially novel, unverified** | Not inner (Prop O), so Theorem R fails. The closest published work we found treats (i) skew codes over commutative chain/non-chain rings (Jitman et al.; Prakash et al.) and (ii) untwisted cyclic codes over M_3(A_k) (Joshi et al.). The combination "outer twist on the matrix coefficient ring + Gray map + CSS" was not found in our search. **Not yet established: search incomplete.** |
| Full classification of such codes and their duals for k = 2 (analogue of Jitman et al. Sec. 4 over M_3(A_2)) | C → D if it works | Would be the matrix analogue of Paper 1's e = 2 classification. |
| Quantum codes from dual-containing outer-twisted codes with exact distances | C (D if new parameters beat tables) | Needs MinT/codetables comparison (Phase 9). |

**Overall: NO-GO for the pilot as a novelty claim. Conditional GO for direction C1 (outer twist), subject to: (i) a systematic literature check; (ii) a proof that the outer-twisted quotient is not reducible to ordinary cyclic codes (computational test C2 first); (iii) exact computations.**

## 4. Risks noticed in the source papers (affect any "new" claim built on them)
See `audit/unresolved_issues.md` items A1–A6. Most important: Joshi et al.'s Gray-image F_27-linearity and their reversed-inner-product dual-containment argument (A2, A3). If these fail, the published quantum-code table is not supported by the text.

## 5. Recommended next steps before any novelty claim
1. Full search for "skew" AND ("matrix ring" OR "M_n(") in zbMATH, MathSciNet, Google Scholar, arXiv (cs.IT, math.RA).
2. Search for twisted/outer-automorphism codes over matrix rings (Oggier–Solé line; Alahmadi–Solé line).
3. Test C2 computationally (k=2, c=−1, n=2): decide whether S[x;τ]/(x²−1) splits.

## Addendum (session 2): outer-twist reduction
- New reduction: for n even, c^n = 1, Θ = Ad(P)∘τ_c, S[x;Θ]/(x^n−1) ≅ M_3(R), R = A_k[z;τ_c]/(z^n−1) (Theorem O1, `mathematics/proofs/outer_twist_reduction.md`; computed for seven cases). Codes = left R-submodules of R^3 (Corollary O2).
- Structure: for n = 2, p odd, R is semilocal with J(R) = uR and R/J ≅ F_p×F_p; not local (so not a chain ring); noncommutative for k ≥ 2.
- Novelty assessment: the reduction is a matrix-lift of a skew-constacyclic quotient over the chain ring A_k (Jitman et al. / Dinh et al. framework) combined with the M_3(A_k) setting (Joshi et al.). Category: **B/C (combination of known layers, potentially new as a combined object; not established)**. Not a proof of novelty. The literature search remains incomplete.
- Distinctness from earlier work: Theorem O1 is not a collapse to commutative coefficients (R noncommutative for k ≥ 2 with c ≠ 1), unlike the inner-twist case (Theorem R) and unlike the odd-n collapse in arXiv:1504.07831 Thm 4.4 (snippet).
- Decision: continue the outer-twist direction only as a *structure* result; do not claim quantum codes or distance results from it yet.

## Addendum (session 3): quantum-code novelty
- The CSS-from-skew-codes-over-non-chain-rings method is established in the literature (Prakash–Verma–Singh QIP 2023; Verma–Prakash–Singh ACCT 2020; AIMS AMC 2021 on F[v]/(v²−1)-type rings; snippets only).
- Our computed quantum codes come from F_p-linear submodules of R^m in F_p coordinates, using a socle-form duality (Proposition D, `mathematics/proofs/outer_twist_duality.md`). They are valid qudit CSS codes under the stated coordinate choice, but:
  (i) parameters depend on the coordinate change (robustness data: different parameter multisets for different congruence choices) — no intrinsic distance;
  (ii) skew (c = −1) and untwisted (c = 1) families give identical CSS parameter multisets in every tested seed → no twist effect detected;
  (iii) parameters are small (d ≤ 2 in most cases) and have not been compared with any table.
- Assessment: category **A/B** for the quantum direction (method known; the new ring is an unexplored instance but yields no computed advantage). NOT a novelty claim.
