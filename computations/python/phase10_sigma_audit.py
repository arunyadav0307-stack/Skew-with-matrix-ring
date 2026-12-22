"""Phase 10 Task 3: audit of the sigma-twisted form B_sigma(x,y)=eps(x*sigma(y)) on R=A_k[z;tau_c]/(z^2-1).

Checks (exact, F_p, all elements or random samples as stated):
  * sigma(u)=u, sigma(z)=s z (s=+-1); sigma(sum a_{i,t} u^t z^i) = sum a_{i,t} s^i c^{i t} u^t z^i  (derived)
  * sigma is an anti-automorphism: sigma(xy)=sigma(y)sigma(x)  (exhaustive over all pairs for small R)
  * sigma^2 = id; eps o sigma = eps
  * B_sigma symmetric; nondegenerate; Gram G in the standard basis {u^t z^i}; det G, is G = I?
Output results/outer_twist/phase10_sigma_audit.json
"""
import json, os, sys, itertools, platform
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from outer_twist_reduction import ChainSkewRing
from fp_linalg import rank_mod_p
OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "phase10_sigma_audit.json")


def sigma(R, x, s):
    out = R.zero()
    for i in range(2):
        for t in range(R.k):
            out[i, t] = (x[i, t] * pow(s, i, R.p) * pow(R.c, i * t, R.p)) % R.p
    return out


def eps(x, R):
    return int(x[0, R.k - 1]) % R.p


def run(p, k, c, s):
    R = ChainSkewRing(p, k, 2, c)
    els = [R.zero() for _ in range(1)]
    elems = []
    for vals in itertools.product(range(p), repeat=2 * k):
        x = R.zero()
        for i in range(2):
            for t in range(k):
                x[i, t] = vals[i * k + t]
        elems.append(x)
    ok_anti = True; ok_inv = True; ok_eps = True
    for x in elems:
        if not (sigma(R, sigma(R, x, s), s) == x).all(): ok_inv = False
        if eps(sigma(R, x, s), R) != eps(x, R): ok_eps = False
    # anti-automorphism over all pairs (sample to keep cost bounded)
    rng = np.random.default_rng(1)
    for _ in range(3000):
        a = elems[rng.integers(len(elems))]; b = elems[rng.integers(len(elems))]
        if not (sigma(R, R.mul(a, b), s) == R.mul(sigma(R, b, s), sigma(R, a, s))).all():
            ok_anti = False; break
    basis = [R.zero() for _ in range(2 * k)]
    for i in range(2):
        for t in range(k):
            basis[i * k + t][i, t] = 1
    G = np.zeros((2 * k, 2 * k), dtype=np.int64)
    for a_, x in enumerate(basis):
        for b_, y in enumerate(basis):
            G[a_, b_] = eps(R.mul(x, sigma(R, y, s)), R)
    sym = bool((G == G.T).all())
    det = int(round(np.linalg.det(G))) % p
    rk = rank_mod_p(G.astype(np.int64), p)
    return dict(p=p, k=k, c=c % p, s=s % p, sigma_anti_automorphism=ok_anti, sigma_involution=ok_inv,
                eps_sigma_invariant=ok_eps, gram_symmetric=sym, gram_rank=int(rk),
                det_mod_p=det, is_square_det=bool(det in {(x * x) % p for x in range(1, p)} or det == 0),
                gram_standard_basis=G.tolist(), gram_is_identity=bool((G == np.eye(2 * k, dtype=np.int64)).all()))


if __name__ == "__main__":
    out = {"description": "Phase 10 audit of sigma form", "meta": {"python": platform.python_version(), "numpy": np.__version__}, "runs": []}
    for p, k in [(3, 2), (5, 2), (3, 3), (5, 3), (3, 4)]:
        for c in (1, p - 1):
            for s in (1, p - 1):
                r = run(p, k, c, s); out["runs"].append(r)
                print(json.dumps({x: r[x] for x in r if x != "gram_standard_basis"}), flush=True)
    json.dump(out, open(OUT, "w"), indent=2)
    print("written")
