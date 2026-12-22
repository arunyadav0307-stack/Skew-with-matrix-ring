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
