"""Phase 12: fair comparison of twisted (c=-1) and untwisted (c=+1) sigma-dual CSS codes C = M N.

Identical procedure for both c:  same p, k, m, same form (s=+1 sigma-Gram, computed in phase10_sigma_audit),
same CSS convention (C1 = C2 = M N, frames M with M^T M = G), same metric (Hamming weight of F_p^n), same
equivalence (monomial).  For each (p,k,m,c):
  * ideals: exhaustive list of left submodules N of R^m (phase9 enumeration), filtered by N^B subset N;
  * frames: exhaustive (n=4) or random sampling (n>=6, labelled SAMPLED);
  * for each (N, M): k_Q = 2 dim N - n, d = min wt(Mv), v in N \\ N^B  (vectorised over all codewords);
  * weight enumerators of C = MN and C^perp = M N^B (monomial-invariant; used as an inequivalence invariant).
Output results/outer_twist/phase12_compare.json
"""
import json, os, sys, time, platform, random, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from fp_linalg import nullspace_mod_p
from phase9_structure import Setup, enumerate_all
import phase10_sigma_audit as sa
import phase11_frames as pf
OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "phase12_compare.json")


def gram(p, k, m, c):
    G1 = np.array(sa.run(p, k, c, 1)["gram_standard_basis"], dtype=np.int64) % p
    return np.kron(np.eye(m, dtype=np.int64), G1) % p


def ideals(p, k, m, c):
    S = Setup(p, k, c, m); n = S.n
    G = gram(p, k, m, c)
    subs, _ = enumerate_all(S)
    out = []
    for N in subs:
        d = N.shape[0]
        if d == 0 or d == n:
            continue
        N = np.array(N, dtype=np.int64) % p
        Nb = np.array(nullspace_mod_p((N @ G) % p, p, n), dtype=np.int64).reshape(-1, n) % p
        if len(Nb) and pf.rank(list(map(list, N)) + list(map(list, Nb)), p) != d:
            continue
        out.append(dict(N=N, dimN=d, G=G))
    return out, G, n


def codewords(N, p):
    d = N.shape[0]
    co = np.array(list(itertools.product(range(p), repeat=d)), dtype=np.int64)
    return (co @ N) % p, co


def analyse(N, G, frames, p, n):
    """Return list of (d_Q, wtenum_C, wtenum_Cperp) per frame, and identity-frame data."""
    Y, _ = codewords(N, p)
    NG = (N @ G) % p
    inNB = np.all((Y @ NG.T) % p == 0, axis=1)        # codeword y in N^B
    Yq = Y[~inNB]
    rows = []
    for M in frames:
        WA = (Y @ M.T) % p
        wC = np.count_nonzero(WA, axis=1)
        wCp = wC[inNB]
        wq = np.count_nonzero((Yq @ M.T) % p, axis=1)
        dq = int(wq.min()) if len(wq) else None
        rows.append((dq, tuple(np.bincount(wC, minlength=n + 1).tolist()), tuple(np.bincount(wCp, minlength=n + 1).tolist())))
    return rows


def run_case(p, k, m, c, mode, nsample, rng):
    t0 = time.time()
    ids, G, n = ideals(p, k, m, c)
    if mode == "exhaustive":
        frames = pf.all_frames_n4(G, p, n)
    else:
        frames = []
        for _ in range(nsample):
            M = pf.random_frame(G, p, n, rng, tries=30)
            if M is not None:
                frames.append(M)
    results = []
    dmax = None; achievers = 0; classes = {}
    for idx, I in enumerate(ids):
        N = I["N"]; dimN = I["dimN"]
        rows = analyse(N, G, frames, p, n)
        dq_vals = [r[0] for r in rows if r[0] is not None]
        if not dq_vals:
            continue
        loc_max = max(dq_vals)
        dist_hist = {}
        for r in rows:
            if r[0] is None: continue
            dist_hist[r[0]] = dist_hist.get(r[0], 0) + 1
        for r in rows:
            if r[0] is None: continue
            key = (2 * dimN - n, r[0], r[1], r[2])
            classes[key] = classes.get(key, 0) + 1
        results.append(dict(index=idx, dimN=dimN, k_quantum=2 * dimN - n, frames=len(frames),
                            distance_histogram=dist_hist, max_distance=loc_max))
        if dmax is None or loc_max > dmax:
            dmax = loc_max; achievers = 0
        if loc_max == dmax:
            achievers += sum(1 for r in rows if r[0] == dmax)
    return dict(p=p, k=k, m=m, n=n, c=c % p, frame_mode=mode, frames_used=len(frames),
                ideals_dual_containing=len(ids), d_max=dmax, frame_achievers_at_dmax=achievers,
                per_ideal=results, weight_class_keys=len(classes),
                weight_classes_by_dk={f"k={kk}_d={dd}": sum(1 for key in classes if key[0] == kk and key[1] == dd) for kk, dd in sorted({(key[0], key[1]) for key in classes})},
                seconds=round(time.time() - t0, 1))


if __name__ == "__main__":
    rng = random.Random(12)
    cases = [(3, 2, 1, "exhaustive", 0), (5, 2, 1, "exhaustive", 0),
             (3, 3, 1, "sampled", 400), (5, 3, 1, "sampled", 300),
             (3, 4, 1, "sampled", 200), (3, 2, 2, "sampled", 200)]
    out = {"description": "Phase 12 fair comparison c=-1 vs c=+1, sigma-dual CSS codes C=MN",
           "meta": {"python": platform.python_version(), "numpy": np.__version__}, "runs": []}
    for (p, k, m, mode, ns) in cases:
        for c in (p - 1, 1):
            r = run_case(p, k, m, c, mode, ns, rng)
            out["runs"].append(r)
            print(json.dumps({x: r[x] for x in ("p", "k", "m", "c", "n", "frame_mode", "frames_used", "ideals_dual_containing", "d_max", "frame_achievers_at_dmax", "weight_classes_by_dk", "seconds")}), flush=True)
    json.dump(out, open(OUT, "w"), indent=2)
    print("written")
