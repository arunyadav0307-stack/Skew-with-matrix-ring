"""Session-3 Step 5 (corrected): duality via the NONDEGENERATE Frobenius-type form.

For R = A_k[z;tau_c]/(z^2-1), a diagonal anti-automorphism sigma (found by brute force),
and eps(a) = coefficient of u^{k-1} z^0 (socle coefficient), the form
    B(x,y) = eps( sum_j x_j sigma(y_j) )      on F_p^n,  n = 2 m k,
is symmetric and nondegenerate (checked by Gram rank).  For a left R-submodule N, the set
N^B = {y : B(x,y)=0 for x in N} is a left R-submodule of dimension n - dim N (proof in
mathematics/proofs/outer_twist_duality.md).

Standard-form reduction: if G = Gram(B) is congruent to I (i.e. M^T M = G for some invertible M,
which over F_p (p odd) holds iff det G is a square), then (M N)^perp_std = M (N^B).
Then CSS with C1 = C2 = M N gives quantum codes [[n, 2 dim N - n, d_q]]_p with
d_q = min{ wt(M v) : v in N \\ N^B } when N^B subset N.  Weights are measured in the
M-coordinates (an F_p-basis choice); the parameters are therefore exact for that qudit code,
but are not intrinsic to the R-symbol structure.

Outputs results/outer_twist/quantum_css.json
"""
import json, os, sys, itertools, platform, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from outer_twist_reduction import ChainSkewRing
from fp_linalg import rank_mod_p, nullspace_mod_p
import outer_twist_audit_and_codes as aud
import outer_twist_form as frm

OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "quantum_css.json")


def find_sigma(R, p, k):
    B = aud.basis_R(R)
    slots = [(i, t) for i in range(2) for t in range(k) if (i, t) != (0, 0)]
    for vals in itertools.product(range(1, p), repeat=len(slots)):
        betas = {(0, 0): 1}; betas.update(dict(zip(slots, vals)))
        sg = frm.make_sigma(R, betas)
        if all(np.array_equal(sg(R.mul(x, y)) % p, R.mul(sg(y), sg(x)) % p) for x in B for y in B):
            return sg, betas
    return None, None


def eps_socle(a, k):
    return int(a[0, k - 1]) % 10**9  # coefficient of u^{k-1} z^0 (values reduced mod p below)


def sqrt_mod_p(a, p):
    for s in range(p):
        if (s * s - a) % p == 0:
            return s
    return None


def inv_mod_p(Q, p):
    n = Q.shape[0]
    Aug = np.hstack([Q % p, np.eye(n, dtype=np.int64)])
    for c in range(n):
        pv = next(i for i in range(c, n) if Aug[i, c] % p)
        Aug[[c, pv]] = Aug[[pv, c]]
        Aug[c] = (Aug[c] * pow(int(Aug[c, c]), -1, p)) % p
        for i in range(n):
            if i != c and Aug[i, c]:
                Aug[i] = (Aug[i] - Aug[i, c] * Aug[c]) % p
    return Aug[:, n:]


def diagonalize_symmetric(G, p, seed=None):
    """Return M with M^T M = G (mod p) if such M exists (G congruent to I), else None.
    Method: greedily pick pairwise-orthogonal vectors u_i with u_i^T G u_i = 1 (exhaustive search over F_p^n).
    Then Q = [u_1 ... u_n] satisfies Q^T G Q = I and M = Q^{-1}."""
    n = G.shape[0]
    allv = [np.array(v, dtype=np.int64) for v in itertools.product(range(p), repeat=n) if any(v)]
    if seed is not None:
        np.random.default_rng(seed).shuffle(allv)
    chosen = []
    for _ in range(n):
        found = None
        for v in allv:
            if np.any(np.array([(u @ G @ v) % p for u in chosen], dtype=np.int64)) if chosen else False:
                continue
            if int(v @ G @ v) % p == 1:
                found = v; break
        if found is None:
            return None
        chosen.append(found)
    Q = np.array(chosen, dtype=np.int64).T % p
    if rank_mod_p(Q, p) != n:
        return None
    M = inv_mod_p(Q, p)
    assert np.array_equal((M.T @ M) % p, G % p), "congruence check failed"
    return M


