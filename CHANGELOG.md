# Changelog

All notable research-record changes, newest first. Earlier phase history is preserved; nothing is deleted.

## [phase-17-lee-gray-audit] — Joshi et al. Gray map and Theorem 15
### Added
- `mathematics/proofs/phase17_gray_map_audit.md` (Gray maps θ, φ; isomorphism Ψ to M_3(F_3[u]/u^k); Morita Lemma M; labels).
- `mathematics/proofs/phase17_theorem15_verification.md` (Theorem 15 REFUTED at n = 1, k = 2, 3; witness; convention robustness).
- `mathematics/proofs/phase17_outer_twist_lee_metric.md` (outer twist is not a Gray isometry; length-2 sampling inconclusive).
- `mathematics/proofs/phase17_m3_classification.md` (structural reduction to B-submodules of B^{3n}; n = 1 counts 445 / 5,776; open m = 3, n = 2 gap).
- `audit/phase17_literature_and_novelty_gate.md`, `audit/phase17_research_decision.md`.
- Scripts: `computations/python/phase17_gray_model.py`, `phase17_gray_verify.py`, `phase17_theorem15_check.py`, `phase17_theorem15_witness.py`, `phase17_convention_robustness.py`, `phase17_outer_twist.py`.
- Tests: `computations/tests/test_phase17.py` (18 tests).
- Results: `results/outer_twist/phase17_gray_verify.json`, `phase17_theorem15_n1.json`, `phase17_theorem15_witness.json`, `phase17_convention_robustness.json`, `phase17_outer_twist.json`.

### Decision
- THEOREM 15 CORRECTED OR REFUTED: Joshi et al. Theorem 15 is false at n = 1 (k = 2, 3). Only 3/445 (k = 2) and 4/5,776 (k = 3) left ideals satisfy the claimed equality; the explicit k = 2 witness has a·b = 0 and nonzero Gray pairing.

### Notes
- Outer twist Ad(P) and Ad(P)∘τ_{-1} are not isometries of the Joshi Gray weight (exact, weight-1 counterexample).
- The Phase 13–15 enumerations are of R_c-submodules (length 2) via Corollary O2; the Phase 17 m = 3 n = 1 counts are a different family.

## [phase-16-final-report] — session 3 closure
### Added
- `audit/session3_final_report.md` (15-section Session 3 final report; status POTENTIAL NOVELTY NOT ESTABLISHED; decision OPEN - ADDITIONAL MATHEMATICS REQUIRED).
- `audit/session3_claims_register.md` (39 claims with status labels, evidence, scope, limitation).
- `audit/phase16_enumeration_audit.md` (answers to the six enumerator-audit questions; coverage table; limitations).
- `audit/phase7_final_report.md` (Phase 7 final report, label POTENTIAL NOVELTY NOT ESTABLISHED).
- `mathematics/proofs/phase16_theorem_W_scope.md` (Theorem W with the omitted hypothesis F(G) != empty added; Lemma G; scope table; Corollary O2; corrections).
- Scripts: `computations/python/phase16_audit_inputs.py` (independent matrix-level audit), `phase15_ring_checks.py`, `phase16_gram_lemma.py`.
- Tests: `computations/tests/test_phase16.py` (7 tests).
- Results: `results/outer_twist/phase15_ring_checks.json`, `phase16_matrix_audit.json` (12 cases, n <= 8), `phase16_gram_lemma_check.json` (22 inputs).

### Corrected
- Phase 13 equivalence analysis and independent audit: "multisets coincide" annotated as wrong (sets coincide; multisets differ in five pairs). Original text kept, correction marked in place.
- Theorem W: hypothesis F(G) != empty stated (satisfied: det G = 1 by Lemma G).
- Phase 15 "product convention" caveat withdrawn: the enumerated diagonal-action R-submodules are the M_m(R)-left-ideal objects (Corollary O2). The open gap is m = 3 (project size), not the convention.
- Phase 14 B2 now has a one-line proof; the block-check JSON reproduced byte-for-byte (exhaustive only for (3,2)).

### Verified
- Phase 15 enumerator outputs for (3,3,2) reproduced byte-for-byte (both twists, summaries and certificates for dims 6, 7).
- Phase 15 exact counts JSON regenerated identically from committed summaries.
- Matrix-level audit agrees with C counts for (3,2,1), (3,3,1), (5,2,1), (5,3,1), (3,4,1), (3,2,2), both twists.

