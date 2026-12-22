"""Phase 9: exact structural census for the outer-skew ring R = A_k[z;tau_c]/(z^2-1), c in {+1,-1}.

Ambient module: M = R^m (row vectors, left R-action componentwise). Elements of F_p^n, n = 2km,
reshaped as (m, 2, k): entry [j, i, t] = coefficient of u^t z^i in coordinate j.

Definitions (exact F_p arithmetic):
  * Submodules: all left R-submodules of M, enumerated exhaustively as sums of cyclic submodules Rx.
  * split(N):    N e subset N, where x e is componentwise right multiplication by e=(1+z)/2.
                 Equivalent to N = (N cap Re^m) + (N cap Rf^m) (direct, since Re cap Rf = 0).
  * A(N):        {y in F_p^n : sum_j x_j y_j = 0 in R for all x in N}   (the convention of
                 outer_twist_intrinsic.ann_of; a right submodule, dim A(N) = n - dim N).
  * dual-containing: A(N) subset N.
  * radical profile: (dim u^t N)_{t=0..k}  (J = uR, JN = uN).
Outputs results/outer_twist/phase9_structure.json.
"""
import json, os, sys, time, platform
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from outer_twist_reduction import ChainSkewRing
from fp_linalg import rank_mod_p, nullspace_mod_p, rref_mod_p
import outer_twist_audit_and_codes as aud

OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "phase9_structure.json")


def rank(rows, p):
    rows = [np.asarray(r, dtype=np.int64) % p for r in rows]
    return rank_mod_p(np.array(rows, dtype=np.int64), p) if rows else 0


def rref_rows(rows, p):
    if not rows:
        return np.zeros((0, 0), dtype=np.int64)
    M = np.array(rows, dtype=np.int64) % p
    Rm, piv = rref_mod_p(M, p)
    return Rm[:len(piv)]


def key_of(rows, p):
    if not rows:
        return ()
    Rm = rref_rows(rows, p)
    return tuple(map(tuple, Rm.tolist()))


class Setup:
    def __init__(self, p, k, c, m):
        self.p, self.k, self.c, self.m = p, k, c % p, m
        self.R = ChainSkewRing(p, k, 2, c)
        self.n = 2 * k * m
        self.B = aud.basis_R(self.R)           # 2k basis elements of R
        self.e = self._idem(+1)
        self.f = self._idem(-1)
        self.u = self.R.zero(); self.u[0, 1] = 1

    def _idem(self, s):
        R = self.R; z = R.zero(); z[1, 0] = 1
        x = R.one() if s == 1 else (R.one() - z)
        if s == 1:
            x = (R.one() + z) * pow(2, -1, self.p) % self.p
        else:
            x = (R.one() - z) * pow(2, -1, self.p) % self.p
        return x % self.p

    # vectors in F_p^n <-> arrays (m,2,k)
    def vec_to_el(self, v):
        return np.asarray(v, dtype=np.int64).reshape(self.m, 2, self.k) % self.p

    def el_to_vec(self, X):
        return (X.reshape(-1)) % self.p

    def lmul(self, r, v):
        """r * v, componentwise left multiplication."""
        X = self.vec_to_el(v); R = self.R
        out = np.stack([R.mul(r, X[j]) for j in range(self.m)])
        return self.el_to_vec(out)

    def rmul(self, v, r):
        X = self.vec_to_el(v); R = self.R
        out = np.stack([R.mul(X[j], r) for j in range(self.m)])
        return self.el_to_vec(out)

    def cyclic(self, x):
        return [self.lmul(b, x) for b in self.B]

    def sub_closure(self, rows):
        return rref_rows(rows, self.p) if rows else np.zeros((0, self.n), dtype=np.int64)

    def ann(self, N_rows):
        """A(N) = {y : sum_j x_j y_j = 0 for all x in N}, as a basis (rows) of F_p^n."""
        R, p, m, k = self.R, self.p, self.m, self.k
        eqs = []
        for x in N_rows:
            X = self.vec_to_el(x)
            # matrix of y -> sum_j x_j y_j in F_p^{2k}; column index = (j, basis b)
            cols = []
            for j in range(m):
                for b in self.B:
                    cols.append(self.el_to_vec(R.mul(X[j], b)))
            Mx = np.array(cols, dtype=np.int64).T % p      # shape (2k, n)
            eqs.extend(Mx.tolist())
        if not eqs:
            return np.eye(self.n, dtype=np.int64)
        E = np.array(eqs, dtype=np.int64) % p
        ns = nullspace_mod_p(E, p, self.n)
        return np.array(ns, dtype=np.int64).reshape(-1, self.n) % p if len(ns) else np.zeros((0, self.n), dtype=np.int64)

    def in_span(self, rows, v):
        return rank(list(rows) + [v], self.p) == rank(list(rows), self.p)


