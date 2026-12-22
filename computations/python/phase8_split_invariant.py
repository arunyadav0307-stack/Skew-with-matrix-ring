"""Phase 8: a skew-dependent splitting invariant for left submodules of R^m, R = A_k[z;tau_c]/(z^2-1).

R = Re (+) Rf as left R-modules, e = (1+z)/2, f = (1-z)/2 (idempotents, e+f=1, p odd).
For a left submodule N of R^m with V_e = (Re)^m, V_f = (Rf)^m (both left submodules, V_e (+) V_f = R^m):
    defect(N) = dim N - dim(N cap V_e) - dim(N cap V_f) >= 0,
and N is split iff defect(N) = 0.  (N cap V_e + N cap V_f is direct, so defect = dim N - dim(sum) >= 0 always.)
Also computed: dimension and idempotents of the centre Z(R) (exact linear algebra over F_p).

Outputs results/outer_twist/phase8_split.json.  Exhaustive over all left submodules returned by
outer_twist_audit_and_codes.enumerate_submodules (complete enumeration of R^m, not sampling).
"""
import itertools, json, os, sys, platform, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from outer_twist_reduction import ChainSkewRing
from fp_linalg import rank_mod_p, nullspace_mod_p
import outer_twist_audit_and_codes as aud

OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "phase8_split.json")


def span_rows(vectors, p):
    if len(vectors) == 0:
        return np.zeros((0, 0), dtype=np.int64)
    return np.array(vectors, dtype=np.int64) % p


def dim_span(vectors, p):
    if len(vectors) == 0:
        return 0
    return rank_mod_p(np.array(vectors, dtype=np.int64) % p, p)


def analyse_ring(p, k, c):
    R = ChainSkewRing(p, k, 2, c)
    B = aud.basis_R(R)
    mul = lambda a, b: R.mul(a, b) % p
    inv2 = pow(2, -1, p)
    z = R.zero(); z[1, 0] = 1
    one = R.one()
    e = ((one + z) * inv2) % p
    f = ((one - z) * inv2) % p
    info = {"p": p, "k": k, "c": c % p}
    info["e_idempotent"] = bool(np.array_equal(mul(e, e), e))
    info["f_idempotent"] = bool(np.array_equal(mul(f, f), f))
    info["e_central"] = all(np.array_equal(mul(e, b), mul(b, e)) for b in B)
    info["commutative"] = all(np.array_equal(mul(a, b), mul(b, a)) for a in B for b in B)
    # centre: a with a b = b a for all basis b
    rows = []
    for b in B:
        cols = []
        for a in B:
            d = (mul(a, b) - mul(b, a)) % p
            cols.append(d.reshape(-1))
        rows.append(np.array(cols).T)
    M = np.vstack(rows)
    Zbasis = nullspace_mod_p(M, p, ncols=len(B))
    dimZ = len(Zbasis)
    info["centre_dim"] = int(dimZ)
    # central idempotents (nontrivial) by brute force over the centre
    nontriv_idem = 0
    for co in itertools.product(range(p), repeat=dimZ):
        if not any(co):
            continue
        a = np.zeros((2, k), dtype=np.int64)
        for c_, zb in zip(co, Zbasis):
            a = (a + c_ * np.array(zb).reshape(2, k)) % p
        if np.array_equal(mul(a, a), a) and not np.array_equal(a, one % p):
            nontriv_idem += 1
    info["nontrivial_central_idempotents"] = nontriv_idem
    # Re and Rf as F_p subspaces (left ideals)
    Re = [mul(b, e).reshape(-1) for b in B]
    Rf = [mul(b, f).reshape(-1) for b in B]
    info["dim_Re"] = dim_span(Re, p)
    info["dim_Rf"] = dim_span(Rf, p)
    info["dim_Re_plus_Rf"] = dim_span(Re + Rf, p)
    info["e_in_Re_ok"] = bool(np.array_equal(mul(e, e), e))
    return info, R, e, f


