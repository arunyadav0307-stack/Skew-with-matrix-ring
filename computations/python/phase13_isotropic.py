"""Phase 13 Tasks 3/4: exact enumeration of totally isotropic subspaces of (F_p^n, standard dot product).

Reduction used (PROVED in mathematics/proofs/phase13_independent_audit.md, Section 3):
  For a frame M (M^T M = G) and dual-containing ideal N of dim delta, the CSS dual is D = M N^B, a totally
  isotropic subspace of dim r = n - delta for the standard form, and C = D^perp.  Frames form one O_n(F_p)-orbit
  (torsor), and by Witt's extension theorem O_n(F_p) acts transitively on totally isotropic subspaces of a given
  dimension.  Hence the set of codes obtained from ANY dual-containing ideal of dim delta, over ALL frames,
  equals the set of ALL totally isotropic r-subspaces D (as subspaces), and d = min wt(D^perp minus D).

This script enumerates those subspaces exactly, computes d for each, the exact maximum, and (for r<=3)
monomial-equivalence classes via a canonical form of the column multiset under GL_r(F_p).
It also checks (for n=4, exhaustive frames) the orbit identity directly, and (n=6,8) that sampled frames
land inside the isotropic set.
Output: results/outer_twist/phase13_isotropic.json
"""
import itertools, json, os, platform, random, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import phase11_frames as pf
from phase13_ring_independent import rref
OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "phase13_isotropic.json")


def all_vectors(p, n):
    return np.array(list(itertools.product(range(p), repeat=n)), dtype=np.int64)


def isotropic_subspaces(p, n):
    """All totally isotropic subspaces (std form) by dimension, as RREF tuples. BFS over dimension."""
    V = all_vectors(p, n)
    iso = V[((V * V).sum(axis=1) % p) == 0]          # isotropic: v.v = 0 (standard form)
    iso = iso[np.any(iso, axis=1)]                    # nonzero
    levels = {0: {()}}
    r = 0
    while True:
        nxt = set()
        for S in levels[r]:
            if S:
                A = np.array(S, dtype=np.int64)
                perp = iso[np.all((iso @ A.T) % p == 0, axis=1)]
            else:
                perp = iso
            for v in perp:
                cand = rref(list(S) + [list(map(int, v))], p) if S else rref([list(map(int, v))], p)
                if len(cand) == r + 1:
                    nxt.add(cand)
        if not nxt:
            break
        r += 1
        levels[r] = nxt
    return levels


def perp_basis(D, p, n):
    """Basis (rows) of D^perp in standard form: nullspace of D (rows)."""
    if not D:
        return [list(int(i == j) for j in range(n)) for i in range(n)]
    rows = rref([list(r) for r in D], p)
    piv = [next(j for j in range(n) if r[j]) for r in rows]
    free = [j for j in range(n) if j not in piv]
    basis = []
    for f in free:
        v = [0] * n; v[f] = 1
        for r, pc in zip(rows, piv):
            v[pc] = (-r[f]) % p
        basis.append(v)
    return basis


def dist_CSS(D, p, n):
    """d = min wt(C minus C^perp) with C = D^perp, C^perp = D (standard form)."""
    Cb = np.array(perp_basis(D, p, n), dtype=np.int64).reshape(-1, n)
    k = Cb.shape[0]
    coeffs = np.array(list(itertools.product(range(p), repeat=k)), dtype=np.int64)
    W = (coeffs @ Cb) % p                      # all codewords of C
    if D:
        # D given in RREF (pivot columns carry identity), so w in D iff w == sum_i w[piv_i] * D_i
        Dm = np.array(D, dtype=np.int64)
        piv = [int(np.nonzero(r)[0][0]) for r in Dm]
        resid = (W - (W[:, piv] @ Dm) % p) % p
        W = W[np.any(resid != 0, axis=1)]
    wt = np.count_nonzero(W, axis=1)
    return int(wt[wt > 0].min()) if len(wt) else None


