"""Session-3 script: (A) exact structural audit of R = A_k[z;tau_c]/(z^2-1);
(B) exhaustive enumeration of left R-submodules of R^m (m = 1, 2) and their
symbol-Hamming distances, compared with the UNTWISTED ring A_k[z]/(z^2-1) (c = 1).

Conventions (same as outer_twist_reduction.py):
  element of R = array (2, k): entry [i, t] = coefficient of u^t z^i;
  rule z a = tau(a) z, tau(u^t) = c^t u^t; z^2 = 1.
Left submodule of R^m: F_p-subspace closed under left multiplication by R.
Since R is spanned over F_p by its basis b_j, a subspace N is a left submodule
iff b_j * N subset N for all basis elements b_j.  All submodules are generated
as sums of cyclic submodules R*v (v in R^m); we enumerate the full lattice.

Outputs: results/outer_twist/audit_and_codes.json
"""
import json, os, sys, platform, itertools, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from fp_linalg import rref_mod_p
from outer_twist_reduction import ChainSkewRing

OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "audit_and_codes.json")


def basis_R(R):
    B = []
    for i in range(R.n):
        for t in range(R.k):
            e = R.zero(); e[i, t] = 1; B.append(e)
    return B


def audit_structure(p, k, c):
    R = ChainSkewRing(p, k, 2, c)
    one = R.one()
    z = R.zero(); z[1, 0] = 1
    e = ((one + z) * pow(2, -1, p)) % p  # (1+z)/2
    f = ((one - z) * pow(2, -1, p)) % p
    idem = (np.array_equal(R.mul(e, e) % p, e % p) and np.array_equal(R.mul(f, f) % p, f % p)
            and not R.mul(e, f).any() and np.array_equal((e + f) % p, one % p))
    # Peirce pieces: dimension of e R e, e R f, f R e, f R f  (span of basis products)
    def peirce_dim(a, b):
        vecs = [R.mul(R.mul(a, x), b).reshape(-1) % p for x in basis_R(R)]
        M = np.array(vecs, dtype=np.int64)
        _, piv = rref_mod_p(M, p)
        return len(piv)
    dims = {"eRe": peirce_dim(e, e), "eRf": peirce_dim(e, f), "fRe": peirce_dim(f, e), "fRf": peirce_dim(f, f)}
    # twisted commutation rule e u^t = u^t (e if c^t = 1 else f)
    rule_ok = True
    for t in range(k):
        ut = R.zero(); ut[0, t] = 1
        target = e if pow(c, t, p) == 1 else f
        rule_ok &= np.array_equal(R.mul(e, ut) % p, R.mul(ut, target) % p)
    # Is R commutative?
    comm = all(np.array_equal(R.mul(x, y) % p, R.mul(y, x) % p) for x in basis_R(R) for y in basis_R(R))
    return {"p": p, "k": k, "c": c, "idempotents_ok": bool(idem), "peirce_dims": dims,
            "twisted_commutation_rule_ok": bool(rule_ok), "commutative": bool(comm), "dim_R": 2 * k}


def rowspace_key(vectors, p):
    if len(vectors) == 0:
        return ()
    M = np.array(vectors, dtype=np.int64) % p
    Rm, _ = rref_mod_p(M, p)
    return tuple(map(tuple, Rm.tolist()))


def left_mult_vectors(R, v, m):
    """All b*v for basis b of R, where v is a vector of m ring elements (array (m,2,k)).
    Returns F_p-vectors (flattened, length m*2k)."""
    out = []
    for b in basis_R(R):
        w = np.array([R.mul(b, v[j]) for j in range(m)], dtype=np.int64) % p_global
        out.append(w.reshape(-1))
    return out


p_global = 3


