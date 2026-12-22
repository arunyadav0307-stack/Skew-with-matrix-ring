"""Phase 9 Task 2: is delta(N) invariant under the relevant equivalences?  (exact F_p arithmetic)

Equivalences tested on the full list of nontrivial left ideals of R (m=1), c=-1, p=3 and p=5, k=3:
  (a) scalar multiplication N -> lambda N          (lambda in F_p^*)
  (b) ring automorphism u -> alpha u, z -> z        (alpha in F_p^*)  (an automorphism of R fixing e,f)
  (c) ambient module automorphism x -> x g, g a unit of R (right multiplication; left-R-linear)
      for a sample of units g (all units for p=3,k=3 are enumerated).
For each: split(.), dual-containing(.), delta(.), and the gluing sign s (z-eigenvalue on G(N)).
Output: results/outer_twist/phase9_invariance.json
"""
import json, os, itertools, platform, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from phase9_counterexample_check import mul, rref, rank, in_span, ideal_gen, ann_left


def submodules(p, k, c):
    n = 2 * k
    vecs = list(itertools.product(range(p), repeat=n))
    cyc = set()
    for x in vecs:
        if any(x):
            cyc.add(tuple(map(tuple, ideal_gen(list(x), p, k, c))))
    cyc = [list(map(list, C)) for C in cyc]
    subs = {(): []}
    frontier = [[]]
    while frontier:
        nf = []
        for N in frontier:
            for D in cyc:
                S = rref(N + D, p, n) if N else D
                key = tuple(map(tuple, S))
                if key not in subs:
                    subs[key] = S; nf.append(S)
        frontier = nf
    return [N for N in subs.values() if 0 < len(N) < n]


def props(N, p, k, c, e, f):
    n = 2 * k; d = len(N)
    A = ann_left(N, p, k, c)
    dual = all(in_span(N, a, p, n) for a in A)
    split = all(in_span(N, mul(x, e, p, k, c), p, n) for x in N)
    Re = ideal_gen(e, p, k, c); Rf = ideal_gen(f, p, k, c)
    dNRe = d + len(Re) - rank(N + Re, p, n)
    dNRf = d + len(Rf) - rank(N + Rf, p, n)
    delta = d - dNRe - dNRf
    # gluing sign: z-eigenvalue on G = Ne/(N cap Re), when delta>0
    sign = None
    if delta > 0:
        Ne = [mul(x, e, p, k, c) for x in N]
        z = [0] * n; z[k] = 1
        for y in Ne:
            if in_span(Re, y, p, n) and rank(Re, p, n) and in_span(N, y, p, n) and all(v == 0 for v in y):
                continue
            zy = mul(z, y, p, k, c)
            # test zy = s*y mod N cap Re  (N cap Re contains Re-part; use: zy - s y in N cap Re)
            for s in (1, p - 1):
                w = [(a - s * b) % p for a, b in zip(zy, y)]
                # w in N cap Re  <=>  w in N and w in Re
                if in_span(N, w, p, n) and in_span(Re, w, p, n):
                    sign = 1 if s == 1 else -1
                    break
            if sign is not None:
                break
    return dict(dimN=d, dual=dual, split=split, delta=delta, sign=sign)


def units(p, k):
    n = 2 * k
    e0 = [0] * n
    out = []
    for x in itertools.product(range(p), repeat=n):
        # unit iff augmentation (z^0 u^0 coefficient) nonzero: R/J = F_p x F_p ; use invertibility check
        if x[0] == 0:
            continue
        # check invertibility by left-multiplication matrix determinant (rank n)
        cols = []
        for i in range(2):
            for t in range(k):
                b = [0] * n; b[i * k + t] = 1
                cols.append(mul(list(x), b, p, k, p - 1))
        if rank(cols, p, n) == n:
            out.append(list(x))
    return out


def main():
    res = {"description": "Phase 9 invariance audit of delta(N) (m=1, c=-1, k=3)",
           "meta": {"python": platform.python_version()}, "runs": []}
    for p, k in [(3, 3), (5, 3)]:
        c = p - 1; n = 2 * k
        h = pow(2, -1, p)
        e = [0] * n; f = [0] * n
        e[0] = h; e[k] = h; f[0] = h; f[k] = (-h) % p
        subs = submodules(p, k, c)
        base = [props(N, p, k, c, e, f) for N in subs]
        print(p, k, "submodules", len(subs), "nonsplit", sum(not b["split"] for b in base),
              "dual nonsplit", sum(b["dual"] and not b["split"] for b in base), flush=True)
        run = {"p": p, "k": k, "nontrivial_submodules": len(subs), "base": {
            "nonsplit": sum(not b["split"] for b in base),
            "dual_nonsplit": sum(b["dual"] and not b["split"] for b in base)}, "tests": {}}
        # (a) scalars and (b) automorphism u -> alpha u
        def scale(N, lam): return [[(lam * x) % p for x in r] for r in N]
        def autu(N, al):
            out = []
            for r in N:
                v = list(r)
                for i in range(2):
                    for t in range(k):
                        v[i * k + t] = (v[i * k + t] * pow(al, t, p)) % p
                out.append(v)
            return out
        def rightmul(N, g): return [mul(r, g, p, k, c) for r in N]
        tests = {}
        for name, fn in [("scalar", lambda N, lam=2: scale(N, lam)),
                         ("u_to_alpha", lambda N, al=2: autu(N, al))]:
            diffs = 0; ch = []
            for N, b in zip(subs, base):
                Nn = rref(fn(N), p, n) if N else N
                pr = props(Nn, p, k, c, e, f)
                if (pr["split"], pr["dual"], pr["delta"]) != (b["split"], b["dual"], b["delta"]):
                    diffs += 1; ch.append((b, pr))
            tests[name] = {"changed": diffs, "total": len(subs)}
        # (c) right multiplication by units g (ambient automorphisms)
        U = units(p, k)
        print("  units:", len(U), flush=True)
        per_unit = {}
        for g in U:
            diffs_split = 0; diffs_delta = 0; diffs_dual = 0; tot = 0
            for N, b in zip(subs, base):
                Nn = rref(rightmul(N, g), p, n)
                if len(Nn) == 0: continue
                pr = props(Nn, p, k, c, e, f); tot += 1
                diffs_split += pr["split"] != b["split"]
                diffs_delta += pr["delta"] != b["delta"]
                diffs_dual += pr["dual"] != b["dual"]
            per_unit[str(g)] = {"split_changed": diffs_split, "delta_changed": diffs_delta,
                               "dual_changed": diffs_dual, "total": tot}
        tests["right_unit_multiplication"] = {
            "units_tested": len(U),
            "units_changing_delta": sum(1 for v in per_unit.values() if v["delta_changed"] > 0),
            "units_preserving_delta_on_all_submodules": sum(1 for v in per_unit.values() if v["delta_changed"] == 0),
            "per_unit_sample": {k_: per_unit[k_] for k_ in list(per_unit)[:12]}}
        run["tests"] = tests
        res["runs"].append(run)
        print(json.dumps(tests)[:1500], flush=True)
    OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "phase9_invariance.json")
    json.dump(res, open(OUT, "w"), indent=2)
    print("written")


if __name__ == "__main__":
    main()
