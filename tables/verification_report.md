# Verification report (current state)

Only computations that were actually run are listed. Each row points to the script and its output file.

| Item | Script | Output | Result | Independent check |
|---|---|---|---|---|
| Paper 1 Example 2.1 identities | `computations/python/paper1_example_check.py` | `results/pilot/paper1_example21_check.json` | x^6−1 = (x+1)^3(x+2)^3 = (x²+ux+2)^3 holds exactly | Both sides computed independently in free skew ring |
| Pilot P1–P8 (5 cases) | `computations/python/pilot_skew_matrix_ring.py` | `results/pilot/pilot_results.json` | All checks True (see `audit/phase_reports/phase_3_pilot_report.md`) | P6 compares span equality both ways (rank of union) |
| Outer-twist probe | `computations/python/outer_twist_probe.py` | `results/pilot/outer_twist_probe.json` | Θ non-inner for c≠1 (acts on centre) | Analytic proof (Prop O) |
| Unit tests | `computations/tests/test_pilot.py` | pytest output | 5 passed | — |

## Not yet verified (planned)
- Joshi et al. Tables 1–4 (classical and quantum parameters): none reproduced yet.
- Magma/SageMath-compatible scripts: none written yet (Magma/Sage not installed).
- Minimum distances for any constructed code: none computed yet.
- Literature bibliographic data: mostly SEARCH/REFLIST status (see `literature/verified_references.bib`).

## Software
Python 3.11.2; numpy 2.4.6; pytest 9.2.0; sympy 1.14.0 (installed, not used). Platform: Linux sandbox.

## Phase 7 runs (session 3)
- `computations/python/phase7_weight_gray.py` → `results/outer_twist/phase7_weight_gray.json` (exit 0, ~90 s): Frobenius, σ, Gram, homogeneous weight, submodule homogeneous distances (m = 1, 2; c = ±1).
- `computations/python/phase7_gray_search_t3.py` → `phase7_gray_search_t3.json` (exit 0, ~6 s): 780 PG(3,3) multisets for [18,4]_3 weights 9/12/18.
- `computations/python/phase7_gray_iso_t3.py` → `phase7_gray_iso_t3.json` (exit 0, ~7 s): explicit F_3-linear isometry for both c.
- `computations/python/phase7_gray_obstruction.py` (t = 1..12, m = 1) → `phase7_gray_obstruction.json` (exit 0): t = 1, 2 infeasible; t ≥ 3 feasible (necessary only).
- `computations/python/phase7_gray_macwilliams_Rm.py` → `phase7_gray_macwilliams_Rm.json` (exit 0): m = 1..3 infeasible at t = 1.
- `computations/python/phase7_gray_verify.py` → `phase7_gray_verify.json` (exit 0, ~2 s): exact weight identity on all 81 elements, GL_2 invariance test, MacWilliams m = 1..6.
- `computations/tests/test_phase7.py`: 13 tests; `pytest computations/tests` → 25 passed (pilot 5, outer twist 7, Phase 7 13).
- Not run: Magma/Sage (not installed); Hermitian duals; non-additive isometries.
