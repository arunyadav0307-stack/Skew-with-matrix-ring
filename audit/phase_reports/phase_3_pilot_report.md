# Phase report: Phase 3 (algebraic framework) and pilot computation

Date: 2026-12-21. Branch: `arena/6d297603-skew-with-matrix-ring`.

## What was built
- `computations/python/fp_linalg.py` — exact linear algebra over F_p (rank, RREF, span, nullspace).
- `computations/python/matrix_ring.py` — exact arithmetic in M_m(A_k) with Θ = (Ad P)∘τ_c; skew quotient rings S[x;Θ]/(x^n−λ) and free skew polynomial multiplication (no reduction).
- `computations/python/pilot_skew_matrix_ring.py` — the pilot checks P1–P8 (see its docstring).
- `computations/python/paper1_example_check.py` — checks Paper 1, Example 2.1.
- `computations/python/outer_twist_probe.py` — probe of the outer-twist direction.
- `computations/tests/test_pilot.py` — 5 unit tests (all pass).

## Pilot results (exact; `results/pilot/pilot_results.json`)
Cases (p, k, n) ∈ {(3,1,2), (5,1,2), (3,2,2), (5,2,2), (3,1,4)}, Θ = Ad(diag(1,−1,1)), λ = 1 unless noted; 4 random proper left ideals per case.
- P1: Θ multiplicative, additive, involutive; P² = I — **all True**.
- P2: dim S^Θ = 5k — **True** (5 for k=1, 10 for k=2).
- P3: dim Z(S) = k — **True**.
- P4: x^n − 1 central (both by formula and by direct free-ring test) — **True**; x^n − P **not** central (witness found; direct test fails) — **True**, i.e. Jitman et al. Prop. 2.2 needs λ central.
- P5: ψ: S[x;Θ]/(x^n−1) → S[z]/(z^n−1), z = P^{-1}x, is a ring homomorphism and bijective on samples — **True**.
- P6: ψ maps left ideals onto left ideals (dimension and span equality) — **True** for all 16 generated ideals (proper; dims 3–24).
- P7: ψ'(C^⊥) = ψ(C)^⊥ — **True** for all cases.
- P8: Hamming weights preserved (300 random codewords per ideal) — **True**.

Interpretation: the inner twist collapses to ordinary cyclic codes over M_3(A_k) (Theorem R). This is a proven statement, supported by the computation.

## Outer-twist probe (`results/pilot/outer_twist_probe.json`)
For (p,k,c) ∈ {(3,2,2), (5,2,4), (3,3,2), (7,2,6)}: Θ = Ad(P)∘τ_c is an involutive automorphism that acts non-trivially on the centre, hence is not inner (Prop O, proved). The reduction therefore does not apply.

## Limitations
- P6–P8 check random samples and random proper ideals, not all left ideals. Proof of the general statement is in `mathematics/proofs/pilot_reduction_proof.md`.
- Only p ∈ {3,5,7} and k ≤ 3 tested.
- Hermitian duals not tested.
- No Magma/Sage run (not installed); no Magma scripts written in this phase.

## Software
Python 3.11.2, numpy 2.4.6, sympy 1.14.0 (installed, not used), pytest 9.2.0. Versions also recorded in `results/pilot/pilot_results.json` (`meta`).
