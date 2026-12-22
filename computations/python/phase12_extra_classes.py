"""Phase 12: do the 4 nonsplit sigma-dual ideals of R_- at (p,k,m)=(3,4,1) produce weight-class keys
(k_Q, d, wtenum(C), wtenum(C^perp)) that are NOT produced by any sigma-dual ideal of R_+ over the same frames?
Frames: the same 400 random frames (same seed) for both c, since the Gram matrix G is identical for c=+-1.
SAMPLED frames. Output results/outer_twist/phase12_extra_classes.json
"""
import json, os, sys, random, platform
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import phase12_compare as pc
import phase11_frames as pf
from fp_linalg import rref_mod_p
OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "phase12_extra_classes.json")


def norm(N, p):
    R_, piv = rref_mod_p(np.array(N, dtype=np.int64) % p, p)
    return tuple(map(tuple, R_[:len(piv)].tolist()))


def keys_for(ideals, G, n, frames, p):
    keys = {}
    for I in ideals:
        rows = pc.analyse(I["N"], G, frames, p, n)
        ks = set()
        for r in rows:
            if r[0] is None: continue
            ks.add((2 * I["dimN"] - n, r[0], r[1], r[2]))
        keys[norm(I["N"], p)] = ks
    return keys


def main():
    p, k, m = 3, 4, 1
    n = 2 * k
    idp, Gp, _ = pc.ideals(p, k, m, 1)
    idm, Gm, _ = pc.ideals(p, k, m, p - 1)
    assert np.array_equal(Gp, Gm)
    rng = random.Random(99)
    frames = []
    while len(frames) < 400:
        M = pf.random_frame(Gp, p, n, rng, tries=30)
        if M is not None: frames.append(M)
    kp = keys_for(idp, Gp, n, frames, p)
    km = keys_for(idm, Gm, n, frames, p)
    union_p = set().union(*kp.values())
    union_m = set().union(*km.values())
    extra_m = {}
    for N, ks in km.items():
        if N not in kp:
            extra_m[str(N)] = dict(keys=len(ks), keys_not_in_c_plus=len(ks - union_p),
                                   example_new=sorted(ks - union_p)[:3])
    res = dict(p=p, k=k, m=m, frames=len(frames), frame_mode="sampled (same seed for both c)",
               c_plus_ideals=len(idp), c_minus_ideals=len(idm),
               union_keys_c_plus=len(union_p), union_keys_c_minus=len(union_m),
               keys_only_in_c_minus=len(union_m - union_p), keys_only_in_c_plus=len(union_p - union_m),
               extra_c_minus_ideals=extra_m,
               max_d_c_plus=max(k_[1] for k_ in union_p), max_d_c_minus=max(k_[1] for k_ in union_m))
    print(json.dumps({x: res[x] for x in res if x != "extra_c_minus_ideals"}), flush=True)
    print(json.dumps(extra_m, indent=1)[:1500])
    json.dump({"description": "Phase 12 extra-class test (3,4,1)", "meta": {"python": platform.python_version()}, "result": res},
              open(OUT, "w"), indent=2)
    print("written")


if __name__ == "__main__":
    main()
