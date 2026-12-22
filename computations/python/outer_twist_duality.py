"""SUPERSEDED: uses the degenerate constant-term functional eps(a)=a_{0,0}. See outer_twist_quantum.py (socle functional, nondegenerate).
Session-3 Step 5 (decisive test): for every left R-submodule N of R^m, compute the form-dual
N^B = {y : B(x,y)=0 for all x in N}, where B(x,y) = sum_j eps(x_j sigma(y_j)) with a diagonal
anti-automorphism sigma (found by brute force in outer_twist_form.py).
Checks: (a) N^B is a left R-submodule; (b) dim N^B; (c) N^B subset N (dual containment);
(d) count of nontrivial dual-containing submodules.
Outputs results/outer_twist/duality_test.json.
"""
import json, os, sys, itertools, platform, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from outer_twist_reduction import ChainSkewRing
from fp_linalg import rank_mod_p, nullspace_mod_p
import outer_twist_audit_and_codes as aud
import outer_twist_form as frm

OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "duality_test.json")

def find_sigma(p, k, c):
    R = ChainSkewRing(p, k, 2, c); B = aud.basis_R(R)
    slots = [(i, t) for i in range(2) for t in range(k) if (i, t) != (0, 0)]
    for vals in itertools.product(range(1, p), repeat=len(slots)):
        betas = {(0, 0): 1}; betas.update(dict(zip(slots, vals)))
        sg = frm.make_sigma(R, betas)
        if all(np.array_equal(sg(R.mul(x, y)) % p, R.mul(sg(y), sg(x)) % p) for x in B for y in B):
            return sg, betas
    return None, None

def run(p, k, m, c):
    sg, betas = find_sigma(p, k, c)
    if sg is None:
        return {"p": p, "k": k, "m": m, "c": c, "sigma": None}
    R, subs, n = aud.enumerate_submodules(p, k, c, m)
    B = aud.basis_R(R)
    GR = np.array([[frm.eps(R.mul(x, sg(y))) % p for y in B] for x in B], dtype=np.int64)
    G = np.zeros((n, n), dtype=np.int64)
    for j in range(m):
        G[2*k*j:2*k*(j+1), 2*k*j:2*k*(j+1)] = GR
    # left-submodule test uses basis generators b*v
    gens = [np.kron(np.eye(m, dtype=np.int64), np.zeros((1,1),dtype=np.int64)) for _ in []]
    def left_closed(V):
        if V.shape[0] == 0: return True
        Rk = rank_mod_p(V, p)
        for b in B:
            for row in V:
                w = np.array([R.mul(b, row.reshape(m, 2, k)[j]) for j in range(m)], dtype=np.int64).reshape(-1) % p
                if rank_mod_p(np.vstack([V, w]), p) != Rk:
                    return False
        return True
    stats = {"total": 0, "dual_is_submodule": 0, "dual_not_submodule": 0, "dual_containing_nontrivial": 0,
             "dims_dual_sum_to_n": 0, "dim_hist": {}}
    for key, Bm in subs.items():
        d = len(key)
        if d == 0 or d == n:
            stats["total"] += 1
            continue
        stats["total"] += 1
        Nb = np.array(key, dtype=np.int64)
        dual = nullspace_mod_p((Nb @ G) % p, p, ncols=n)   # {y: N G y = 0}
        if dual.shape[0] == 0:
            ok_sub = True
        else:
            ok_sub = left_closed(dual)
        stats["dual_is_submodule" if ok_sub else "dual_not_submodule"] += 1
        if dual.shape[0] + d == n: stats["dims_dual_sum_to_n"] += 1
        dd = dual.shape[0]
        stats["dim_hist"][str(dd)] = stats["dim_hist"].get(str(dd), 0) + 1
        if dual.shape[0] and rank_mod_p(np.vstack([Nb, dual]), p) == d and dd > 0:
            stats["dual_containing_nontrivial"] += 1
    return {"p": p, "k": k, "m": m, "c": c, "n": n, "sigma_betas": {f"{a},{b}": v for (a, b), v in betas.items()},
            "stats": stats}

if __name__ == "__main__":
    out = {"description": "form-dual of left submodules of R^m under B(x,y)=sum eps(x_j sigma(y_j))",
           "meta": {"python": platform.python_version(), "numpy": np.__version__}, "runs": []}
    for p, k, m, c in [(3, 1, 1, 2), (3, 2, 1, 2), (5, 2, 1, 4), (3, 3, 1, 2), (3, 2, 2, 2), (3, 2, 1, 1), (3, 2, 2, 1)]:
        t0 = time.time()
        r = run(p, k, m, c); r["seconds"] = round(time.time() - t0, 1)
        out["runs"].append(r); print({kk: v for kk, v in r.items() if kk != "sigma_betas"}, flush=True)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(out, open(OUT, "w"), indent=2)
