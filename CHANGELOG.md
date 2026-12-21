# Changelog

All notable research-record changes, newest first. Earlier phase history is preserved; nothing is deleted.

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
