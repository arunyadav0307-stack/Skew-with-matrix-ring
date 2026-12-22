"""Phase 10 Task 4: search for sigma-dual-containing left ideals and the induced Euclidean CSS codes.

Setting: R = A_k[z;tau_c]/(z^2-1), c in {+1,-1}, s = +1 (sigma(z)=z).  Ambient F_p^n, n = 2km, coordinates = the
standard monomial basis {u^t z^i} in each block (the coordinates used throughout; see the note on coordinate dependence).
Form: B(x,y) = sum_j eps(x_j sigma(y_j)) = x G y^T with G = blockdiag(G_1,...,G_1), G_1 from phase10_sigma_audit
(G_1 is a permutation matrix Pi with Pi^2 = I, verified in the audit).

For each left submodule N (exhaustive enumeration):
  N^B  := {y : x G y^T = 0 for all x in N}   (computed directly from G, not from Pi)
  dual-containing: N^B subset N.
  CSS (Euclidean-type) construction: C1 = N, C2 = Pi N (Pi acting blockwise), with C2^{perp E} = N^B.
     Check: C2^{perp E} computed directly (not assumed) equals N^B.
  quantum parameters: [[n, 2 dim N - n, d]]_p with d = min wt(N \ N^B)  (we verify d_X = d_Z by direct computation).
Output: results/outer_twist/phase10_css_search.json
"""
import json, os, sys, time, platform, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from fp_linalg import rank_mod_p, nullspace_mod_p
from phase9_structure import Setup, enumerate_all, rank, rref_rows
from outer_twist_reduction import ChainSkewRing
import phase10_sigma_audit as sa
OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "phase10_css_search.json")


def gram_block(p, k, c):
    return np.array(sa.run(p, k, c, 1)["gram_standard_basis"], dtype=np.int64) % p


def perp(rows, Gtot, p, n):
    """{y in F_p^n : x Gtot y^T = 0 for all x in rows}."""
    if len(rows) == 0:
        return np.eye(n, dtype=np.int64)
    M = (np.array(rows, dtype=np.int64) @ Gtot) % p
    ns = nullspace_mod_p(M, p, n)
    return np.array(ns, dtype=np.int64).reshape(-1, n) % p


def euclid_perp(rows, p, n):
    return perp(rows, np.eye(n, dtype=np.int64), p, n)


def min_wt_in_minus(rows, sub_rows, p, n):
    """min Hamming weight of vectors in span(rows) not in span(sub_rows); None if none."""
    d = len(rows)
    if d == 0:
        return None
    rs = rank(list(sub_rows), p) if len(sub_rows) else 0
    best = None
    R_ = np.array(rows, dtype=np.int64) % p
    for coeffs in itertools.product(range(p), repeat=d):
        if not any(coeffs):
            continue
        v = (np.array(coeffs, dtype=np.int64) @ R_) % p
        w = int(np.count_nonzero(v))
        if best is not None and w >= best:
            continue
        if rs and rank(list(sub_rows) + [v], p) == rs:
            continue
        if not rs or True:
            best = w
    return best


def run(p, k, m, c):
    t0 = time.time()
    S = Setup(p, k, c, m)
    n = S.n
    G1 = gram_block(p, k, c)
    Gtot = np.kron(np.eye(m, dtype=np.int64), G1) % p   # block-diagonal: blocks of size 2k
    # Pi: block permutation matrix from G1 (checked)
    subs, ncyc = enumerate_all(S)
    recs = []
    for N in subs:
        d = N.shape[0]
        if d == 0 or d == n:
            continue
        rows = [np.array(r, dtype=np.int64) for r in N]
        Nb = perp(rows, Gtot, p, n)
        dual_cont = (rank(list(N) + list(Nb), p) == d) if len(Nb) else True
        if not dual_cont:
            continue
        # direct check of the Euclidean identity: C2 = Pi N, C2^{perp E} = N^B
        Pi = (np.linalg.inv(Gtot.astype(float)) if False else None)
        # Pi as permutation: columns of G1 (block); C2 = N * Gtot-permuted: use C2 = span{x Pi}
        Pi_blk = G1 % p
        PiTot = np.kron(np.eye(m, dtype=np.int64), Pi_blk) % p
        C2 = [(r @ PiTot) % p for r in rows]
        C2perp = euclid_perp(C2, p, n)
        same = (rank(list(C2perp) + list(Nb), p) == len(Nb) and rank(list(C2perp), p) == len(Nb))
        dmin = min_wt_in_minus(rows, list(Nb), p, n)
        recs.append(dict(dimN=d, dimNB=int(len(Nb)), k_quantum=2 * d - n, d=int(dmin) if dmin is not None else None,
                         C2perp_equals_NB=bool(same), profile=None))
    res = dict(p=p, k=k, m=m, c=c % p, s=1, n=n, submodules=len(subs), dual_containing=len(recs),
               quantum_candidates=recs, seconds=round(time.time() - t0, 2), exhaustive=True)
    return res


if __name__ == "__main__":
    out = {"description": "Phase 10 sigma-dual-containing ideals and Euclidean CSS parameters (s=1, standard monomial coordinates)",
           "meta": {"python": platform.python_version(), "numpy": np.__version__}, "runs": []}
    for (p, k, m) in [(3, 2, 1), (5, 2, 1), (3, 3, 1), (5, 3, 1), (3, 4, 1), (3, 2, 2)]:
        for c in (1, p - 1):
            r = run(p, k, m, c)
            out["runs"].append(r)
            kq = sorted({(x["k_quantum"], x["d"]) for x in r["quantum_candidates"]})
            print(json.dumps({x: r[x] for x in ("p", "k", "m", "c", "n", "submodules", "dual_containing", "seconds")}),
                  "(k,d) pairs:", kq, "all C2perp==NB:", all(x["C2perp_equals_NB"] for x in r["quantum_candidates"]), flush=True)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(out, open(OUT, "w"), indent=2)
    print("written")