### Not completed
- (3,2,3) (both twists): not completed. Project size m = 3 is not enumerated.
- Frobenius p = 7, 11, 13, 17, 19: committed output not re-run.
- Joshi et al. Theorem 15 (k = 2, 3): not verified. Lee-type CSS analysis of the outer twist: OPEN.

## [phase-15-decision] — 2026-12-22 (session 6)
### Added
- `mathematics/proofs/phase15_exact_gap_336.md` (exact algebra; exhaustive c=-1 search at (3,3,2); generalisation; p mod 4 conjecture).
- `mathematics/proofs/phase15_independent_verification.md` (C vs Python enumerators; basis invariance; duality symmetry; brute-force certificate).
- `mathematics/proofs/phase15_claim_G_reassessment.md` (Theorem W re-derived; Corollaries W1-W3; Claim G status).
- `audit/phase15_final_research_decision.md` (decision and corrections K1-K7; final report items).
- Scripts: `phase15_ring_export.py`, `phase15_basis_uz.py`, `phase15_enum.c`, `phase15_enum_python.py`, `phase15_generalise.sh`, `phase15_frobenius_c.py`, `phase15_collect.py`, `phase15_verify_certificate.py`; tests `computations/tests/test_phase15.py` (6 tests).
- Results: `results/outer_twist/phase15_*` (inputs, enumeration summaries, Python cross-check, Frobenius S-values, exact counts JSON, certificate check).

### Key results
- EXACT COMPUTATION: at (3,3,2), c=-1 has no dual-containing left submodule of dimension 6 or 7; proper dual-containing dimensions {8,9,10,11} with multiplicities {1,8,18,8}; c=+1 identical.
- Corrections: Phase 13 claim that dimension multisets coincide in every tested case is WRONG (differ at (3,4,1), (5,2,2), (3,5,1), (3,6,1), (5,4,1)); dimension sets coincide.
- Decision: NO VIABLE CONSTRUCTION FOUND - CLOSE CURRENT LINE (every ring-based CSS code is classical; families depend only on (n, dim N)).

## [phase-14-frobenius] — 2026-12-21 (session 6)
- c=+1 Frobenius reduction (R_+ = A_k x A_k): `mathematics/proofs/phase14_c1_frobenius.md`; exact S(k,m); (3,3,2) gap for c=+1. Scripts `phase14_*.py`; tests `test_phase14.py` (3). See Phase 15 for the exact c=-1 resolution.

## [phase-13-audit] — 2026-12-21 (session 6)
### Added
- `mathematics/proofs/phase13_independent_audit.md` (independent audit of Phase 12; exact vs sampled status).
- `mathematics/proofs/phase13_equivalence_analysis.md` (Theorem W frame-orbit theorem; canonical monomial invariant; four extra ideals; candidate statement evaluation).
- `audit/phase13_novelty_gate.md` (literature status with verification levels; gate; decision C).
- `audit/phase13_corrections_phase12.md` (corrections to Phase 12; Phase 12 files unchanged).
- Scripts: `phase13_ring_independent.py`, `phase13_isotropic.py`, `phase13_orbit_check.py`, `phase13_equivalence.py`, `phase13_tuple_separation.py`, `sympy_free_det.py`; tests `computations/tests/test_phase13.py`.
- Results: `results/outer_twist/phase13_*.json`.

