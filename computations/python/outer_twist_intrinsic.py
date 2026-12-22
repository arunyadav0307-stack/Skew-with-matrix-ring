"""Phase 6: intrinsic duality (no anti-automorphism) and intrinsic weights.

Intrinsic pairing:  P(x,y) = eps( sum_j x_j y_j ),  eps = socle coefficient (coefficient of u^{k-1} z^0).
  - P is F_p-bilinear and nondegenerate on R^m (Frobenius property of eps; Lemma 2 of the duality proof).
  - Annihilator of a left submodule N:   A(N) = { y in R^m : sum_j x_j y_j = 0 for all x in N }.
    A(N) is a RIGHT submodule (sum_j x_j y_j r = (sum x_j y_j) r), dim A(N) = n - dim N, A(A(N)) = N.
  - CSS: X- and Z-stabilizers both from A(N); commute iff A(N) subset N.  K = 2 dim N - n.
    Block distance d = min symbol weight over N \\ A(N).
Intrinsic weights checked: symbol weight (block weight), and the homogeneous weight of Honold for the
Frobenius ring R with generating character chi(x) = exp(2 pi i eps(x) / p).

Outputs results/outer_twist/intrinsic.json
"""
import json, os, sys, itertools, platform, time, cmath
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from outer_twist_reduction import ChainSkewRing
from fp_linalg import rank_mod_p, nullspace_mod_p
import outer_twist_audit_and_codes as aud

OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "intrinsic.json")
P, K = 3, 2


def eps(a, k=K):
    return int(a[0, k - 1]) % P


def ann_of(N_rows, R, m, n):
    """Basis (rows, F_p) of A(N) = {y in F_p^n : sum_j x_j y_j = 0 for all x in N}, computed exactly."""
    rows = []
    B = aud.basis_R(R)
    for x in N_rows:
        xm = x.reshape(m, 2, K)
        # linear map y -> sum_j x_j y_j in R (2K coords); columns indexed by F_p-coordinates of y
        cols = []
        for jj in range(m):
            for bidx, b in enumerate(B):
                # y has single nonzero basis coordinate: block jj, basis element b
                contrib = R.mul(xm[jj], b)  # x_jj * (b in block jj)
                cols.append(contrib.reshape(-1) % P)
        M = np.array(cols, dtype=np.int64).T  # (2K) x n
        rows.append(M)
    big = np.vstack(rows) if rows else np.zeros((0, n), dtype=np.int64)
    return nullspace_mod_p(big, P, ncols=n)


def ann_left(Y_rows, R, m, n):
    """{x in F_p^n : sum_j x_j y_j = 0 for all y in Y} (x unknown, first slot)."""
    rows = []
    B = aud.basis_R(R)
    for y in Y_rows:
        ym = y.reshape(m, 2, K)
        cols = []
        for jj in range(m):
            for b in B:
                contrib = R.mul(b, ym[jj])   # x_jj = b (block jj) contributes b * y_jj
                cols.append(contrib.reshape(-1) % P)
        rows.append(np.array(cols, dtype=np.int64).T)
    big = np.vstack(rows) if rows else np.zeros((0, n), dtype=np.int64)
    return nullspace_mod_p(big, P, ncols=n)


def symbol_wt(v, m):
    return int(np.sum(np.any(v.reshape(m, 2 * K) != 0, axis=1)))


def in_span(rows, v):
    if rows.shape[0] == 0:
        return not np.any(v % P)
    return rank_mod_p(np.vstack([rows, v.reshape(1, -1)]), P) == rank_mod_p(rows, P)


