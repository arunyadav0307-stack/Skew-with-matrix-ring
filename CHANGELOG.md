# Changelog

All notable research-record changes, newest first. Earlier phase history is preserved; nothing is deleted.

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
