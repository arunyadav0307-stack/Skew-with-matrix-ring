# Phase 5 (session 3): structural audit, classical codes, duality, quantum codes

Branch `arena/6d297603-skew-with-matrix-ring`. Base for this session: commit `e9c0437` (verified against origin).

## Step 1 — structural audit
- Re-checked Theorem O1 (`mathematics/proofs/outer_twist_reduction.md`): hypotheses (n even, c^n = 1, P² = I, P commutes with z because P has entries in F_p), the two-sided ideal (z^n − 1 central), the matrix-over-skew identification, and the bijection (Step 3 of the proof). No error found in the statement or the proof.
- Computational re-run: all seven cases pass; negative control fails (30/30).
- Additional checks: idempotents e = (1+z)/2, f = (1−z)/2 are orthogonal and sum to 1; the Peirce decomposition matches the commutation rule e u^t = u^t·(e or f). **Passed.**
- Environment issue (not a mathematical issue): the local branch ref had been reset to the base commit; restored to origin `e9c0437` with `git reset --mixed`; working tree verified. Virtual environment recreated with the same package versions.

## Step 2 — classical codes (left R-submodules of R^m)
Exhaustive enumeration (`computations/python/outer_twist_audit_and_codes.py` → `results/outer_twist/audit_and_codes.json`):

| (p, k, m) | twisted c = −1 | untwisted c = 1 |
|---|---|---|
| (3, 1, 1) | 4 | 4 |
| (3, 2, 1) | 13 | 9 |
| (5, 2, 1) | 17 | 9 |
| (3, 2, 2) | 961 | 529 |

- Dimension distribution is symmetric about n/2 in both families (consistent with a duality).
- Commutative control: untwisted counts equal (F_p[u]/u² × F_p[u]/u²)-submodule counts (9 = 3 × 3 for m = 1).
- The twist changes the number of submodules (so the codes differ as sets), but Step 5 shows that the quantum parameter multisets do not change.

## Step 3 — matrix-ring lift
- Lift is Theorem O1 + Corollary O2 (left ideals of M_m(N) ↔ left N-submodules of N^{1×m}). Proven. Not computed inside M_3 (R^3 enumeration too large in this session).

## Step 4 — Gray map
- Not constructed. The codes are F_p-linear in the standard F_p-basis of R; no distance-preserving Gray map for R was built. **Open.**

## Step 5 — duality and quantum codes
- Euclidean dual in standard coordinates: no nontrivial submodule contains its dual (computed). Superseded.
- Constant-term trace form: degenerate (rank 2 of 2k). Superseded.
- Socle-form duality (Proposition D, `mathematics/proofs/outer_twist_duality.md`): proved. Dual of a left submodule is a left submodule of complementary dimension; dual containment defined.
- CSS quantum codes from dual-containing submodules (`results/outer_twist/quantum_css.json`): e.g. [[4,2,1]]_3, [[4,2,2]]_5, [[6,4,1]]_3, [[6,2,2]]_3, [[8,4,2]]_3, [[8,2,2]]_3 — **coordinate-dependent**.
- Robustness (`quantum_css_robustness.json`): parameter multisets vary with the coordinate change; skew and untwisted families agree for every seed tested. The earlier apparent twist effect ([[8,4,2]]_3 only in the twisted family) is a coordinate artefact.

## Step 6 — novelty
- Quantum novelty: the CSS-from-skew-codes-over-non-chain-rings method is established in the literature (see `literature/search_log.md` query 10; snippet-level only). Assessment: **not established; likely overlapping**.
- Structural novelty: Theorem O1 and Proposition D are proved here, but the classical and quantum consequences are small and coordinate-dependent. The reduction to M_3(R) is a matrix lift of a known skew-quotient construction; **novelty not established**.

## Step 7 — regression
- `computations/tests`: 12 tests pass (`test_pilot.py` 5, `test_outer_twist.py` 7).
- All scripts re-run; pilot results changed only in date/runtime metadata.

## Step 8 — decision
- No quantum-code result is established that is both coordinate-free and different from known families. The strongest defensible content is the structural theorem and the duality proposition, with computed examples. A manuscript is not justified now.
