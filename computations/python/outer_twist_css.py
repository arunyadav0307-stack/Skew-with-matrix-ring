"""SUPERSEDED: Euclidean coordinate dual is not R-compatible; kept for record (result: no nontrivial dual-containing submodule). See outer_twist_quantum.py.
Session-3 Step 5: CSS (qudit, F_p) parameters from left R-submodules of R^m.

For R = A_k[z;tau_c]/(z^2-1) and a left submodule N of R^m (viewed as an F_p-subspace of
F_p^n, n = 2*m*k, in the standard coordinates u^t z^i of each entry, ordered as in
outer_twist_audit_and_codes.py), we use the standard qudit CSS construction with C1 = C2 = N:

   if N^perp (Euclidean, over F_p) is contained in N, then there is a quantum code
   [[n, 2 dim N - n, d]]_p  with  d = min{ wt(v) : v in N \\ N^perp }.

(The qudit CSS construction is the standard one; it is not re-derived here. Its hypotheses are
checked below.)  Coordinates are the chosen F_p-basis of R; the Euclidean dual depends on that
choice, so the results are coordinate-dependent and are reported as such.

Also reported: the same data for the untwisted ring (c = 1), so the twist effect is visible.
"""
import json, os, sys, platform, itertools, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import outer_twist_audit_and_codes as aud
from fp_linalg import nullspace_mod_p, rank_mod_p

OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "css_parameters.json")


def css_scan(p, k, m, c):
    R, subs, n = aud.enumerate_submodules(p, k, c, m)
    aud.p_global = p
    hist = {}
    examples = {}
    n_dual_containing = 0
    for key, B in subs.items():
        d = len(key)
        if d == 0:
            continue
        Bm = np.array(key, dtype=np.int64)
        perp = nullspace_mod_p(Bm, p, ncols=n)  # {x : B x = 0} = N^perp
        # dual containment: N^perp subset N  <=>  rank([B; perp]) == d
        if perp.shape[0] and rank_mod_p(np.vstack([Bm, perp]), p) != d:
            continue
        if perp.shape[0] == 0:
            # N^perp = 0 subset N always holds
            pass
        n_dual_containing += 1
        kq = 2 * d - n
        if kq < 0:
            continue
        # d_q = min wt over N \ N^perp
        best = None
        for co in itertools.product(range(p), repeat=d):
            if not any(co):
                continue
            v = (np.array(co, dtype=np.int64) @ Bm) % p
            if perp.shape[0] and np.any((perp @ v) % p):  # v not in N^perp  <=> some <perp_i, v> != 0
                wt = int(np.count_nonzero(v))
                if best is None or wt < best:
                    best = wt
        if best is None:
            continue  # N subset N^perp (self-orthogonal): N \ N^perp empty, skip (CSS distance undefined)
        hist[(kq, best)] = hist.get((kq, best), 0) + 1
        examples.setdefault((kq, best), [int(d)] )
    table = sorted([{"n": n, "k": a, "d": b, "count_submodules": c_} for (a, b), c_ in hist.items()],
                   key=lambda r: (-r["k"], -r["d"]))
    return {"p": p, "k": k, "m": m, "c": c, "n": n, "total_submodules": len(subs),
            "dual_containing_submodules": n_dual_containing, "parameters": table}


if __name__ == "__main__":
    out = {"description": "CSS qudit parameters from left submodules of R^m (skew vs untwisted)",
           "caveat": "coordinate-dependent Euclidean duals; qudit CSS standard construction; no classical-to-quantum distance inference",
           "meta": {"python": platform.python_version(), "numpy": np.__version__}, "families": []}
    for p, k, m in [(3, 1, 1), (3, 2, 1), (5, 2, 1), (3, 3, 1), (3, 2, 2)]:
        t0 = time.time()
        for label, c in [("skew_c=-1", p - 1), ("untwisted_c=1", 1)]:
            r = css_scan(p, k, m, c)
            r["label"] = label
            r["seconds"] = round(time.time() - t0, 1)
            out["families"].append(r)
            print(p, k, m, label, "dual-containing:", r["dual_containing_submodules"],
                  "best:", r["parameters"][:3], flush=True)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as fh:
        json.dump(out, fh, indent=2)
    print("written", OUT)
