"""Phase 10: are sigma-dual-containing left ideals (B_sigma, s=1, c=-1, m=1) ever nonsplit in fixed coordinates?
Exhaustive over all left ideals of R, (p,k) in {(3,2),(5,2),(3,3),(5,3),(3,4),(7,2)}.
Compares with the Phase 9 intrinsic annihilator A(N)=N^{B0}, B0(x,y)=eps(sum x_j y_j).
Output results/outer_twist/phase10_sigma_split.json
"""
import json, os, sys, platform
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from phase9_counterexample_check import mul, rref, rank, in_span, ann_left
from phase9_invariance_audit import submodules, props
from fp_linalg import nullspace_mod_p
import phase10_sigma_audit as sa
OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "phase10_sigma_split.json")


def run(p, k):
    c = p - 1; n = 2 * k; h = pow(2, -1, p)
    e = [0] * n; f = [0] * n; e[0] = h; e[k] = h; f[0] = h; f[k] = (-h) % p
    G1 = np.array(sa.run(p, k, c, 1)["gram_standard_basis"], dtype=np.int64) % p
    subs = submodules(p, k, c)
    sig_dc = sig_dc_nonsplit = b0_dc = b0_dc_nonsplit = 0
    for N in subs:
        rows = [list(r) for r in N]
        d = len(rows)
        M = np.array([[sum(r[i] * G1[i, j] for i in range(n)) % p for j in range(n)] for r in rows], dtype=np.int64)
        ns = nullspace_mod_p(M, p, n)
        Nb = [list(map(int, r)) for r in np.array(ns, dtype=np.int64).reshape(-1, n) % p]
        pr = props(N, p, k, c, e, f)
        if all(in_span(rows, y, p, n) for y in Nb):
            sig_dc += 1; sig_dc_nonsplit += (not pr["split"])
        if pr["dual"]:
            b0_dc += 1; b0_dc_nonsplit += (not pr["split"])
    return dict(p=p, k=k, c=c, nontrivial_left_ideals=len(subs), sigma_dual_containing=sig_dc,
                sigma_dual_containing_nonsplit=sig_dc_nonsplit,
                B0_annihilator_dual_containing=b0_dc, B0_dual_containing_nonsplit=b0_dc_nonsplit, exhaustive=True)


if __name__ == "__main__":
    out = {"description": "Phase 10 sigma-dual vs intrinsic-dual splitting census (c=-1, m=1)",
           "meta": {"python": platform.python_version()}, "runs": []}
    for p, k in [(3, 2), (5, 2), (3, 3), (5, 3), (3, 4), (7, 2)]:
        r = run(p, k); out["runs"].append(r); print(json.dumps(r), flush=True)
    json.dump(out, open(OUT, "w"), indent=2)
    print("written")
