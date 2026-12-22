# results/

- `pilot/pilot_results.json` — output of `computations/python/pilot_skew_matrix_ring.py` (P1–P8 checks on five (p,k,n) cases, with software versions in `meta`).
- `pilot/paper1_example21_check.json` — output of `computations/python/paper1_example_check.py`.
- `pilot/outer_twist_probe.json` — output of `computations/python/outer_twist_probe.py`.

Regenerate with the commands in the top-level `README.md`. Outputs are deterministic (seed fixed in each script).

## results/outer_twist/ (session 3)
- `outer_twist_reduction.json` — Theorem O1 checks (7 cases).
- `audit_and_codes.json` — structure audit and left-submodule enumeration (m = 1, 2).
- `quantum_css.json`, `quantum_css_robustness.json` — CSS parameters (coordinate-dependent; robustness runs).
- `css_parameters.json`, `duality_test.json`, `form_test.json` — superseded methods (kept for the record).
