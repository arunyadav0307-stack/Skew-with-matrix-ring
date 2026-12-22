# Phase 7 Final Report — homogeneous weight, Gray map, quantum no-go, novelty gate

Written in Phase 16 from the existing Phase 7 records. No Phase 7 computation was re-run here except through the regression suite.

**Status label: POTENTIAL NOVELTY NOT ESTABLISHED.**

## Question

Can the F_3-linear homogeneous (Honold-type) weight on R^m, with a Gray-type isometry to F_3^N, produce CSS quantum codes from the outer-twisted and untwisted rings with parameters beyond the classical family, and is there a novelty claim?

## Results by step (labels as in the Phase 7 records)

| Step | Result | Status | Record |
|---|---|---|---|
| 1. Annihilator duality | Frobenius lemma; A(N) = N^B; double annihilator; CSS compatibility through the σ-form B_σ. Intrinsic B is asymmetric for c = −1, k = 2. | PROVED | `mathematics/proofs/annihilator_duality.md` |
| 2. Homogeneous weight | Definition; axioms w(0)=0, unit invariance, positivity, symmetry; H1 and H2 checked by computation. Not GL_m(R)-invariant (computed). | PROVED (axioms); COMPUTED (H1, H2) | `mathematics/proofs/homogeneous_weight_gray.md`, `phase7_weight_gray.py` |
| 3. Gray map | Explicit F_3-linear isometry R → F_3^18 with Hamming weight 12·w, exact on all 81 elements, both c. Averaging obstruction (D = 4t, L = 6tm) proved. Scale t = 1 excluded by MacWilliams for m ≤ 6; t = 2 excluded at m = 1. | EXACT (iso); PROVED (obstruction) | `phase7_gray_iso_t3.py`, `phase7_gray_verify.py`, `phase7_gray_obstruction.py`, `phase7_gray_macwilliams_Rm.py` |
| 4. Classical codes | (dim, d_h) statistics for m = 1, 2; supports identical for c = ±1; no invariant advantage. | COMPUTED | `phase7_*` |
| 5. Quantum no-go | Theorem Q: no F_3-linear homogeneous-Gray CSS code beats the classical family for t ≥ 2 (all m) and for t = 1 (m ≤ 6). | PROVED (for the homogeneous isometry only) | `homogeneous_weight_gray.md` |
| 6. Literature comparison | Joshi, Patel, Prakash (QIP 25:207, 2026) read in full text: untwisted cyclic codes over M_3(A_k), Lee-type Gray map θ into F_{p³}^{3k}, Theorem 15 (φ(C^⊥) = φ(C)^⊥). Theorem 15 not verified. | READ (Theorem 15 not verified) | `literature/novelty_gate_phase7.md` |
| 7. Novelty gate | NOT PASSED. Ranked directions; recommended a general Frobenius-ring Gray/CSS no-go and characterisation. | — | `literature/novelty_gate_phase7.md` |

## Assessment

- Theorem Q excludes only F_3-linear homogeneous isometries. Joshi et al.'s Lee-type map is a different metric and is not excluded. Phase 13–16 later showed that the Hamming-metric frame route is classical (Theorem W, Corollary W2), but that does not cover the Lee-type metric.
- The gate for novelty was not passed: the comparator (Joshi et al.) covers the untwisted setting, and the twisted case is outside its paper, but the Lee-type analysis for the twisted case has not been done.

## Limitations

- Theorem Q is for the homogeneous isometry only.
- Joshi Theorem 15 is not verified.
- Literature items other than Joshi et al. were read at search or abstract level only.
- No Magma or Sage run.

## Decision carried forward

The Phase 7 label is POTENTIAL NOVELTY NOT ESTABLISHED. The Session 3 decision (`audit/session3_final_report.md`) is OPEN — ADDITIONAL MATHEMATICS REQUIRED. No manuscript is recommended.
