"""Phase 12: m=2 check. Exhaustive over all left submodules of R^2, (p,k)=(3,2): which sigma-dual-containing
ideals are nonsplit for c=+1 and c=-1, and do their weight-class keys (sampled frames, same frames for both c)
lie in the other side's set?  Output results/outer_twist/phase12_m2_split.json
"""
import json, os, sys, random, platform
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import phase12_compare as pc
import phase11_frames as pf
from phase12_extra_classes import keys_for, norm
OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "phase12_m2_split.json")


def main():
    p, k, m = 3, 2, 2
    n = 2 * k * m
    idp, Gp, _ = pc.ideals(p, k, m, 1)
    idm, Gm, _ = pc.ideals(p, k, m, p - 1)
    assert np.array_equal(Gp, Gm)
    from phase9_structure import Setup
    def split_m(N, c):
        S = Setup(p, k, c, m); rows = [np.array(r, dtype=np.int64) for r in N]
        return all(S.in_span(rows, S.rmul(r, S.e)) for r in rows)   # e acts blockwise (Setup.rmul)
    nonsplit_plus = sum(not split_m(I["N"], 1) for I in idp)
    nonsplit_minus = sum(not split_m(I["N"], p - 1) for I in idm)
    rng = random.Random(5)
    frames = []
    while len(frames) < 200:
        M = pf.random_frame(Gp, p, n, rng, tries=30)
        if M is not None: frames.append(M)
    kp = keys_for(idp, Gp, n, frames, p)
    km = keys_for(idm, Gm, n, frames, p)
    up = set().union(*kp.values()); um = set().union(*km.values())
    out = dict(p=p, k=k, m=m, n=n, frames=len(frames), frame_mode="sampled (same seed)",
               nonsplit_dual_containing_c_plus=nonsplit_plus, nonsplit_dual_containing_c_minus=nonsplit_minus,
               dual_containing_c_plus=len(idp), dual_containing_c_minus=len(idm),
               keys_union_c_plus=len(up), keys_union_c_minus=len(um),
               keys_only_c_minus=len(um - up), keys_only_c_plus=len(up - um),
               max_d_c_plus=max(x[1] for x in up), max_d_c_minus=max(x[1] for x in um))
    print(json.dumps(out), flush=True)
    json.dump({"description": "Phase 12 m=2 sigma-dual comparison (3,2,2)", "meta": {"python": platform.python_version()}, "result": out},
              open(OUT, "w"), indent=2)
    print("written")


if __name__ == "__main__":
    main()
