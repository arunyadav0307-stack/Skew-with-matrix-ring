"""Phase 10 Tasks 1-3: unit-equivalence classification of left ideals of R = A_k[z;tau_{-1}]/(z^2-1), m=1.

Action: N -> N g, g in R^x  (right multiplication = automorphism of the left module R; for m=1 this is the
diagonal-unit code equivalence).  For each (p,k) (exhaustive over all left ideals):
  * orbit partition of the nontrivial left ideals under units;
  * module-isomorphism invariant I(N) = for each radical layer t: (dim u^t N, n_+(t), n_-(t)), where
    n_eps(t) = dim of the z = eps eigenspace on the layer u^tN / u^{t+1}N  (intrinsic: z is the module action);
  * whether each orbit contains a split ideal (N e subset N), and whether the normal forms
    N_{a,b} = u^a A e  (+)  u^b A f  (0<=a,b<=k, (a,b) not in {(0,0),(k,k)}) are pairwise in distinct orbits;
  * sigma-dual containment (B_sigma, s=1) invariance under units: for each sigma-dual-containing N, is N g
    sigma-dual-containing for every unit g?
Output results/outer_twist/phase10_classification.json
"""
import json, os, sys, platform, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from phase9_counterexample_check import mul, rref, rank, in_span, ideal_gen, ann_left
from phase9_invariance_audit import submodules, props
from phase10_units import full_units
OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "phase10_classification.json")


def u_times(v, p, k, c):
    uu = [0] * (2 * k); uu[1] = 1
    return mul(uu, v, p, k, c)


def z_times(v, p, k, c):
    zz = [0] * (2 * k); zz[k] = 1
    return mul(zz, v, p, k, c)


def span_rows(rows, p, n):
    return rref(rows, p, n) if rows else []


def layers(N, p, k, c):
    """W_t = u^t N (as row bases)."""
    n = 2 * k; W = [span_rows(N, p, n)]
    for t in range(k):
        W.append(span_rows([u_times(r, p, k, c) for r in W[-1]], p, n))
    return W


def module_invariant(N, p, k, c):
    n = 2 * k; W = layers(N, p, k, c); inv = []
    for t in range(k):
        Wt, Wt1 = W[t], W[t + 1]
        dt, dt1 = len(Wt), len(Wt1)
        counts = {}
        for eps in (1, p - 1):
            Q = [[(zr - eps * x) % p for zr, x in zip(z_times(r, p, k, c), r)] for r in Wt]
            # K = {x in W_t : (z-eps)x in W_{t+1}}; dim K = dt - (rank(W_{t+1} u Q) - dt1)
            rq = rank(list(Wt1) + Q, p, n) if (Wt1 or Q) else 0
            K = dt - (rq - dt1)
            counts[eps] = K - dt1
        inv.append((dt, counts[1], counts[p - 1]))
    return tuple(inv)


def split_ideal(a, b, p, k, c):
    """N_{a,b} = u^a A e + u^b A f, as row basis."""
    n = 2 * k
    h = pow(2, -1, p)
    e = [0] * n; f = [0] * n
    e[0] = h; e[k] = h; f[0] = h; f[k] = (-h) % p
    rows = []
    for t in range(a, k):
        x = [0] * n; x[t] = 1  # u^t (z^0 part) placeholder multiplied below
        rows.append(mul(x, e, p, k, c))
    for t in range(b, k):
        x = [0] * n; x[t] = 1
        rows.append(mul(x, f, p, k, c))
    return span_rows(rows, p, n)


