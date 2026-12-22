"""Phase 13 Task 2/3: direct test of the orbit identity used in mathematics/proofs/phase13_independent_audit.md.

For each dual-containing ideal N (from the INDEPENDENT enumeration, phase13_ring_independent.json), with
D = M N^B over frames M (M^T M = G, G from the independent code):
  * n=4, p in {3,5}: ALL frames (EXACT: |frames| checked against the group-order formula) -> the set of D equals
    the set of all totally isotropic subspaces of dim r = n - dim N  (EXACT COMPUTATION).
  * n=6,8: SAMPLED frames -> D always isotropic (EXACT check per sample), and the coverage of the isotropic
    family is reported (SAMPLED).
Output: results/outer_twist/phase13_orbit_check.json
"""
import json, os, platform, random, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import phase11_frames as pf
import phase13_isotropic as iso
from phase13_ring_independent import rref
OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "phase13_orbit_check.json")
IND = os.path.join(HERE, "..", "..", "results", "outer_twist", "phase13_ring_independent.json")


def D_of(NB, M, p):
    """Rows of N^B M^T span D = M N^B (column convention)."""
    A = (np.array(NB, dtype=np.int64) @ M.T) % p
    return rref([list(map(int, r)) for r in A], p)


FAM = {}


def main():
    ind = json.load(open(IND))
    out = dict(description="Phase 13 orbit identity check: codes from frames vs isotropic subspaces",
               meta=dict(python=platform.python_version(), numpy=np.__version__), checks=[])
    rng = random.Random(13)
    nsel = set(int(a) for a in sys.argv[1:]) if len(sys.argv) > 1 else None
    prev = {}
    if os.path.exists(OUT):
        prev = json.load(open(OUT))
        out["checks"] = [c for c in prev.get("checks", []) if nsel is None or c["n"] not in nsel]
    for run in ind["runs"]:
        if nsel is not None and run["n"] not in nsel:
            continue
        if run["c"] not in (1, run["p"] - 1):
            continue
        p, k, m, n, c = run["p"], run["k"], run["m"], run["n"], run["c"]
        if not (m == 1 and n <= 6) and not (n == 8):
            continue
        G = np.array(run["gram"], dtype=np.int64) % p
        # isotropic families per r (exact enumeration)
        if (p, n) not in FAM:
            FAM[(p, n)] = iso.isotropic_subspaces(p, n)
        fam = FAM[(p, n)]
        ideals = [d for d in run["ideals_detail"]]
        for d in ideals:
            r = n - d["dimN"]
            NB = d["NB"]
            if r == 0:
                continue
            if n == 4:
                frames = pf.all_frames_n4(G, p, n)
                mode = "EXACT (all frames)"
            else:
                frames = []
                while len(frames) < (150 if n == 6 else 60):
                    M = pf.random_frame(G, p, n, rng, tries=30)
                    if M is not None:
                        frames.append(M)
                mode = "SAMPLED"
            Dset = set(); bad = 0
            for M in frames:
                assert np.array_equal((M.T @ M) % p, G), "frame condition"
                D = D_of(NB, M, p)
                if len(D) != r:
                    bad += 1; continue
                if any(int(np.dot(np.array(x), np.array(y))) % p for x in D for y in D):
                    bad += 1; continue                       # not isotropic
                Dset.add(D)
            family = fam.get(r, set())
            rec = dict(p=p, k=k, m=m, n=n, c=c % p, dimN=d["dimN"], r=r, frame_mode=mode, frames=len(frames),
                       nonisotropic_or_wrongdim=bad, distinct_D=len(Dset), isotropic_family_size=len(family),
                       D_subset_of_family=Dset <= family, equals_family=(Dset == family),
                       coverage=round(len(Dset) / max(1, len(family)), 4))
            out["checks"].append(rec)
            print(json.dumps(rec), flush=True)
            json.dump(out, open(OUT, "w"), indent=1)
    print("written")


if __name__ == "__main__":
    main()
