"""Phase 12 Task 4: where can a twisted advantage come from?

For m=1, (p,k) in {(3,2),(5,2),(3,3),(5,3),(3,4)}:
  1. The Gram matrix G_sigma (s=+1) is the same permutation matrix for c=+1 and c=-1 (checked).
  2. Compare the sigma-dual-containing ideals of R_{+} (c=+1) and R_{-} (c=-1) as SUBSETS of F_p^{2k}.
  3. For each ideal of R_{-} that is not a subset of the c=+1 list: is it split? what are its frame-optimal
     distances (sampled frames, same rng/seed as Phase 12) and do its weight-class keys lie in the c=+1 set?
Output results/outer_twist/phase12_split_compare.json
"""
import json, os, sys, random, platform
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import phase12_compare as pc
import phase11_frames as pf
from phase9_counterexample_check import mul, in_span
import phase10_sigma_audit as sa
OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "phase12_split_compare.json")


def key_of(M):
    return tuple(map(tuple, M.tolist()))


def split_flag(N, p, k, c):
    n = 2 * k; h = pow(2, -1, p)
    e = [0] * n; e[0] = h; e[k] = h
    rows = [list(map(int, r)) for r in N]
    return all(in_span(rows, mul(list(map(int, r)), e, p, k, c), p, n) for r in N)


def main():
    out = {"description": "Phase 12 split-ideal comparison c=+1 vs c=-1", "meta": {"python": platform.python_version()}, "cases": []}
    for p, k in [(3, 2), (5, 2), (3, 3), (5, 3), (3, 4)]:
        G_pos = pc.gram(p, k, 1, 1); G_neg = pc.gram(p, k, 1, p - 1)
        gram_same = bool(np.array_equal(G_pos, G_neg))
        idp, _, n = pc.ideals(p, k, 1, 1)
        idm, G, _ = pc.ideals(p, k, 1, p - 1)
        setp = {key_of(I["N"]) for I in idp}
        setm = {key_of(I["N"]) for I in idm}
        # subsets are compared as row-reduced bases (pc.ideals already returns rref-independent N? normalise)
        from fp_linalg import rref_mod_p
        def norm(N):
            R_, piv = rref_mod_p(np.array(N, dtype=np.int64) % p, p)
            return tuple(map(tuple, R_[:len(piv)].tolist()))
        setp = {norm(I["N"]) for I in idp}; setm = {norm(I["N"]) for I in idm}
        common = setp & setm
        extra = [I for I in idm if norm(I["N"]) not in setp]
        rng = random.Random(12)
        frames = []
        for _ in range(200):
            M = pf.random_frame(G, p, n, rng, tries=30)
            if M is not None: frames.append(M)
        extra_info = []
        for I in extra:
            rows = pc.analyse(I["N"], G, frames, p, n)
            dq = [r[0] for r in rows if r[0] is not None]
            extra_info.append(dict(dimN=I["dimN"], split=split_flag(I["N"], p, k, p - 1),
                                   max_distance_sampled=max(dq) if dq else None))
        rec = dict(p=p, k=k, gram_identical_for_c_pm1=gram_same,
                   dual_containing_c_plus=len(idp), dual_containing_c_minus=len(idm),
                   common_ideals_as_subsets=len(common), c_minus_only=len(extra),
                   c_plus_only=len(setp - setm),
                   c_minus_only_details=extra_info,
                   all_c_plus_ideals_split=all(split_flag(I["N"], p, k, 1) for I in idp))
        out["cases"].append(rec)
        print(json.dumps(rec), flush=True)
    json.dump(out, open(OUT, "w"), indent=2)
    print("written")


if __name__ == "__main__":
    main()
