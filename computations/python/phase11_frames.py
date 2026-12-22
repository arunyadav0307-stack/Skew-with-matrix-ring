"""Phase 11 Task 1/3: Euclidean frames and the distance of CSS codes C = M N with M^T M = G (sigma-Gram).

G = Gram of B_sigma (s=+1) on F_p^n (blockwise, n = 2km).  A frame is any M in GL_n(F_p) with M^T M = G.
For a left ideal N with N^B subset N (B-dual N^B = {y : N G y^T = 0}) the CSS code C = M N (as columns,
C = {M v : v in N}) satisfies C^{perp,std} = M N^B (PROVED in phase6 docs), so C^perp subset C and
  [[n, 2 dim N - n, d]]_p  with  d = min{ wt(M v) : v in N \\ N^B }.
Two families:
  * exhaustive frame enumeration (n=4): all M with M^T M = G (backtracking over F_p^n);
  * random frame sampling (n = 6, 8): SAMPLED.
Also reproduces the Phase 6 code (M from diagonalize_symmetric, seed None) and the Phase 10 code (M = I on N, weights in standard coordinates).
Output results/outer_twist/phase11_frames.json
"""
import json, os, sys, itertools, platform, random
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from fp_linalg import rank_mod_p, nullspace_mod_p
from phase9_structure import Setup, enumerate_all, rank
import phase10_sigma_audit as sa
OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "phase11_frames.json")


def gram(p, k, m):
    G1 = np.array(sa.run(p, k, p - 1, 1)["gram_standard_basis"], dtype=np.int64) % p
    return np.kron(np.eye(m, dtype=np.int64), G1) % p


def dual_containing_ideals(p, k, m):
    S = Setup(p, k, p - 1, m); n = S.n
    G = gram(p, k, m)
    subs, _ = enumerate_all(S)
    out = []
    for N in subs:
        d = N.shape[0]
        if d == 0 or d == n:
            continue
        rows = [list(map(int, r)) for r in N]
        Nb = np.array(nullspace_mod_p((np.array(rows, dtype=np.int64) @ G) % p, p, n), dtype=np.int64).reshape(-1, n) % p
        if len(Nb) and rank(rows + [list(map(int, y)) for y in Nb], p) != d:
            continue
        out.append(dict(N=np.array(rows, dtype=np.int64), dimN=d, Nb=Nb))
    return out, G, n


def nb_mask(N, G, p, v):
    """True iff v (in F_p^n) lies in N^B = {y : N G y = 0}."""
    return not np.any((N @ G @ v) % p)


def code_distance(N, G, M, p):
    """min wt(M v), v in N \\ N^B; returns None if N \\ N^B empty."""
    d = N.shape[0]; best = None
    for co in itertools.product(range(p), repeat=d):
        if not any(co):
            continue
        v = (np.array(co, dtype=np.int64) @ N) % p
        if nb_mask(N, G, p, v):
            continue
        w = int(np.count_nonzero((M @ v) % p))
        if best is None or w < best:
            best = w
    return best


def random_frame(G, p, n, rng, tries=200):
    """Random M (columns m_i) with m_i . m_j = G_ij; returns None on failure."""
    vecs = [np.array(v, dtype=np.int64) for v in itertools.product(range(p), repeat=n)]
    for _ in range(tries):
        cols = []
        ok = True
        for i in range(n):
            cand = vecs[:]; rng.shuffle(cand)
            pick = None
            for v in cand:
                if all(int(v @ cols[j]) % p == G[i, j] % p for j in range(i)) and int(v @ v) % p == G[i, i] % p:
                    pick = v; break
            if pick is None:
                ok = False; break
            cols.append(pick)
        if ok:
            M = np.array(cols, dtype=np.int64).T % p   # columns = m_i
            assert np.array_equal((M.T @ M) % p, G % p)
            return M
    return None


def all_frames_n4(G, p, n):
    vecs = [np.array(v, dtype=np.int64) for v in itertools.product(range(p), repeat=n)]
    out = []
    def rec(cols):
        i = len(cols)
        if i == n:
            out.append(np.array(cols, dtype=np.int64).T % p); return
        for v in vecs:
            if all(int(v @ cols[j]) % p == G[i, j] % p for j in range(i)) and int(v @ v) % p == G[i, i] % p:
                rec(cols + [v])
    rec([])
    return out


def main():
    res = {"description": "Phase 11 Euclidean-frame distances for CSS codes C=M N, c=-1, s=+1",
           "meta": {"python": platform.python_version(), "numpy": np.__version__}, "cases": []}
    rng = random.Random(0)
    for (p, k, m, mode) in [(3, 2, 1, "exhaustive"), (5, 2, 1, "exhaustive"), (3, 3, 1, "sampled"), (5, 3, 1, "sampled"),
                            (3, 2, 2, "sampled")]:
        ideals, G, n = dual_containing_ideals(p, k, m)
        if mode == "exhaustive":
            frames = all_frames_n4(G, p, n) if n == 4 else None
        else:
            frames = []
            for _ in range(400):
                M = random_frame(G, p, n, rng, tries=30)
                if M is not None:
                    frames.append(M)
        case = {"p": p, "k": k, "m": m, "n": n, "frame_mode": mode, "frames_used": len(frames),
                "dual_containing_ideals": len(ideals), "ideals": []}
        # Phase-10 reference: M = I
        for idx, I in enumerate(ideals):
            N = I["N"]; dists = []
            for M in frames:
                dists.append(code_distance(N, G, M, p))
            dists_valid = [x for x in dists if x is not None]
            dI = code_distance(N, G, np.eye(n, dtype=np.int64), p)
            entry = dict(index=idx, dimN=I["dimN"], k_quantum=2 * I["dimN"] - n,
                         distance_identity_frame=dI,
                         distance_over_frames_min=(min(dists_valid) if dists_valid else None),
                         distance_over_frames_max=(max(dists_valid) if dists_valid else None),
                         frames_with_distance_ge_2=sum(1 for x in dists_valid if x >= 2),
                         frames_tested=len(frames))
            case["ideals"].append(entry)
            print(p, k, m, "ideal", idx, "dimN", I["dimN"], "d(identity frame)", dI,
                  "d over frames min/max", entry["distance_over_frames_min"], entry["distance_over_frames_max"],
                  "frames>=2", entry["frames_with_distance_ge_2"], "/", len(frames), flush=True)
        res["cases"].append(case)
    json.dump(res, open(OUT, "w"), indent=2)
    print("written")


if __name__ == "__main__":
    main()