def run(p, k):
    c = p - 1; n = 2 * k
    h = pow(2, -1, p)
    e = [0] * n; f = [0] * n; e[0] = h; e[k] = h; f[0] = h; f[k] = (-h) % p
    subs = submodules(p, k, c); U = full_units(p, k)
    orbit_of = {}; orbits = []
    for N in subs:
        key = tuple(map(tuple, rref(N, p, n)))
        if key in orbit_of: continue
        orb = set()
        for g in U:
            Ng = rref([mul(r, g, p, k, c) for r in N], p, n)
            orb.add(tuple(map(tuple, Ng)))
        idx = len(orbits); orbits.append(sorted(orb))
        for kk in orb: orbit_of[kk] = idx
    # each orbit: split member? invariant constant on orbit?
    rep_info = []
    for oi, orb in enumerate(orbits):
        inv_vals = {module_invariant([list(r) for r in M], p, k, c) for M in orb}
        has_split = any(props([list(r) for r in M], p, k, c, e, f)["split"] for M in orb)
        rep_info.append(dict(orbit_size=len(orb), module_invariant_constant=len(inv_vals) == 1,
                             invariant=sorted(inv_vals)[0], contains_split=has_split))
    # normal forms
    normal = {}
    for a in range(k + 1):
        for b in range(k + 1):
            if (a, b) in ((0, 0), (k, k)): continue
            Nab = split_ideal(a, b, p, k, c)
            key = tuple(map(tuple, Nab)); normal[(a, b)] = orbit_of.get(key)
    nf_orbits = list(normal.values())
    distinct = len(set(nf_orbits)) == len(nf_orbits) and None not in nf_orbits
    # sigma-dual containment under units (B_sigma(x,y)=eps(x sigma(y)); Gram = permutation Pi, computed in phase10_sigma_audit)
    import phase10_sigma_audit as sa
    G1 = np.array(sa.run(p, k, c, 1)["gram_standard_basis"], dtype=np.int64) % p
    def sig_perp(rows):
        # {y : x G y^T = 0 for x in rows}; rows length n
        M = [ [int(sum(r[i] * G1[i, j] for i in range(n)) % p) for j in range(n)] for r in rows]
        from fp_linalg import nullspace_mod_p
        if not M: return [list(r) for r in np.eye(n, dtype=np.int64)]
        ns = nullspace_mod_p(np.array(M, dtype=np.int64), p, n)
        return [list(map(int, r)) for r in np.array(ns, dtype=np.int64).reshape(-1, n) % p]
    sdc = []
    for N in subs:
        Nb = sig_perp([list(r) for r in N])
        if all(in_span([list(r) for r in N], y, p, n) for y in Nb):
            sdc.append(N)
    changed_units = 0; checked = 0
    for N in sdc:
        for g in U:
            Ng = rref([mul(r, g, p, k, c) for r in N], p, n)
            if len(Ng) == 0 or len(Ng) == n: continue
            Nb = sig_perp([list(r) for r in Ng])
            ok = all(in_span([list(r) for r in Ng], y, p, n) for y in Nb)
            checked += 1
            if not ok: changed_units += 1
    return dict(p=p, k=k, c=c, nontrivial_left_ideals=len(subs), unit_orbits=len(orbits),
                expected_orbits_split_normal_forms=(k + 1) ** 2 - 2,
                orbit_count_matches_normal_forms=(len(orbits) == (k + 1) ** 2 - 2),
                normal_form_orbits_distinct=distinct,
                every_orbit_contains_split=all(r["contains_split"] for r in rep_info),
                module_invariant_constant_on_orbits=all(r["module_invariant_constant"] for r in rep_info),
                number_of_distinct_module_invariants=len({r["invariant"] for r in rep_info}),
                sigma_dual_containing_ideals=len(sdc), sigma_dual_pairs_checked=checked,
                sigma_dual_status_changed_by_units=changed_units,
                exhaustive=True)


if __name__ == "__main__":
    out = {"description": "Phase 10 unit-orbit classification (c=-1, m=1) and sigma-duality invariance",
           "meta": {"python": platform.python_version()}, "runs": []}
    for p, k in [(3, 2), (5, 2), (3, 3), (5, 3), (7, 2), (3, 4)]:
        r = run(p, k); out["runs"].append(r)
        print(json.dumps(r), flush=True)
    json.dump(out, open(OUT, "w"), indent=2)
    print("written")
