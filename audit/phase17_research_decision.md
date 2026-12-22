# Phase 17 — Research decision

## Decision

**THEOREM 15 CORRECTED OR REFUTED**

Theorem 15 of Joshi, Patel, Prakash (QIP 25:207, 2026), which claims φ(C^{R⊥}) = φ(C)^{R⊥} for cyclic codes over S = M_3(F_3[u]/u^k) with the Gray maps φ_1 (k = 3) and φ_2 (k = 2), is **refuted** at length n = 1 (in scope: 3 ∤ 1). The refutation is exact for the equality claim: at n = 1 only 3 of 445 left ideals (k = 2) and 4 of 5,776 left ideals (k = 3) satisfy it. The containment φ(C^{R⊥}) ⊆ φ(C)^{R⊥} fails for 442 of 445 left ideals (k = 2) and for the generated left ideal C = S·a of an explicit witness pair (k = 2). The failure persists under the opposite cyclic-algebra presentation and under the Euclidean and θ variants of the test.

Documents: `mathematics/proofs/phase17_theorem15_verification.md`; data `results/outer_twist/phase17_theorem15_n1.json`, `phase17_theorem15_witness.json`, `phase17_convention_robustness.json`.

## Why this option

The brief asks for exactly one option. The refutation is the strongest result with full verification:

- It is exact (finite enumeration over all left and right ideals at n = 1 for k = 2 and k = 3, plus an explicit witness recomputed in two independent ways: d-coordinates and the matrix form Ψ).
- It falsifies a stated theorem, which the source does not prove (the k = 2 proof is inverted in its logic, and k = 3 is "similarly").
- It bears directly on the source's Gray-map CSS route, which depends on the φ-level duality that Theorem 15 supplies.

## Why not the other options

- **NEW LEE/GRAY-METRIC QUANTUM ADVANTAGE FOUND:** No quantum code was constructed or compared in Phase 17. Not met.
- **GRAY-METRIC FAMILY COLLAPSE PROVED:** Not proved. Only the Morita reduction and n = 1 counts exist; no family-level collapse was shown for n ≥ 2.
- **RESTRICTED NEW RESULT FOUND:** The outer twist is shown not to be a Gray isometry (EXACT), and the Morita reduction is proved. These are real but secondary; the decisive Phase 17 outcome is the refutation.
- **OPEN — ADDITIONAL MATHEMATICS REQUIRED:** Partly true for the outer-twist Lee analysis at n ≥ 2 and for m = 3 beyond n = 1. Those questions stay open (recorded below), but they do not change the decision on Theorem 15, which is settled at n = 1.
- **NO VIABLE CONSTRUCTION FOUND:** Not chosen. The refutation is a statement about the source's theorem. The outer-twist Lee analysis and the structural m = 3 reduction are not a finished "no construction" verdict.

## What the decision does not claim

- It does not say that the source's quantum codes (Theorem 16, Table 4) are invalid. Their parameters were not checked, and their CSS route may fail or succeed for reasons outside n = 1 classical duality. This must be verified separately.
- It does not claim a new quantum code, a new quantum advantage, or a novelty result. Literature novelty of the refutation is not established (`audit/phase17_literature_and_novelty_gate.md`).
- It does not transfer Phase 16 Hamming conclusions to the Lee/Gray metric, and it does not infer weight preservation ⇒ duality.
- It does not treat m = 3 as solved from m ≤ 2 data. The m = 3 results here are n = 1 only.

## Answers to the brief's required final-report items

1. **Gray-map properties verified:** θ and φ are F_3-linear bijections of S_k onto F_27^{3k} (k = 2, 3); Ψ: S_k → M_3(F_3[u]/u^k) is a multiplicative F_3-linear bijection (k = 2, 3), so the cyclic algebra is M_3(F_3); Θ_c is a multiplicative involutive automorphism. All EXACT.
2. **Theorem 15 status:** REFUTED at n = 1 (k = 2, 3), EXACT; smallest witness found (k = 2) has total d-block weight 5, minimality not proved (restricted b-search); no tested convention rescues it.
3. **Does the outer twist change Lee/Gray parameters?** Θ_c (c = ±1) is not a Gray isometry (EXACT: smallest counterexample is a weight-1 symbol vector mapping to weight 3). Whether specific code parameters change: **not established** (sampled length-2 codes inconclusive).
4. **m = 3 status:** Structural reduction to B-submodules of B^{3n} is PROVED. Exhaustive n = 1 classification done (445 and 5,776 left ideals). n ≥ 2 classification: OPEN, not computed.
5. **Strongest valid result:** Joshi et al. Theorem 15 is false at n = 1 (k = 2, 3), with an explicit verified counterexample for k = 2.
6. **Novelty status:** Not established against the literature. No new quantum code. No novelty claim.
7. **Files and tests:** see the Phase 17 file list in the final report; `computations/tests/test_phase17.py`.
8. **Git status:** to be recorded at commit time.

## Open items carried forward (not part of the decision)

- The Phase 15/16 open gap, m = 3 with n = 2 outer-twisted codes (R_c-submodules of R_c^3, k = 2, dimension 12): unresolved. The structural route B-submodules of B^6 with τ_c(N)Q_2 = N is a candidate, not executed.
- Verify the source's Table 4 quantum codes independently, starting from the n = 1 failure.
- Full read of arXiv:2602.18255 and a check for any Joshi et al. erratum.
- Determine whether the failure of φ-level duality persists for cyclic codes of length n ≥ 2 (the refutation does not depend on this).
