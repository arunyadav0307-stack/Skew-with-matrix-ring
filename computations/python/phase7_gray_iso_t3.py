"""Phase 7 Step 3: exact search for an F_3-linear isometry (R, 12*w) -> (F_3^18, Hamming).

For each projective multiset from phase7_gray_search_t3.py (a candidate [18,4]_3 code C with
weights {9,12,18}), search for an invertible F_3-linear T: F_3^4 -> F_3^4 (coordinates of R in the
basis z^i u^t, see key() in phase7_weight_gray.py) such that wt_H(a G T) = 12 w(v) for all v,
where a = T v.  Backtracking over the images of the four basis vectors with pruning on the span.
A found T gives an explicit Gray isometry  phi(v) = (v T) G  of R into F_3^18.
Runs for c = 2 (twisted, p-1) and c = 1 (untwisted).
"""
import itertools, json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from outer_twist_reduction import ChainSkewRing
import phase7_weight_gray as p7
import phase7_gray_search_t3 as s3

OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "phase7_gray_iso_t3.json")
P = 3


def homogeneous_by_vector(c):
    R = ChainSkewRing(P, p7.K, 2, c)
    els = p7.elements(R)
    U, w, _ = p7.homogeneous_weight(R, els, c)
    wv = {}
    for x in els:
        v = tuple(int(t) for t in x.reshape(-1) % P)
        wv[v] = round(w[p7.key(x)], 9)
    return wv


def code_weights(points):
    """Hamming weight of codeword a*G for all a in F_3^4, G columns = points (with multiplicity)."""
    vecs = list(itertools.product(range(P), repeat=4))
    wC = {}
    for a in vecs:
        wC[a] = sum(1 for Pt in points if sum(x * y for x, y in zip(a, Pt)) % P != 0)
    return wC


def search(wC, target, limit=1):
    """target: dict v -> required weight (integer). Find invertible T (columns f_i) with wC[T v] = target[v]."""
    vecs = list(itertools.product(range(P), repeat=4))
    basis = [tuple(1 if i == j else 0 for i in range(4)) for j in range(4)]
    sols = []
    def span_vectors(fs):
        out = []
        for coef in itertools.product(range(P), repeat=len(fs)):
            out.append((coef, tuple(sum(c * f[t] for c, f in zip(coef, fs)) % P for t in range(4))))
        return out
    def rec(i, fs):
        if len(sols) >= limit:
            return
        if i == 4:
            sols.append(list(fs)); return
        # candidates for image of basis[i]
        for f in vecs:
            if not any(f):
                continue
            if wC[f] != target[basis[i]]:
                continue
            # independence
            cand = fs + [f]
            if np.linalg.matrix_rank(np.array(cand, dtype=float)) < len(cand):
                # rank over reals is not F_3 rank; check mod 3 independence by brute force
                pass
            ok = True
            # check independence mod 3
            spanset = set()
            for coef, vec in span_vectors(cand):
                if any(coef):
                    if not any(vec):
                        ok = False; break
                    spanset.add(vec)
            if not ok:
                continue
            # check weights on all v supported on first i+1 basis vectors
            good = True
            for coef, vec in span_vectors(cand):
                v = tuple(list(coef) + [0] * (4 - len(coef)))
                if wC[vec] != target[v]:
                    good = False; break
            if not good:
                continue
            rec(i + 1, cand)
            if len(sols) >= limit:
                return
    rec(0, [])
    return sols


def main():
    s3_out = json.load(open(os.path.join(HERE, "..", "..", "results", "outer_twist", "phase7_gray_search_t3.json")))
    # re-enumerate all multisets (the stored file keeps only 10 examples)
    pts = s3.pg_points()
    N = len(pts)
    M = np.array([[1 if sum(a * b for a, b in zip(H, Pt)) % P == 0 else 0 for Pt in pts] for H in pts], dtype=float)
    Minv = np.linalg.inv(M)
    multisets = []
    for Z in itertools.combinations(range(N), 2):
        rest = [i for i in range(N) if i not in Z]
        for NN in itertools.combinations(rest, 2):
            h = np.full(N, 6.0); h[list(Z)] = 0.0; h[list(NN)] = 9.0
            m = Minv @ h; mr = np.round(m)
            if np.max(np.abs(m - mr)) < 1e-7 and np.all(mr >= 0):
                multisets.append([pts[i] for i in range(N) for _ in range(int(mr[i]))])
    results = {}
    for c in (P - 1, 1):
        wv = homogeneous_by_vector(c)
        target = {v: int(round(12 * wv[v])) for v in wv}
        found = None
        tried = 0
        for ms in multisets:
            tried += 1
            wC = code_weights(ms)
            sol = search(wC, target, limit=1)
            if sol:
                found = {"multiset_index": tried - 1, "points": [list(x) for x in ms], "T_columns": [list(f) for f in sol[0]]}
                break
        results[f"c={c}"] = {"multisets_tried": tried, "isometry_found": found is not None,
                             "example": found, "target_weight_multiplicities": {str(k): sum(1 for v in target if target[v] == k) for k in set(target.values())}}
        print("c", c, "tried", tried, "found", found is not None, flush=True)
    out = {"description": "Exact search for F_3-linear isometry (R, 12w) -> Hamming(F_3^18)", "results": results,
           "note": "found isometry is verified below by direct evaluation"}
    # verification of any found isometry
    for c in (P - 1, 1):
        r = results[f"c={c}"]
        if r["example"]:
            T = np.array(r["example"]["T_columns"], dtype=np.int64).T  # columns = images of basis
            G = np.array(r["example"]["points"], dtype=np.int64).T       # 4 x 18
            wv = homogeneous_by_vector(c)
            ok = True
            for v, wt_req in wv.items():
                img = (T @ np.array(v)) % P
                cw = (img @ G) % P
                if int(np.sum(cw != 0)) != int(round(12 * wt_req)):
                    ok = False
            inv = abs(round(np.linalg.det(T))) % P != 0
            r["verified_isometry"] = bool(ok and inv and True)
            print("verify c", c, r["verified_isometry"])
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(out, open(OUT, "w"), indent=2)
    print("written", OUT)


if __name__ == "__main__":
    main()