def run(p, k, m, c, seed=None):
    R = ChainSkewRing(p, k, 2, c)
    sg, betas = find_sigma(R, p, k)
    if sg is None:
        return {"p": p, "k": k, "m": m, "c": c, "sigma": None}
    B = aud.basis_R(R)
    # eps = socle coefficient
    GR = np.array([[int(R.mul(x, sg(y))[0, k - 1]) % p for y in B] for x in B], dtype=np.int64)
    n = 2 * m * k
    G = np.zeros((n, n), dtype=np.int64)
    for j in range(m):
        G[2*k*j:2*k*(j+1), 2*k*j:2*k*(j+1)] = GR
    res = {"p": p, "k": k, "m": m, "c": c, "n": n, "gram_rank_R": int(rank_mod_p(GR, p)),
           "gram_rank_full": int(rank_mod_p(G, p)), "gram_symmetric": bool(np.array_equal(G, G.T)),
           "det_G_square": None, "congruent_to_I": False, "sigma_betas": {f"{a},{b}": v for (a, b), v in betas.items()}}
    det = int(round(np.linalg.det(G.astype(float)))) % p
    res["det_G_mod_p"] = det
    res["det_G_square"] = bool(sqrt_mod_p(det, p) is not None) if det else False
    M = diagonalize_symmetric(G, p, seed) if res["gram_rank_full"] == n else None
    res["coordinate_seed"] = seed
    if M is None:
        res["note"] = "no congruence to identity (det non-square or degenerate); CSS standard form not reached"
        return res
    res["congruent_to_I"] = True
    R_, subs, nn = aud.enumerate_submodules(p, k, c, m)
    assert nn == n
    params = {}
    dual_cont = 0
    for key, Bm in subs.items():
        d = len(key)
        if d == 0 or d == n:
            continue
        Nb = np.array(key, dtype=np.int64)
        dualB = nullspace_mod_p((Nb @ G) % p, p, ncols=n)   # N^B
        if dualB.shape[0] and rank_mod_p(np.vstack([Nb, dualB]), p) != d:
            continue                                         # need N^B subset N
        dual_cont += 1
        kq = 2 * d - n
        if kq < 0:
            continue
        # minimum weight of M v over v in N \ N^B
        best = None
        for co in itertools.product(range(p), repeat=d):
            if not any(co):
                continue
            v = (np.array(co, dtype=np.int64) @ Nb) % p
            if not np.any((Nb @ G @ v) % p):   # v in N^B  <=>  N G v = 0
                continue
                continue
            w = (M @ v) % p
            wt = int(np.count_nonzero(w))
            if best is None or wt < best:
                best = wt
        if best is None:
            continue
        key2 = f"[[{n},{kq},{best}]]_{p}"
        params[key2] = params.get(key2, 0) + 1
    res["dual_containing_nontrivial_submodules"] = dual_cont
    res["quantum_parameters_count"] = params
    return res


if __name__ == "__main__":
    out = {"description": "CSS qudit parameters from submodules with Frobenius-form duality",
           "caveat": "weights in M-coordinates (F_p-basis choice); CSS over F_p (standard qudit construction, not re-derived)",
           "meta": {"python": platform.python_version(), "numpy": np.__version__}, "runs": []}
    for p, k, m, c in [(3, 2, 1, 2), (5, 2, 1, 4), (3, 3, 1, 2), (3, 2, 1, 1), (3, 2, 2, 2), (3, 2, 2, 1)]:
        t0 = time.time()
        r = run(p, k, m, c); r["seconds"] = round(time.time() - t0, 1)
        out["runs"].append(r)
        print({kk: v for kk, v in r.items() if kk != "sigma_betas"}, flush=True)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(out, open(OUT, "w"), indent=2)