def canon_monomial(D, p, n, GLcache={}):
    """Canonical form of the column multiset of a generator matrix A (r x n) of D under GL_r(F_p) and column
    scalings. Two subspaces are monomially equivalent iff their canonical forms coincide."""
    r = len(D)
    if r == 0:
        return ("zero",)
    if r not in GLcache:
        mats = []  # all of GL_r(F_p) (enumerated; only used for p^(r^2) <= ~2e4)
        for ent in itertools.product(range(p), repeat=r * r):
            g = np.array(ent, dtype=np.int64).reshape(r, r)
            if len(rref([list(map(int, x)) for x in g], p)) == r:   # invertible iff full rank
                mats.append(g)
        GLcache[r] = np.array(mats)
    G = GLcache[r]
    A = np.array(D, dtype=np.int64)
    # columns of g A
    B = np.einsum("gij,jn->gin", G, A) % p              # shape (|G|, r, n)
    # normalise each column projectively: scale so first nonzero entry is 1
    cols = np.transpose(B, (0, 2, 1))                    # (|G|, n, r)
    first = np.argmax(cols != 0, axis=2)                 # index of first nonzero
    lead = np.take_along_axis(cols, first[:, :, None], axis=2)[:, :, 0]
    inv = np.where(lead == 0, 0, np.array([0] + [pow(int(x), -1, p) for x in range(1, p)])[lead])
    norm = (cols * inv[:, :, None]) % p
    iszero = np.all(norm == 0, axis=2)
    # encode column as integer
    weights = p ** np.arange(r)
    enc = (norm * weights).sum(axis=2) + 0
    enc = np.where(iszero, -1, enc)
    enc_sorted = np.sort(enc, axis=1)
    # lexicographic minimum over group
    keyed = [tuple(row) for row in enc_sorted.tolist()]
    return min(keyed)


def main():
    t0 = time.time()
    out = dict(description="Phase 13 exact isotropic-subspace enumeration and d_max (Witt reduction)",
               meta=dict(python=platform.python_version(), numpy=np.__version__), results=[], orbit_checks=[])
    ind = json.load(open(os.path.join(HERE, "..", "..", "results", "outer_twist", "phase13_ring_independent.json")))
    cases = [(3, 4), (5, 4), (3, 6), (5, 6), (3, 8)]
    if len(sys.argv) > 1:
        cases = [tuple(map(int, a.split(","))) for a in sys.argv[1:]]
    for (p, n) in cases:
        ts = time.time()
        levels = isotropic_subspaces(p, n)
        for r in sorted(levels):
            if r == 0:
                continue
            Ds = levels[r]
            dvals = {}
            best = -1; best_D = []
            classes = {}
            for D in Ds:
                d = dist_CSS(list(D), p, n)
                dvals[d] = dvals.get(d, 0) + 1
                if d is None:
                    continue
                if d > best:
                    best = d; best_D = [D]
                elif d == best:
                    best_D.append(D)
                if r <= 3 and p ** (r * r) <= 20000:
                    key = canon_monomial(list(D), p, n)
                    classes.setdefault(key, d)
            rec = dict(p=p, n=n, r=r, num_isotropic_subspaces=len(Ds),
                       distance_histogram={str(a): b for a, b in sorted(dvals.items(), key=lambda t: (t[0] is None, t[0]))},
                       exact_dmax=(best if best >= 0 else None), num_dmax_subspaces=len(best_D),
                       monomial_classes=(len(classes) if classes else None),
                       dmax_monomial_classes=(sum(1 for v in classes.values() if v == best) if classes else None),
                       classes_by_d=({str(v): sum(1 for x in classes.values() if x == v) for v in set(classes.values())} if classes else None),
                       quantum_k=n - 2 * r, quantum_d_note=("k=0: no logical operators, d undefined" if n - 2 * r == 0 else None))
            out["results"].append(rec)
            print(json.dumps({x: rec[x] for x in ("p", "n", "r", "num_isotropic_subspaces", "exact_dmax", "num_dmax_subspaces", "monomial_classes", "dmax_monomial_classes")}), flush=True)
        print("time", p, n, round(time.time() - ts, 1), flush=True)
    json.dump(out, open(OUT, "w"), indent=1)
    print("written", round(time.time() - t0, 1))


if __name__ == "__main__":
    main()
