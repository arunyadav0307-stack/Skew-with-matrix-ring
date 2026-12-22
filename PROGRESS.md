# Progress tracker

Branch: `arena/6d297603-skew-with-matrix-ring` (base `a8133b4`).
Last update: 2026-12-21.

| Phase | Goal (from research prompt) | Status | Evidence / file |
|---|---|---|---|
| 0 | Read both papers; source summaries | **Done** (full text of both papers) | `papers/*/SUMMARY.md` |
| 1 | Mathematical synthesis; research gap | **Done** (key finding: inner twist collapses to ordinary cyclic codes) | `audit/phase_reports/phase_0_1_2_report.md`, `mathematics/algebraic_framework.md` |
| 2 | Novelty and literature audit; GO/NO-GO | **Partly done** (first pass, 7 logged queries; NO-GO for pilot; conditional GO for outer twist) | `literature/*` |
| 3 | Algebraic framework; verify automorphism, skew multiplication, quotient, ideal conditions | **Partly done** (pilot verified; general theorems proven for inner twists; outer twists open) | `mathematics/`, `computations/python/`, `results/pilot/` |
| 4 | Small classical code examples: dimension, invariance, Gray image, duality | **Not started** (pilot only covers ring/ideal/dual transfer; no Gray image) | — |
| 5 | Rigorous theorems and proofs | **Partly done** (Lemma C, Theorem R, Prop O, Theorem O1 + Cor. O2 + structure of R) | `mathematics/proofs/` |
| 6 | Dual-containing / self-orthogonal codes; CSS | **Not started** | — |
| 7 | Exact quantum parameters and distances; first tables | **Not started** | — |
| 8 | Independent computational verification; re-run; edge cases | **Partly done** (unit tests; re-run of pilot; no Magma/Sage) | `computations/tests/` |
| 9 | Compare with code tables and known constructions | **Not started** | — |
| 10 | Manuscript outline and draft | **Not started** (by design; the prompt says not before construction) | — |
| 11 | Independent mathematical audit | **Preliminary** (issues A1–A8 recorded) | `audit/unresolved_issues.md` |

## Session 7 — Phase 17 (Lee/Gray audit of Joshi et al.)
- Gray maps, isomorphism to M_3(F_3[u]/u^k) and outer twist verified exactly (`mathematics/proofs/phase17_gray_map_audit.md`).
- Theorem 15 of Joshi et al. REFUTED at n = 1 (k = 2, 3) under both cyclic-algebra presentations (`mathematics/proofs/phase17_theorem15_verification.md`).
- Outer twist is not a Gray isometry (exact); length-2 twisted samples inconclusive (`phase17_outer_twist_lee_metric.md`).
- m = 3: structural reduction proved; n = 1 counts 445 (k = 2) and 5,776 (k = 3); the Phase 15/16 gap (m = 3, n = 2) remains open.
- Decision: THEOREM 15 CORRECTED OR REFUTED (`audit/phase17_research_decision.md`). No novelty claim.

## Session 6 — Phase 13 (independent audit, equivalence closure, novelty gate)
- Phase 12 audited independently (`mathematics/proofs/phase13_independent_audit.md`); discrepancies D1–D4 recorded in `audit/phase13_corrections_phase12.md`.
- Theorem W (frame-orbit theorem, proved via Witt): frame-optimised CSS family from a dual-containing ideal depends only on (n, dim N). Exact d-maxima computed for n = 4, 6, 8.
- Four extra nonsplit ideals at (3,4,1): monomially equivalent to c=+1 codes (exact certificates).
- Decision: C (STOP). Literature: Euclidean-hull QIP 2024 paper NOT read in full (paywalled preview only).
- Phases 8–11 unchanged. Phase 7 final report and full Session 3 final report still owed.

## Session 2 (2026-12-21, autonomous run)
- Outer-twist direction, n even, c^n=1: S[x;Θ]/(x^n−1) ≅ M_3(R), R = A_k[z;τ_c]/(z^n−1) (Theorem O1, proved; 7 exact cases pass; negative control fails as expected). Codes = left R-submodules of R^3.
- For n=2, p odd: R has J(R)=uR, R/J ≅ F_p×F_p, so R is not a chain ring; noncommutative for k≥2.
- Novelty of this combined object: NOT established (category B/C in novelty_audit.md addendum).
- NOT done in session 2: distances, Gray maps, quantum codes, Euclidean/Hermitian duals for outer-twisted codes, Magma/Sage, complete literature search, manuscript (deliberately deferred: no construction with established novelty yet), new GitHub repository (needs authorization).

## Decisions pending with the user
1. Repository: the work stays on this branch (the session is bound to it). Creating a separate GitHub repository needs the user's approval.
2. Direction: the inner-twist pilot is NO-GO for novelty. Choose whether to pursue the outer-twist direction (C1) or another direction.
3. Scope of the next session: complete literature search (needs database access), or go straight to Phase 4 on Paper 2's codes (Gray-image F_27-linearity and dual-containment checks, audit A2–A4).

## Session 3 (2026-12-22, autonomous run: Phase 5 Steps 1–8)
- Step 1 structural audit: Theorem O1 re-checked; no error found. Repository restored to origin `e9c0437`.
- Step 2 classical enumeration: left submodule counts (skew vs untwisted) recorded.
- Step 3 matrix lift: Corollary O2 proved (not computed inside M_3).
- Step 4 Gray map: NOT done.
- Step 5 duality: Proposition D proved (socle form); CSS parameters computed but coordinate-dependent; no twist effect detected.
- Step 6 novelty: quantum method known in literature (snippets); novelty not established.
- Step 7 regression: 12 tests pass.
- Step 8 decision: no manuscript. See `audit/phase_reports/phase_5_session3.md`.
- Final status for this session: POTENTIAL NOVELTY NOT ESTABLISHED (structure verified; quantum codes computed but not intrinsic and likely overlapping).

