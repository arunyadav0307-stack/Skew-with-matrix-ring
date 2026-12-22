# Phase 17 — Outer twist (c = ±1) under the Lee/Gray metric

Scope: Θ_c = Ad(P) ∘ τ_c on S_k = M_3(F_3[u]/u^k), P = diag(1, −1, 1), τ_c(u) = cu, k ∈ {2, 3}. Gray maps: θ (Joshi §2.1) and φ (Joshi §6.2, φ_2 for k = 2, φ_1 for k = 3). Implementation: `computations/python/phase17_outer_twist.py`, output `results/outer_twist/phase17_outer_twist.json`.

## 1. Results at a glance

| Question | Outcome (c = +1) | Outcome (c = −1) | Control (Θ = id) | Status |
|---|---|---|---|---|
| Θ_c multiplicative, Θ_c² = id | yes | yes | — | EXACT (3,000 random tests per k, 0 failures) |
| Θ_c is a Gray (φ-Hamming) isometry, weight ≤ 2 symbol vectors | **no** | **no** | yes | EXACT (exhaustive on all symbol vectors of weight ≤ 2: 10,296 for k=2, 24,570 for k=3) |
| G Θ_c G^{-1} is F_27-monomial | **no** | **no** | yes | EXACT (block test) |
| Random weight changes (3,000 random y, k=2) | 898 | 984 | 0 | SAMPLED |
| Random weight changes (3,000 random y, k=3) | 1,226 | 1,234 | 0 | SAMPLED |
| Twisted cyclic length-2 codes, same generators: parameters | inconclusive | inconclusive | — | SAMPLED (see §4) |

## 2. The smallest counterexample to Gray isometry

For both c, the first failing vector in the exhaustive weight ≤ 2 search is the symbol vector y with a single nonzero F_27 symbol in position 0 equal to w² (coordinate 2 of the flat vector equal to 1). Its Hamming weight is 1 and the weight of G Θ_c G^{-1} y is 3. Since weight 1 is the minimum nonzero weight, this is the smallest counterexample in weight terms, and it is exact. The identity control passes on the same vector and on all 10,296 (k = 2) and 24,570 (k = 3) test vectors.

Consequence (PROVED from the EXACT check plus the definition of the Gray weight): **neither Θ_+1 = Ad(P) nor Θ_{−1} = Ad(P)∘τ_{−1} is an isometry of the Lee-type weight of Joshi et al.** Consequently a Θ-twisted code's Lee weight distribution need not equal that of the code obtained by replacing Θ with id, and the Hamming-metric parameters of the Gray image of a twisted code cannot be read off from the untwisted case.

The sign change Ad(P) flips the sign of the (1,2), (2,1), (2,3), (3,2) entries of a matrix. Under the Gray map these sign changes mix F_27 symbols with Frobenius twists that the monomial structure does not absorb, which is what the block test shows.

## 3. Lengths at which outer-twisted codes exist

Θ_c has order 2 (EXACT, §1), and Lemma C (recorded as proved in the Phase 1–16 project record; not re-derived in Phase 17) gives: x^n − λ is central in S[x; Θ] iff Θ^n = id and λ ∈ Z(S). So a Θ_c-twisted cyclic code of length n is defined by Theorem O1 only for **even n**. Length n = 1 is therefore not a valid outer-twisted setting. This matters for the Lee analysis: the untwisted n = 1 results in `phase17_theorem15_verification.md` say nothing about outer-twisted codes.

## 4. Length-2 twisted codes (SAMPLED, inconclusive)

Shift for n = 2: T(c_0, c_1) = (Θ(c_1), Θ(c_0)) (derived from x·(c_0 + c_1 x) = Θ(c_0) x + Θ(c_1), with x² = 1). A twisted cyclic code is a left S-submodule of S² closed under T. Generators: 150 sparse random pairs per k, identical for the three families (Θ = id, c = +1, c = −1). Closure computed exactly over F_3; minimum Lee weight computed by exhaustive enumeration only when dim ≤ 12.

- Most sampled codes have dimension 36 (the whole space) or 0. Only 5 (k = 2) and 2 (k = 3) of the 150 codes per family had dimension ≤ 12 and could be enumerated.
- Enumerated minimum Lee weights were 1 or 2 in every case.
- Paired differences between families on the enumerated codes: 0 (k = 2 and k = 3).

Interpretation: this sample cannot distinguish c = +1 from c = −1 or from the untwisted control on the Lee parameters. It does not show that the parameters are equal; it shows only that no difference appeared among the few small codes sampled. **Status: inconclusive.** A proper answer needs the structural reduction in `phase17_m3_classification.md` §3 (B-submodules of B^{3n} with a twisted-invariance condition) followed by exhaustive enumeration, which is NOT COMPLETED in Phase 17.

## 5. Answer to the brief's question

- *Does the outer twist change the Lee/Gray parameters?* At the level of the weight: **yes, the twist is not a Lee isometry** (EXACT, §2). For specific codes: **not established** (§4 inconclusive). The twist does not preserve the Lee-weight function, so it cannot be assumed to preserve Lee parameters.
- *Are c = +1 and c = −1 different under the Lee metric?* Both fail the isometry test at the same vector. Sampled weight-change counts differ slightly (898 vs 984; 1,226 vs 1,234), which shows that c = −1 is not a rescaled copy of c = +1 on the Gray side. The difference is SAMPLED evidence only.
- The brief's classification labels A–F (outcome categories for the c = −1 vs c = +1 comparison) are not reproduced in this document: their definitions were not preserved in the session record used for Phase 17. This document reports the outcomes above under the explicit labels they have here, and makes no claim beyond them.

## 6. Limits

- No claim about Hamming-metric CSS codes from the outer twist (the Phase 16 Hamming results are not transferred; see the Phase 17 rule against automatic transfer).
- No weight-preservation ⇒ duality claim is made.
- The isometry failure is for the Gray map of Joshi et al. at the stated normalisation; a different Lee-type map could behave differently. Not tested.