def split_census(p, k, c, m):
    info, R, e, f = analyse_ring(p, k, c)
    n = 2 * k * m
    dimR = 2 * k
    # V_e = (Re)^m, V_f = (Rf)^m as F_p-subspaces of F_p^n; basis via unit blocks
    Re_vecs = [mul_(R, b, e, p).reshape(-1) for b in aud.basis_R(R)]
    Rf_vecs = [mul_(R, b, f, p).reshape(-1) for b in aud.basis_R(R)]
    Re_basis = basis_of(Re_vecs, p)
    Rf_basis = basis_of(Rf_vecs, p)
    Ve = []; Vf = []
    for j in range(m):
        for v in Re_basis:
            w = np.zeros(n, dtype=np.int64); w[j * dimR:(j + 1) * dimR] = v; Ve.append(w)
        for v in Rf_basis:
            w = np.zeros(n, dtype=np.int64); w[j * dimR:(j + 1) * dimR] = v; Vf.append(w)
    info["dim_Ve"] = len(Ve); info["dim_Vf"] = len(Vf)
    info["Ve_plus_Vf_is_whole"] = dim_span(Ve + Vf, p) == n
    _, subs, dimV = aud.enumerate_submodules(p, k, c, m)
    total = 0; nonsplit = 0; examples = []
    defect_hist = {}
    for kk in subs:
        d = len(kk)
        if d == 0 or d == dimV:
            continue
        total += 1
        N = [np.array(v, dtype=np.int64) for v in kk]
        dN = d
        dim_e = dim_intersection(N, Ve, n, p)
        dim_f = dim_intersection(N, Vf, n, p)
        defect = dN - dim_e - dim_f
        defect_hist[defect] = defect_hist.get(defect, 0) + 1
        if defect > 0:
            nonsplit += 1
            if len(examples) < 3:
                examples.append({"dimN": dN, "defect": defect, "basis_rows": [list(map(int, r)) for r in kk]})
    return {"p": p, "k": k, "c": c % p, "m": m, "n_qudits_F_p": n, "ring": info,
            "nontrivial_submodules": total, "nonsplit_submodules": nonsplit,
            "defect_histogram": {str(a): b for a, b in sorted(defect_hist.items())},
            "nonsplit_examples": examples}


def mul_(R, a, b, p):
    return R.mul(a, b) % p


def basis_of(vectors, p):
    """Row-reduced basis (list of 1-D arrays) of the span of vectors mod p."""
    if not vectors:
        return []
    M = np.array(vectors, dtype=np.int64) % p
    from fp_linalg import rref_mod_p
    Rm, piv = rref_mod_p(M, p)
    return [np.array(Rm[i], dtype=np.int64) % p for i in range(len(piv))]


def dim_intersection(N, V, n, p):
    if not V:
        return 0
    dN = dim_span(N, p); dV = dim_span(V, p)
    dS = dim_span(N + V, p)
    return dN + dV - dS


def main():
    t0 = time.time()
    cases = [(3, 2, 2, 1), (3, 2, 2, 2), (5, 2, 1, 1), (5, 2, 1, 4), (3, 3, 1, 1), (3, 3, 1, 2)]
    res = {"description": "Phase 8 splitting invariant: defect(N)=dim N - dim(N cap Re^m) - dim(N cap Rf^m)",
           "meta": {"python": platform.python_version(), "numpy": np.__version__}, "cases": []}
    for (p, k, m, c) in cases:
        r = split_census(p, k, c, m)
        res["cases"].append(r)
        print(p, k, m, c, "total", r["nontrivial_submodules"], "nonsplit", r["nonsplit_submodules"],
              "centre", r["ring"]["centre_dim"], "central idem", r["ring"]["nontrivial_central_idempotents"],
              "e central", r["ring"]["e_central"], flush=True)
    res["seconds"] = round(time.time() - t0, 1)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(res, open(OUT, "w"), indent=2)
    print("written", OUT)


if __name__ == "__main__":
    main()
