"""Robustness of the quantum CSS parameter multisets to the choice of coordinate change M
(different shuffled search orders for the congruence M^T M = G)."""
import json, os, sys, platform, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import outer_twist_quantum as q
OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "quantum_css_robustness.json")
out = {"description": "parameter multisets under different coordinate changes M (shuffled congruence search)",
       "meta": {"python": platform.python_version(), "numpy": np.__version__}, "runs": []}
for p, k, m in [(3, 2, 1), (5, 2, 1), (3, 3, 1), (3, 2, 2)]:
    if (p, k, m) == (3, 2, 2):
        seeds = [0, 1]
    else:
        seeds = [0, 1, 2, 3, 4]
    for label, c in [("skew", p - 1), ("untwisted", 1)]:
        for seed in seeds:
            t0 = time.time()
            r = q.run(p, k, m, c, seed=seed)
            r["label"] = label; r["seconds"] = round(time.time() - t0, 1)
            out["runs"].append({kk: v for kk, v in r.items() if kk != "sigma_betas"})
            print(p, k, m, label, seed, r.get("quantum_parameters_count"), flush=True)
json.dump(out, open(OUT, "w"), indent=2)