### Key results
- Theorem W (PROVED, Witt's extension theorem): for a dual-containing ideal N, the CSS duals over all frames are exactly the totally isotropic subspaces of dimension n − dim N. The frame-optimised family depends only on (n, dim N); twist and splitting are invisible.
- EXACT: the maximum d over each isotropic family is computed for n = 4, 6, 8 (p = 3, 5); all Phase 12 sampled maxima equal the exact maxima.
- EXACT: the four extra nonsplit c=−1 ideals at (3,4,1) give codes monomially equivalent to c=+1 codes (explicit verified certificates).
- EXACT: the invariant tuple (k, d, WE(C), WE(C^⊥)) does not separate monomial classes in general ((5,6), r=2: 6 classes, 5 tuples).
- Decision: C (STOP) for the outer-twisted quantum-advantage line.

### Limitations
- Euclidean-hull QIP 2024 paper (DOI 10.1007/s11128-023-04240-6): abstract and reference list only; full text not accessed.
- Phase 12 sampling pairing discrepancy (D1) and weak Phase 12 tests (D2) recorded in the corrections file.

## [phase-5-outer-twist] — 2026-12-21 (session 2)
### Added
- `mathematics/proofs/outer_twist_reduction.md` (Theorem O1, Corollary O2, Lemma R-structure).
- `computations/python/outer_twist_reduction.py`, output `results/outer_twist/outer_twist_reduction.json` (7 cases, all checks pass; negative control).
- Literature addendum: 2 more search queries (`literature/search_log.md`), novelty addendum (`literature/novelty_audit.md`).

### Key results
- Theorem O1: for n even and c^n = 1, S[x;Θ]/(x^n−1) ≅ M_3(A_k[z;τ_c]/(z^n−1)).
- For n=2, p odd: R = A_k[z;τ]/(z²−1) is semilocal, not local, J(R)=uR, noncommutative for k≥2.

## [phase-3-pilot] — 2026-12-21
### Added
- `computations/python/fp_linalg.py`, `matrix_ring.py`, `pilot_skew_matrix_ring.py`, `paper1_example_check.py`, `outer_twist_probe.py`, `computations/tests/test_pilot.py`.
- `results/pilot/` (pilot_results.json, paper1_example21_check.json, outer_twist_probe.json).
- `mathematics/` (notation, definitions, algebraic framework, theorem candidates, proofs).
- `audit/` (unresolved issues, claim–evidence matrix, phase reports).
- `tables/verification_report.md`.

### Key results
- Lemma C: x^n − λ central iff Θ^n = id and λ ∈ Z(S) (corrects Jitman et al. Prop. 2.2 for non-commutative coefficients).
- Theorem R: for inner Θ = Ad(Q) the skew quotient is isomorphic to an ordinary one; codes are monomially equivalent and Euclidean duals correspond. The proposed pilot therefore reduces to ordinary cyclic codes over M_3(A_k).
- Prop O: outer twists Ad(P)∘τ_c (c ≠ 1) are not inner.

## [phase-2-literature] — 2026-12-21
### Added
- `literature/search_log.md`, `novelty_audit.md`, `comparison_table.csv`, `verified_references.bib`.
- `papers/paper1_skew_constacyclic/SUMMARY.md`, `papers/paper2_matrix_ring_quantum/SUMMARY.md` (summaries written in phase 0; included here for the audit).

### Decision
- NO-GO for the proposed pilot as a novelty claim; conditional GO for the outer-twist direction.

## [phase-0-sources] — 2026-12-21
### Added
- Full-text reading of arXiv:1008.0327 (Jitman, Ling, Udomkavanich) and QIP 25:207 (Joshi, Patel, Prakash); source summaries.

## [init] — base commit a8133b4
- Repository contained only `README.md`.

## Not done (see PROGRESS.md)
- Phases 4, 6, 7, 9, 10; complete literature search; Magma/Sage scripts.

## [phase-5-session3] — 2026-12-22
### Added
- `mathematics/proofs/outer_twist_duality.md` (Lemmas 1–3, Proposition D, CSS corollary).
- Scripts: `outer_twist_audit_and_codes.py`, `outer_twist_css.py` (superseded), `outer_twist_form.py`, `outer_twist_duality.py` (superseded), `outer_twist_quantum.py`, `outer_twist_quantum_robustness.py`.
- Tests: `computations/tests/test_outer_twist.py`.
- Results: `results/outer_twist/*.json`.
- `audit/phase_reports/phase_5_session3.md`.

### Key results
- Left submodule counts: R (p=3,k=2) 13 vs 9 untwisted; R² 961 vs 529.
- Socle-form duality is a proved involution on submodules.
- CSS parameters from dual-containing submodules are coordinate-dependent; no twist effect in the tested families.

### Corrected / superseded
- Euclidean-coordinate dual scan and constant-term trace form: superseded (kept for the record).
- Apparent twist effect in one coordinate choice: artefact.

- Session 3: intrinsic annihilator routine corrected (wrong slot); double annihilator now equals N for all tested submodules. Earlier 13/959 result superseded. Block-invariance and intrinsic results added (computed).

- Session 3, Phase 7: annihilator duality proved (Frobenius lemma, A(N)=N^B, double annihilator, σ-form CSS compatibility); homogeneous weight axioms proved, H1/H2 computed; explicit F_3-linear Gray isometry R → F_3^18 (scale 12) verified; Theorem Q no-go for homogeneous Gray CSS codes; Joshi et al. 2026 read and compared; novelty gate not passed; 13 new tests (25 total passing). Scripts: phase7_weight_gray.py, phase7_gray_search_t3.py, phase7_gray_iso_t3.py, phase7_gray_obstruction.py, phase7_gray_macwilliams_Rm.py, phase7_gray_verify.py.
