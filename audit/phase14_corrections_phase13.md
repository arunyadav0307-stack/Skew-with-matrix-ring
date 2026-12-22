# Phase 14: checks and corrections to Phase 13 claims

Labels: CHECKED = verified against the JSON or the code in this phase. Nothing in Phase 12/13 results was overwritten; this file records status.

| # | Phase 13 claim (file) | Check in Phase 14 | Result |
|---|---|---|---|
| C1 | Table 3.1 rows for m=1 and (3,4,1) (phase13_independent_audit.md) | CHECKED against phase13_ring_independent.json | **Correct.** All m=1 rows and both (3,4,1) rows match the JSON (counts and dimension multisets). |
| C2 | Table 3.1 row (3,2,2) "(see JSON)" | CHECKED | JSON: 35 dual-containing ideals for both c, identical dimension multisets {4:1, 5:8, 6:18, 7:8} (computed from the JSON by counting), 0 nonsplit. Now verified. |
| C3 | "c=+1 has three dimension-6 dual-containing ideals" at (3,4,1) (phase13_equivalence_analysis.md, Sect. 5) | CHECKED | **Correct** (JSON c=+1 dims 4,5,5,6,6,6,7,7). |
| C4 | Dimension hypothesis (S) "holds in all tested cases" (equivalence analysis, Sect. 5) | Extended | Holds in all tested cases where both sides were computed. New in Phase 14: at (3,3,2), c=+1 has NO dim 6/7 dual-containing ideals (exact); c=-1 has none in a seeded sample (SAMPLED only). (S) is not refuted; the c=-1 side at (3,3,2) is not proved. |
| C5 | Tuple (3,8,3): "status not confirmed from JSON" (memory) / tuple separation list | CHECKED | phase13_tuple_separation.json lists (3,8,3) under `not_completed` (run stopped after >25 min). **No classification exists for (3,8,3).** Separation results: separate at (3,4,1),(5,4,1),(3,6,1),(3,6,2),(5,6,1),(3,8,1),(3,8,2); FAILS at (5,6,2) (6 classes, 5 tuples). |
| C6 | "41 regression tests pass" | CHECKED by full run in Phase 14 | Full suite: **47 passed** (computations/tests, 245 s). The "41" figure refers to the suite before Phase 13 tests and is superseded. |
| C7 | D1: phase12_compare.py shares one RNG across cases and both twists (phase13 audit, unverified in Phase 13) | CHECKED by reading the code | **Confirmed.** `__main__` creates `random.Random(12)` once; `run_case` receives it for every (case, c). The frames for c=-1 and c=+1 of the same case are therefore drawn at different RNG states and are **not matched**. (phase12_split_compare.py reseeds per case, so its frames are matched across c; phase12_extra_classes.py uses one fixed seed for both c.) Impact: the sampled d_max / weight-key comparisons in phase12_compare.json are unpaired samples. The exact frame-family question is settled by Theorem W (phase13), so no exact conclusion changes. Action: documented here; the script is NOT modified (its JSON is kept as a record). |
| C8 | Phase 13 equivalence analysis: "R_{+1}^m has a dual-containing ideal of dimension δ" wording | Corrected in content | The c=+1 dimension set is now characterised exactly (phase14_c1_frobenius.md): D_+(k,m) = S(k,m)+S(k,m). This is PROVED for c=+1 only. |

## Phase 14 new computations (for reference)
- phase14_c1_frobenius.py -> results/outer_twist/phase14_c1_frobenius.json (EXACT; S(k,m), D_+(k,m)).
- phase14_block_check.py -> results/outer_twist/phase14_block_check.json (EXACT, pair checks B1, B2).
- phase14_random_c1_c2_336.py -> results/outer_twist/phase14_random_336.json (SAMPLED; seed 1414; 30000 per twist).
- Tests: computations/tests/test_phase14.py (3 passed).
