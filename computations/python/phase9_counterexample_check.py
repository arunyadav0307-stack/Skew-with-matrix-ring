"""Phase 9 Task 1: independent check of dual-containing nonsplit counterexamples (c=-1, m=1).

Recomputes, for each dual-containing left ideal N of R = A_k[z;tau]/(z^2-1), with p=3 or 5, k=3,4:
  * N is a left ideal (closed under left multiplication by u and z, computed directly);
  * A(N) = {y in R : N y = 0} is dimension 2k - dim N and lies in N  (dual-containing);
  * N e not contained in N (nonsplit);
  * delta(N) = dim N - dim(N cap Re) - dim(N cap Rf)  and the gluing length.
Uses an independent implementation (plain Python lists, own rank over F_p) so it does not rely on
phase9_structure.py.  Writes results/outer_twist/phase9_counterexample_check.json.
"""
import json, os, itertools, platform, sys

def mul(a, b, p, k, c):
    """Elements of R as dict-free lists of length 2k: index i*k+t = coeff of z^i u^t, i in {0,1}.
    Relation z a = tau(a) z, tau(u^t)= c^t u^t, z^2=1."""
    out = [0] * (2 * k)
    for i in range(2):
        for j in range(2):
            for s in range(k):
                if a[i * k + s] == 0:
                    continue
                for t in range(k):
                    if b[j * k + t] == 0:
                        continue
                    # a_i u^s z^i * b_j u^t z^j = a u^s c^{i t} u^t z^{i} z^{j}   (z^i u^t = c^{i t} u^t z^i)
                    coef = a[i * k + s] * b[j * k + t] * pow(c, i * t, p)
                    deg_u = s + t
                    if deg_u >= k:
                        continue
                    ij = (i + j) % 2
                    out[ij * k + deg_u] = (out[ij * k + deg_u] + coef) % p
    return out

def rref(rows, p, n):
    M = [[x % p for x in r] for r in rows]
    piv_rows = []; r = 0
    for col in range(n):
        pr = None
        for i in range(r, len(M)):
            if M[i][col] % p:
                pr = i; break
        if pr is None: continue
        M[r], M[pr] = M[pr], M[r]
        inv = pow(M[r][col], -1, p)
        M[r] = [(x * inv) % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][col]:
                f = M[i][col]
                M[i] = [(x - f * y) % p for x, y in zip(M[i], M[r])]
        r += 1
    return [row for row in M if any(row)]

def rank(rows, p, n): return len(rref(rows, p, n))

def in_span(rows, v, p, n): return rank(rows + [v], p, n) == rank(rows, p, n)

def ideal_gen(x, p, k, c):
    """Left ideal R x = span{ b x : b in basis }  (R is spanned by z^i u^t)."""
    n = 2 * k
    rows = []
    for i in range(2):
        for t in range(k):
            b = [0] * n; b[i * k + t] = 1
            rows.append(mul(b, x, p, k, c))
    return rref(rows, p, n)

def ann_left(N, p, k, c):
    """A = {y : x y = 0 for all x in basis(N)}  (linear in y)."""
    n = 2 * k
    eqs = []  # each x gives n equations (coords of x*y) linear in y
    for x in N:
        cols = []
        for i in range(2):
            for t in range(k):
                b = [0] * n; b[i * k + t] = 1
                cols.append(mul(x, b, p, k, c))  # x * basis_y
        # matrix rows: coordinate q of result, columns = y basis
        for q in range(n):
            eqs.append([cols[col][q] for col in range(n)])
    # nullspace of eqs (as linear system in y)
    E = rref(eqs, p, n) if eqs else []
    pivots = []
    for row in E:
        pivots.append(next(i for i, x in enumerate(row) if x))
    free = [j for j in range(n) if j not in pivots]
    basis = []
    for fcol in free:
        v = [0] * n; v[fcol] = 1
        for row, pc in zip(E, pivots):
            v[pc] = (-row[fcol]) % p
        basis.append(v)
    return basis

def run(p, k, c):
    n = 2 * k
    e = [0] * n; f = [0] * n
    h = pow(2, -1, p)
    # e=(1+z)/2, f=(1-z)/2
    e[0] = h; e[k] = h
    f[0] = h; f[k] = (-h) % p
    results = []
    seen = set()
    # enumerate cyclic left ideals then sums (exhaustive for these sizes)
    vecs = list(itertools.product(range(p), repeat=n))
    cyc = set()
    for x in vecs:
        if any(x):
            cyc.add(tuple(map(tuple, ideal_gen(list(x), p, k, c))))
    cyc = [list(map(list, C)) for C in cyc]
    subs = {tuple(): []}
    frontier = [[]]
    while frontier:
        nf = []
        for N in frontier:
            for D in cyc:
                S = rref(N + D, p, n) if N else D
                key = tuple(map(tuple, S))
                if key not in subs:
                    subs[key] = S; nf.append(S)
        frontier = nf
    for key, N in subs.items():
        d = len(N)
        if d == 0 or d == n: continue
        A = ann_left(N, p, k, c)
        if not all(in_span(N, a, p, n) for a in A):  # A subset N ?
            continue
        # nonsplit: N e subset N ?
        Ne = [mul(x, e, p, k, c) for x in N]
        split = all(in_span(N, v, p, n) for v in Ne)
        # Re = span{ a e }, Rf = span{ a f }
        Re = ideal_gen(e, p, k, c); Rf = ideal_gen(f, p, k, c)
        dRe = rank(N + Re, p, n); dNRe = d + len(Re) - dRe
        dRf = rank(N + Rf, p, n); dNRf = d + len(Rf) - dRf
        delta = d - dNRe - dNRf
        results.append(dict(dimN=d, dimA=len(A), split=split, delta=delta,
                            basis_N=N, basis_A=A))
    return results

if __name__ == "__main__":
    out = {"description": "independent recheck of dual-containing nonsplit left ideals, c=-1, m=1",
           "meta": {"python": platform.python_version()}, "runs": []}
    for p, k in [(3, 2), (3, 3), (5, 2), (5, 3), (3, 4)]:
        res = run(p, k, p - 1)
        dc = len(res)
        ns = [r for r in res if not r["split"]]
        entry = {"p": p, "k": k, "m": 1, "c": p - 1, "dual_containing": dc,
                 "dual_containing_nonsplit": len(ns),
                 "delta_hist_nonsplit": {str(d): sum(1 for r in ns if r["delta"] == d) for d in sorted({r["delta"] for r in ns})},
                 "examples_nonsplit": [{"dimN": r["dimN"], "delta": r["delta"], "basis_N": r["basis_N"], "basis_A": r["basis_A"]} for r in ns[:3]]}
        out["runs"].append(entry)
        print(json.dumps({x: entry[x] for x in entry if x != "examples_nonsplit"}), flush=True)
    OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "results", "outer_twist", "phase9_counterexample_check.json")
    json.dump(out, open(OUT, "w"), indent=2)
    print("written")
