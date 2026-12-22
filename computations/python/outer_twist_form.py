"""PARTLY SUPERSEDED: anti-automorphism search is still valid; the constant-term form is degenerate (rank 2 of 2k). See outer_twist_quantum.py.
Session-3 structural test: is there an anti-automorphism sigma of R = A_k[z;tau_c]/(z^2-1)
that is diagonal in the basis u^t z^i (sigma(u^t z^i) = beta_{i,t} u^t z^i, beta_{0,0}=1)?
Brute force over all beta in F_p^x.  If yes, the symmetric form
    B(x,y) = eps( sum_j x_j sigma(y_j) ),  eps = coefficient of u^0 z^0,
has the property that N^B = {y : B(x,y)=0 for all x in N} is a left R-submodule for each
left submodule N (proof in mathematics/proofs/outer_twist_duality.md).
Outputs results/outer_twist/form_test.json.
"""
import json, os, sys, itertools, platform
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from outer_twist_reduction import ChainSkewRing
from fp_linalg import rank_mod_p
import outer_twist_audit_and_codes as aud

OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "form_test.json")
SLOTS = None

def make_sigma(R, betas):
    def sg(a):
        out = np.zeros_like(a)
        for i in range(2):
            for t in range(R.k):
                out[i, t] = (betas[(i, t)] * a[i, t]) % R.p
        return out
    return sg

def eps(a):
    return int(a[0, 0])

def run(p, k, c):
    R = ChainSkewRing(p, k, 2, c)
    B = aud.basis_R(R)
    slots = [(i, t) for i in range(2) for t in range(k) if (i, t) != (0, 0)]
    found = []
    for vals in itertools.product(range(1, p), repeat=len(slots)):
        betas = {(0, 0): 1}
        betas.update(dict(zip(slots, vals)))
        sg = make_sigma(R, betas)
        ok = True
        for x in B:
            for y in B:
                if not np.array_equal(sg(R.mul(x, y)) % p, R.mul(sg(y), sg(x)) % p):
                    ok = False; break
            if not ok: break
        if ok:
            found.append({f"{i},{t}": int(betas[(i, t)]) for (i, t) in betas})
    res = {"p": p, "k": k, "c": c, "n_antiautomorphisms_diagonal": len(found), "examples": found[:3]}
    if found:
        sg = make_sigma(R, {tuple(map(int, key.split(","))): v for key, v in found[0].items()})
        G = np.array([[eps(R.mul(x, sg(y))) % p for y in B] for x in B], dtype=np.int64)
        res["gram_rank_R"] = int(rank_mod_p(G, p))
        res["gram_symmetric"] = bool(np.array_equal(G % p, G.T % p))
        res["eps_sigma_invariant"] = bool(all(eps(sg(x)) == eps(x) for x in B))
    return res

if __name__ == "__main__":
    out = {"description": "diagonal anti-automorphisms of R and the induced trace-type form",
           "meta": {"python": platform.python_version(), "numpy": np.__version__}, "tests": []}
    for p, k, c in [(3, 1, 2), (3, 2, 2), (5, 2, 4), (3, 3, 2), (5, 3, 4), (7, 2, 6), (3, 2, 1)]:
        out["tests"].append(run(p, k, c))
        print({kk: v for kk, v in out["tests"][-1].items() if kk != "examples"}, flush=True)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(out, open(OUT, "w"), indent=2)


def radical_test(p, k, c):
    """Test whether L = {a in R : eps(R a) = 0} (the radical of the form eps(a sigma(b))) is two-sided,
    which is what the submodule property of N^B needs."""
    R = ChainSkewRing(p, k, 2, c)
    B = aud.basis_R(R)
    slots = [(i, t) for i in range(2) for t in range(k) if (i, t) != (0, 0)]
    for vals in itertools.product(range(1, p), repeat=len(slots)):
        betas = {(0, 0): 1}; betas.update(dict(zip(slots, vals)))
        sg = make_sigma(R, betas)
        if all(np.array_equal(sg(R.mul(x, y)) % p, R.mul(sg(y), sg(x)) % p) for x in B for y in B):
            break
    # radical of the form: a with eps(b * sigma(a)) = 0 for all b  (Gram matrix kernel)
    G = np.array([[eps(R.mul(x, sg(y))) % p for y in B] for x in B], dtype=np.int64)
    from fp_linalg import nullspace_mod_p
    rad_vecs = nullspace_mod_p(G, p, ncols=len(B))  # a = sum a_j B_j with G a = 0  -> eps(B_i sigma(a))=0 for all i
    rad = [sum(int(v[j]) * B[j] for j in range(len(B))) % p for v in rad_vecs]
    # two-sidedness: for a in rad, b in basis: a*b and b*a must lie in rad (= span of rad)
    rad_flat = np.array([r.reshape(-1) for r in rad], dtype=np.int64) if rad else np.zeros((0, 2*k), dtype=np.int64)
    def inspan(x):
        if rad_flat.shape[0] == 0:
            return not np.any(x)
        return rank_mod_p(np.vstack([rad_flat, x.reshape(1, -1)]), p) == rank_mod_p(rad_flat, p)
    left = all(inspan(R.mul(b, a)) for a in rad for b in B)
    right = all(inspan(R.mul(a, b)) for a in rad for b in B)
    return {"p": p, "k": k, "c": c, "rad_dim": len(rad), "radical_is_left_ideal": bool(left), "radical_is_right_ideal": bool(right)}


if __name__ == "__main__":
    rt = [radical_test(p, k, c) for p, k, c in [(3, 2, 2), (5, 2, 4), (3, 3, 2), (3, 2, 1)]]
    print("radical tests:", rt)
    o = json.load(open(OUT)); o["radical_tests"] = rt
    json.dump(o, open(OUT, "w"), indent=2)
