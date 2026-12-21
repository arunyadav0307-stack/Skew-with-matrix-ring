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
| 5 | Rigorous theorems and proofs | **Partly done** (Lemma C, Theorem R, Prop O) | `mathematics/proofs/` |
| 6 | Dual-containing / self-orthogonal codes; CSS | **Not started** | — |
| 7 | Exact quantum parameters and distances; first tables | **Not started** | — |
| 8 | Independent computational verification; re-run; edge cases | **Partly done** (unit tests; re-run of pilot; no Magma/Sage) | `computations/tests/` |
| 9 | Compare with code tables and known constructions | **Not started** | — |
| 10 | Manuscript outline and draft | **Not started** (by design; the prompt says not before construction) | — |
| 11 | Independent mathematical audit | **Preliminary** (issues A1–A8 recorded) | `audit/unresolved_issues.md` |

## Decisions pending with the user
1. Repository: the work stays on this branch (the session is bound to it). Creating a separate GitHub repository needs the user's approval.
2. Direction: the inner-twist pilot is NO-GO for novelty. Choose whether to pursue the outer-twist direction (C1) or another direction.
3. Scope of the next session: complete literature search (needs database access), or go straight to Phase 4 on Paper 2's codes (Gray-image F_27-linearity and dual-containment checks, audit A2–A4).
