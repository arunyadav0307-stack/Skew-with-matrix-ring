"""Phase 10 Task 1 (m=2): for the nonsplit submodules of R^2 (p=3,k=2,c=-1) that admit NO diagonal-unit multiple
that is split (exhaustive over diagonal pairs, phase10_m2_diag_units.py), sample random g in GL_2(R) (seed 0,
cap 3000 per ideal) and test whether some x -> x g makes the ideal split.  SAMPLED: a null result is not a proof.
Output results/outer_twist/phase10_m2_gl2_sample.json
"""
import json, os, sys, platform, random
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from phase9_structure import Setup, enumerate_all
from fp_linalg import rank_mod_p
from outer_twist_reduction import ChainSkewRing
OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "phase10_m2_gl2_sample.json")
P, K, M, C = 3, 2, 2, 2


def rand_el(rng, R):
    return np.array([[rng.randrange(P) for _ in range(K)] for _ in range(2)], dtype=np.int64)


def rmul_mat(S, v, g):
    """x = (x_1,...,x_m) in R^m, g in M_m(R) (g[i][j] (2,k) arrays): (x g)_j = sum_i x_i g[i][j]."""
    X = S.vec_to_el(v); R = S.R
    out = np.zeros((M, 2, K), dtype=np.int64)
    for j in range(M):
        acc = R.zero()
        for i in range(M):
            acc = (acc + R.mul(X[i], g[i][j])) % P
        out[j] = acc
    return S.el_to_vec(out)


def is_invertible_mat(S, g):
    """Left-R-linear map x -> x g on R^m is bijective iff F_p-matrix has full rank n."""
    n = S.n
    basis = np.eye(n, dtype=np.int64)
    img = np.array([rmul_mat(S, b, g) for b in basis], dtype=np.int64)
    return rank_mod_p(img, P) == n


def main():
    S = Setup(P, K, C, M); n = S.n; R = S.R
    rng = random.Random(0)
    # diagonal-nonsplit list recomputed exhaustively (same method as phase10_m2_diag_units)
    from phase10_units import full_units
    U = [np.array(u, dtype=np.int64).reshape(2, K) for u in full_units(P, K, C)]
    subs, _ = enumerate_all(S)
    def split(rows):
        return all(S.in_span(rows, S.rmul(r, S.e)) for r in rows)
    def diag_split_exists(rows):
        for g1 in U:
            for g2 in U:
                gs = [g1, g2]
                Ng = []
                for r in rows:
                    X = S.vec_to_el(r)
                    Ng.append(S.el_to_vec(np.stack([R.mul(X[j], gs[j]) for j in range(M)])))
                if split(Ng):
                    return True
        return False
    hard = []; total_nonsplit = 0
    for N in subs:
        d = N.shape[0]
        if d == 0 or d == n: continue
        rows = [np.array(r, dtype=np.int64) for r in N]
        if split(rows): continue
        total_nonsplit += 1
        if not diag_split_exists(rows):
            hard.append(rows)
    print("nonsplit", total_nonsplit, "no diagonal split multiple", len(hard), flush=True)
    found = 0; samples_used = 0; ex = None
    for rows in hard:
        ok = False
        for _ in range(3000):
            g = [[rand_el(rng, R) for _ in range(M)] for _ in range(M)]
            if not is_invertible_mat(S, g):
                continue
            samples_used += 1
            Ng = [rmul_mat(S, r, g) for r in rows]
            if split(Ng):
                ok = True; ex = [[g[i][j].reshape(-1).tolist() for j in range(M)] for i in range(M)]; break
        found += ok
    res = dict(p=P, k=K, m=M, c=C, nonsplit=total_nonsplit, no_diagonal_split_multiple=len(hard),
               gl2_split_found_in_sample=found, gl2_samples_per_ideal_cap=3000, total_invertible_samples_used=samples_used,
               sampled=True, example_gl2=ex, note="SAMPLED over GL_2(R); not found is not a refutation")
    print(json.dumps(res), flush=True)
    json.dump({"description": "Phase 10 m=2 GL_2(R) sampled test for ideals with no diagonal split multiple",
               "meta": {"python": platform.python_version()}, "result": res}, open(OUT, "w"), indent=2)
    print("written")


if __name__ == "__main__":
    main()