def enumerate_submodules(p, k, c, m):
    """Enumerate all left R-submodules of R^m (as RREF keys) and return list of basis matrices."""
    global p_global
    p_global = p
    R = ChainSkewRing(p, k, 2, c)
    dimV = m * 2 * k
    # all vectors of R^m
    allvecs = list(itertools.product(range(p), repeat=dimV))
    cyc = {}
    for v in allvecs:
        arr = np.array(v, dtype=np.int64).reshape(m, 2, k)
        gens = left_mult_vectors(R, arr, m)
        key = rowspace_key(gens, p)
        if key not in cyc:
            cyc[key] = gens
    # lattice of sums of cyclic submodules
    subs = {}
    for key in cyc:
        subs[key] = np.array(key, dtype=np.int64) if len(key) else np.zeros((0, dimV), dtype=np.int64)
    keys = list(subs.keys())
    frontier = list(keys)
    seen = set(keys)
    while frontier:
        new = []
        for A in frontier:
            for B in keys:
                S = np.vstack([subs[A], subs[B]]) if (len(subs[A]) + len(subs[B])) else np.zeros((0, dimV), dtype=np.int64)
                key = rowspace_key(S, p) if len(S) else ()
                if key not in seen:
                    seen.add(key); new.append(key)
                    subs[key] = np.array(key, dtype=np.int64) if len(key) else np.zeros((0, dimV), dtype=np.int64)
        keys = list(seen)
        frontier = new
    return R, subs, dimV


def symbol_min_distance(p, k, m, basis_mat):
    """Symbol Hamming distance over R (m coordinates, each in R): min #nonzero coords."""
    dimV = m * 2 * k
    if len(basis_mat) == 0:
        return None
    best = None
    coeffs = itertools.product(range(p), repeat=len(basis_mat))
    for co in coeffs:
        if not any(co):
            continue
        w = (np.array(co, dtype=np.int64) @ basis_mat) % p
        blocks = w.reshape(m, 2 * k)
        wt = int(np.sum(np.any(blocks != 0, axis=1)))
        if best is None or wt < best:
            best = wt
    return best


def run_family(p, k, m):
    res = {}
    for label, c in [("skew_c=-1", p - 1), ("untwisted_c=1", 1)]:
        t0 = time.time()
        R, subs, dimV = enumerate_submodules(p, k, c, m)
        dims = {}
        dists = {}
        for key, B in subs.items():
            d = len(key)
            dims[d] = dims.get(d, 0) + 1
            if d > 0 and d <= 6:
                # minimum distance (only for small dimension to keep it exact and fast)
                md = symbol_min_distance(p, k, m, np.array(key, dtype=np.int64))
                dists.setdefault(d, {}).setdefault(md, 0)
                dists[d][md] += 1
        res[label] = {"c": c, "total_submodules": len(subs), "count_by_F_p_dim": {str(a): b for a, b in sorted(dims.items())},
                      "symbol_min_distance_hist_by_dim(dim<=6)": {str(a): {str(b): cnt for b, cnt in sorted(h.items())} for a, h in sorted(dists.items())},
                      "seconds": round(time.time() - t0, 2)}
    return res


if __name__ == "__main__":
    out = {"description": "Session 3 audit and enumeration of left submodules of R^m, R = A_k[z;tau]/(z^2-1)",
           "meta": {"python": platform.python_version(), "numpy": np.__version__}, "structure": [], "enumeration": {}}
    for p, k, c in [(3, 2, 2), (5, 2, 4), (3, 3, 2)]:
        out["structure"].append(audit_structure(p, k, c))
    cases = [(3, 1, 1), (3, 2, 1), (5, 2, 1), (3, 2, 2)]  # (p,k,m)
    for p, k, m in cases:
        key = f"p{p}_k{k}_m{m}"
        out["enumeration"][key] = run_family(p, k, m)
        print(key, json.dumps({a: b["total_submodules"] for a, b in out["enumeration"][key].items()}), flush=True)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as fh:
        json.dump(out, fh, indent=2)
    print("structure:", json.dumps(out["structure"]))