def enumerate_all(S):
    """Exhaustive enumeration of all left submodules of M = R^m (as sums of cyclic ones)."""
    p, n = S.p, S.n
    cyc = {}
    for idx in range(p ** n):
        x = np.array(np.unravel_index(idx, (p,) * n), dtype=np.int64)
        if not x.any():
            continue
        basis = S.sub_closure(S.cyclic(x))
        key = tuple(map(tuple, basis.tolist()))
        if key not in cyc:
            cyc[key] = basis
    cyc_list = list(cyc.values())
    subs = {(): np.zeros((0, n), dtype=np.int64)}
    frontier = [np.zeros((0, n), dtype=np.int64)]
    while frontier:
        new = []
        for N in frontier:
            for D in cyc_list:
                S2 = S.sub_closure(list(N) + list(D)) if len(N) else D
                key = tuple(map(tuple, S2.tolist()))
                if key not in subs:
                    subs[key] = S2
                    new.append(S2)
        frontier = new
    return list(subs.values()), len(cyc_list)


def analyse(S, N):
    p, n, k = S.p, S.n, S.k
    d = N.shape[0]
    rows = [r for r in N]
    split = all(S.in_span(rows, S.rmul(r, S.e)) for r in rows)
    A = S.ann(rows)
    dA = A.shape[0]
    dual_containing = all(S.in_span(rows, a) for a in A) if dA else True
    hull = d + dA - rank(list(N) + list(A), p) if dA else 0
    prof = []
    for t in range(k + 1):
        # dim u^t N
        ut = S.zero_el = None
        ut_rows = []
        for r in rows:
            x = r
            for _ in range(t):
                x = S.lmul(S.u, x)
            ut_rows.append(x)
        prof.append(rank(ut_rows, p))
    return dict(dimN=d, split=bool(split), dual_containing=bool(dual_containing),
                dimA=int(dA), hull=int(hull), radical_profile=prof)


def census(p, k, c, m):
    t0 = time.time()
    S = Setup(p, k, c, m)
    subs, ncyc = enumerate_all(S)
    recs = []
    for N in subs:
        if N.shape[0] == 0 or N.shape[0] == S.n:
            continue
        recs.append(analyse(S, N))
    summary = {"p": p, "k": k, "m": m, "c": c % p, "n": S.n,
             "cyclic_submodules": ncyc, "nontrivial_submodules": len(recs),
             "exhaustive": True}
    summary["nonsplit"] = sum(not r["split"] for r in recs)
    summary["dual_containing"] = sum(r["dual_containing"] for r in recs)
    summary["dual_containing_nonsplit"] = sum(r["dual_containing"] and not r["split"] for r in recs)
    prof_dc = {}
    for r in recs:
        if r["dual_containing"]:
            key = f"split={r['split']} profile={r['radical_profile']} dimN={r['dimN']}"
            prof_dc[key] = prof_dc.get(key, 0) + 1
    summary["dual_containing_by_profile"] = prof_dc
    summary["seconds"] = round(time.time() - t0, 2)
    return summary


if __name__ == "__main__":
    cases = [(3, 2, 1), (5, 2, 1), (3, 3, 1), (7, 2, 1), (5, 3, 1), (3, 4, 1), (3, 2, 2)]
    out = {"description": "Phase 9 exhaustive structural census (c=+-1)",
           "meta": {"python": platform.python_version(), "numpy": np.__version__}, "runs": []}
    for (p, k, m) in cases:
        for c in (p - 1, 1):
            r = census(p, k, c, m)
            out["runs"].append(r)
            print(json.dumps({x: r[x] for x in r if x != "dual_containing_by_profile"}), flush=True)
            print("   dual-containing by profile:", r["dual_containing_by_profile"], flush=True)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(out, open(OUT, "w"), indent=2)
    print("written", OUT)
