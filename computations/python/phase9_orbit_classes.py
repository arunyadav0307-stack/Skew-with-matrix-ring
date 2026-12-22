"""Phase 9 Task 3: unit-orbit classes of left ideals of R (m=1, c=-1), exact F_p arithmetic.

Equivalence: N ~ N g for g in R^x (right multiplication by a unit = ambient module automorphism of R;
for m=1 this is exactly the monomial/diagonal-unit code equivalence).  Dual containment is preserved
by this equivalence (checked per unit in phase9_invariance_audit / /tmp check, p=3,k=3 all 162 units).
Invariants reported per orbit: dim N, radical profile (dim u^t N)_t, dual-containing flag, and whether
the orbit contains a split member.  Output results/outer_twist/phase9_orbit_classes.json
"""
import json, os, sys, platform
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from phase9_invariance_audit import submodules, props, units
from phase9_counterexample_check import mul, rref, rank, in_span, ideal_gen, ann_left

def u_times(v, p, k, c):
    n = 2 * k
    uu = [0] * n; uu[1] = 1  # u = z^0 u^1
    return mul(uu, v, p, k, c)

def radical_profile(N, p, k, c):
    n = 2 * k; prof = []; cur = [list(r) for r in N]
    for t in range(k + 1):
        prof.append(rank(cur, p, n))
        cur = [u_times(r, p, k, c) for r in cur]
    return prof

def main():
    out = {"description": "Phase 9 unit-orbit classes of left ideals of R, c=-1, m=1",
           "meta": {"python": platform.python_version()}, "runs": []}
    for p, k in [(3, 2), (3, 3), (5, 2), (5, 3)]:
        c = p - 1; n = 2 * k; h = pow(2, -1, p)
        e = [0] * n; f = [0] * n; e[0] = h; e[k] = h; f[0] = h; f[k] = (-h) % p
        subs = submodules(p, k, c); U = units(p, k)
        seen = {}; orbits = []
        for N in subs:
            key = tuple(map(tuple, rref(N, p, n)))
            if key in seen: continue
            orb = {}
            for g in U:
                Ng = rref([mul(r, g, p, k, c) for r in N], p, n)
                orb[tuple(map(tuple, Ng))] = 1
            for kk in orb: seen[kk] = len(orbits)
            orbits.append(list(orb.keys()))
        cls = []
        for orb in orbits:
            rep = [list(r) for r in orb[0]]
            pr = props(rep, p, k, c, e, f)
            any_split = any(props([list(r) for r in M], p, k, c, e, f)["split"] for M in orb)
            cls.append(dict(dimN=pr["dimN"], radical_profile=radical_profile(rep, p, k, c),
                            dual_containing=pr["dual"], orbit_size_on_ideals=len(orb),
                            orbit_contains_split=any_split))
        dc = [x for x in cls if x["dual_containing"]]
        entry = dict(p=p, k=k, c=c, m=1, submodules=len(subs), unit_orbits=len(orbits),
                     dual_containing_orbits=len(dc),
                     dual_containing_orbits_detail=[{kk: x[kk] for kk in ("dimN", "radical_profile", "orbit_contains_split")} for x in dc],
                     nonsplit_orbits_all_contain_split=all(x["orbit_contains_split"] for x in cls))
        out["runs"].append(entry)
        print(json.dumps({kk: entry[kk] for kk in entry if kk != "dual_containing_orbits_detail"}), flush=True)
        print("   dual-containing orbits:", entry["dual_containing_orbits_detail"], flush=True)
    OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "phase9_orbit_classes.json")
    json.dump(out, open(OUT, "w"), indent=2)
    print("written")

if __name__ == "__main__":
    main()