## Session 3 — Phase 6 Step 1 (intrinsic duality audit)

- `computations/python/outer_twist_block.py` → `results/outer_twist/block_invariance.json` (exit 0). Symbol min distance is preserved under right multiplication by diagonal units (959/959), not under [[1,z],[0,1]] (1 → 2). Symbol weight is therefore not GL_2(R)-invariant and is not adopted as the intrinsic metric.
- `computations/python/outer_twist_intrinsic.py` → `results/outer_twist/intrinsic.json` (exit 0). **Correction:** the earlier report of a twisted double-annihilator failure (13/959) was a bug in the annihilator routine (wrong slot). After the fix, A(A(N)) = N for all tested submodules: 11/11 (m=1,c=2), 7/7 (m=1,c=1), 959/959 (m=2,c=2), 527/527 (m=2,c=1). Dual-containing counts m=2: 35 (both c). Computed, not proven; the paper-level argument is needed before use.
- Homogeneous weight (Honold-type, χ = exp(2πi ε/p)): γ = 1, H1 holds for both c. Not yet verified as a metric on R^m; the Gray map is not started.

## Session 3 — Phase 7 (homogeneous weight, Gray map, quantum no-go, novelty gate)

- Step 1 (annihilator duality): `mathematics/proofs/annihilator_duality.md` — Frobenius lemma, A(N)=N^B, double annihilator, dimension, CSS compatibility via B_σ. Proved. Intrinsic B asymmetric for c=−1 (k=2).
- Step 2 (homogeneous weight): `mathematics/proofs/homogeneous_weight_gray.md` — definition, proved axioms (w(0)=0, unit invariance, positivity, symmetry), computed H1/H2/subadditivity. Not GL_m(R)-invariant (computed).
- Step 3 (Gray map): explicit F_3-linear isometry R → F_3^18 with wt_H = 12·w, exact on all 81 elements, both c (`phase7_gray_iso_t3.py`, `phase7_gray_verify.py`). Averaging obstruction proved (D=4t, L=6tm). Scale t=1 excluded by MacWilliams for m ≤ 6; t=2 excluded at m=1.
- Step 4 (classical codes): submodule (dim, d_h) statistics for m=1,2; supports identical for c=±1; no invariant advantage.
- Step 5 (quantum): Theorem Q no-go for F_3-linear homogeneous Gray CSS codes (t≥2 all m; t=1 m≤6). Phase 5 M-coordinate codes remain valid but coordinate-dependent.
- Step 6 (Joshi et al. 2026): full text read; comparison table in `literature/novelty_gate_phase7.md`. Untwisted family = their setting (Theorem R). Theorem 15 not verified.
- Step 7 (novelty gate): NOT PASSED. Label: POTENTIAL NOVELTY NOT ESTABLISHED. Directions ranked; recommended A (general Frobenius-ring Gray/CSS no-go and characterization). No manuscript.
- Bugs caught and corrected: H1 check (ideal-wide instead of generator-only); verify script convention; earlier intrinsic double-annihilator failure (superseded).
- Tests: `pytest computations/tests` → 25 passed.

## Session 6 — Phase 14 and Phase 15

- Phase 14 (commit ffa6da2): c=+1 Frobenius reduction R_+ = A_k x A_k proved; exact S(k,m); (3,3,2) c=+1 gap at dimensions 6,7.
- Phase 15: exhaustive c=-1 search at (3,3,2): no dual-containing left submodule of dimension 6 or 7 (exact computation). Full lattice counts agree with c=+1 (dims {8,9,10,11}, multiplicities {1,8,18,8}).
- Phase 15 decision: NO VIABLE CONSTRUCTION FOUND - CLOSE CURRENT LINE. Every ring-based CSS code is a classical Euclidean dual-containing CSS code (Corollary W2); families depend only on (n, dim N).
- Corrections: Phase 13 "multisets coincide" claim is wrong (dimension sets coincide); recorded in audit/phase15_final_research_decision.md.
- Tests: full suite 56 passed (computations/tests).
- Not completed: full-lattice (3,2,3) c=+-1; Python cross-check (3,2,2); (5,3,2) c=-1; (3,3,3).

## Session 3 — Phase 16 (final audit and report)

- Repository: local branch reset (mixed) to origin 6aa841b; tree verified byte-identical to the remote before reset; backup /tmp/phase16_worktree_backup.tgz.
- Enumerator audit (`audit/phase16_enumeration_audit.md`): completeness, RREF dedup, ring action, dual test direction (N^B ⊆ N), Gram basis: verified; header comment of phase15_enum.c is wrong (code correct).
- Independent matrix-level audit (`phase16_audit_inputs.py`): 12 cases with n <= 8 agree with C counts; N^B left-submodule and double-annihilator checks: 0 failures.
- Theorem W corrected (hypothesis F(G) != empty; satisfied by Lemma G, det G = 1); scope separated (`mathematics/proofs/phase16_theorem_W_scope.md`).
- Phase 15 caveat resolved: diagonal-action R-submodules = M_m(R)-left ideals (Corollary O2); project size m = 3 not enumerated.
- Final: `audit/session3_final_report.md`, `audit/session3_claims_register.md`, `audit/phase7_final_report.md`.
- Decision: OPEN — ADDITIONAL MATHEMATICS REQUIRED (Lee/Gray-type route and m = 3 open). Status label: POTENTIAL NOVELTY NOT ESTABLISHED.