def scan(c, m):
    R = ChainSkewRing(P, K, 2, c)
    n = 2 * K * m
    _, subs, _ = aud.enumerate_submodules(P, K, c, m)
    stats = {"total_nontrivial": 0, "A_is_right_submodule": 0, "dim_A_is_n_minus_dimN": 0,
             "double_annihilator_is_N": 0, "dual_containing": 0}
    params = {}
    for key in subs:
        d = len(key)
        if d == 0 or d == n:
            continue
        stats["total_nontrivial"] += 1
        Nb = np.array(key, dtype=np.int64)
        A = ann_of(Nb, R, m, n)
        if A.shape[0] == n - d:
            stats["dim_A_is_n_minus_dimN"] += 1
        # right-submodule check: y in A -> y*r in A for basis r (right mult on each coordinate)
        ok_right = True
        for y in A:
            for b in aud.basis_R(R):
                yr = np.array([R.mul(y.reshape(m, 2, K)[j], b) for j in range(m)], dtype=np.int64).reshape(-1) % P
                if not in_span(A, yr):
                    ok_right = False
        if ok_right:
            stats["A_is_right_submodule"] += 1
        AA = ann_left(A, R, m, n)   # {x : sum_j x_j y_j = 0 for all y in A}
        if AA.shape[0] == d and all(in_span(Nb, v) for v in AA):
            stats["double_annihilator_is_N"] += 1
        if A.shape[0] == 0 or all(in_span(Nb, v) for v in A):
            stats["dual_containing"] += 1
            if A.shape[0] == 0:
                continue  # trivial stabilizer
            kq = 2 * d - n
            best = None
            for co in itertools.product(range(P), repeat=d):
                if not any(co):
                    continue
                v = (np.array(co, dtype=np.int64) @ Nb) % P
                if in_span(A, v):
                    continue
                w = symbol_wt(v, m)
                best = w if best is None or w < best else best
            if best is not None:
                key2 = f"[[{n} qupits, K={kq}, block d={best}]]"
                params[key2] = params.get(key2, 0) + 1
    return {"c": c, "m": m, "n": n, "stats": stats, "block_params": params}


def homogeneous_check(c):
    """Honold's homogeneous weight on R (m=1 ring) with chi(x)=exp(2 pi i eps(x)/p)."""
    R = ChainSkewRing(P, K, 2, c)
    B = aud.basis_R(R)
    els = [np.array(v, dtype=np.int64).reshape(2, K) for v in itertools.product(range(P), repeat=2 * K)]
    def mul(a, b): return R.mul(a, b)
    def chi(a): return cmath.exp(2j * cmath.pi * eps(a) / P)
    # units: elements with nonzero image in R/J, i.e. invertible; find by brute force (x*y = 1 for some y)
    one = R.one()
    units = [x for x in els if any(np.array_equal(mul(x, y) % P, one) for y in els)]
    def w(x):
        s = sum(chi(mul(x, u)) for u in units)
        return (1 - s / len(units)).real
    W = {tuple(x.reshape(-1)): w(x) for x in els}
    # homogeneity (H1): Rx = Ry  => w(x) = w(y);  (H2): sum_{y in Rx} w(y) = gamma |Rx| for x != 0
    def Rx(x):
        seen = set()
        for r in els:
            seen.add(tuple(mul(r, x).reshape(-1)))
        return seen
    gammas = set()
    for x in els:
        if not x.any():
            continue
        L = Rx(x)
        gammas.add(round(sum(W[t] for t in L) / len(L), 9))
    H1 = all(abs(W[tuple(x.reshape(-1))] - W[tuple(y.reshape(-1))]) < 1e-9
             for x in els for y in els if x.any() and y.any() and Rx(x) == Rx(y))
    return {"c": c, "units": len(units), "gamma_values": sorted(gammas), "H1_ok": bool(H1),
            "weight_values": sorted(set(round(v, 6) for v in W.values()))}


if __name__ == "__main__":
    t0 = time.time()
    out = {"description": "intrinsic pairing P(x,y)=eps(sum x_j y_j), annihilator duality, homogeneous weight check",
           "meta": {"python": platform.python_version(), "numpy": np.__version__, "p": P, "k": K},
           "homogeneous_weight": [], "scans": []}
    for c in [P - 1, 1]:
        out["homogeneous_weight"].append(homogeneous_check(c))
        print("hom", out["homogeneous_weight"][-1], flush=True)
    for c in [P - 1, 1]:
        r = scan(c, 1)
        out["scans"].append(r); print("m=1", r, flush=True)
    for c in [P - 1, 1]:
        r = scan(c, 2)
        out["scans"].append(r); print("m=2", r, flush=True)
    out["seconds"] = round(time.time() - t0, 1)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(out, open(OUT, "w"), indent=2)
    print("written", OUT)
