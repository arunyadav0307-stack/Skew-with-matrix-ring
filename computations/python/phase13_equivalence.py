"""Phase 13 Task 2: monomial-equivalence analysis for the four extra nonsplit c=-1 ideals at (p,k,m)=(3,4,1).

Definitions (used throughout):
  * Classical monomial equivalence of linear codes A, B in F_p^n: B = A P for a monomial matrix P
    (permutation times nonzero diagonal scalars).
  * For a CSS code C1=C2=C with C^perp = D (D totally isotropic for the standard form), the quantum parameters
    are k = n - 2 dim D and d = min wt(C \\ D).  D -> C = D^perp.  Dual of monomially equivalent codes are
    monomially equivalent (C^perp = D, and (AP)^perp = P^{-T} A^perp), so classifying D classifies C.
  * For r = dim D = 2 and length n: monomial classes of r-dimensional codes are exactly the orbits of
    GL_r(F_p) on the multiset of projective column points (zero columns counted separately).  This gives an EXACT
    complete invariant (proof in mathematics/proofs/phase13_equivalence_analysis.md, Lemma E1).

Computations (all exact unless marked):
  E1. Canonical class of every totally isotropic 2-subspace of F_3^8 (exhaustive, 36400 subspaces) -> classes.
  E2. Classes and d-values realised by the extra c=-1 ideals (sampled frames) and by c=+1 dim-6 ideals.
  E3. Whether the invariant tuple (k, d, WE(C), WE(C^perp)) separates the classes (limitation check).
  E4. Explicit monomial certificates P with A2 = g A1 P (verified by matrix equality) for each extra-derived D and
      a c=+1-derived D in the same class.
Output: results/outer_twist/phase13_equivalence.json
"""
import json, os, platform, random, sys, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import phase11_frames as pf
import phase13_isotropic as iso
from phase13_isotropic import canon_monomial, perp_basis
from phase13_orbit_check import D_of
from phase13_ring_independent import rref
OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "phase13_equivalence.json")
IND = os.path.join(HERE, "..", "..", "results", "outer_twist", "phase13_ring_independent.json")
p, n, r = 3, 8, 2


def weight_enum(B, p, n):
    B = np.array(B, dtype=np.int64).reshape(-1, n)
    k = B.shape[0]
    co = np.array(list(itertools.product(range(p), repeat=k)), dtype=np.int64)
    W = (co @ B) % p
    return tuple(np.bincount(np.count_nonzero(W, axis=1), minlength=n + 1).tolist())


def dmin_CSS(D):
    C = perp_basis(D, p, n)
    return iso.dist_CSS(list(D), p, n), C


def invariant_tuple(D):
    C = perp_basis(D, p, n)
    return (n - 2 * len(D), iso.dist_CSS(list(D), p, n), weight_enum(C, p, n), weight_enum(D, p, n))


def certificate(A1, A2):
    """Find g in GL_r and monomial P with A2 = g A1 P, verified exactly. Returns (g, P) or None."""
    A1 = np.array(A1, dtype=np.int64); A2 = np.array(A2, dtype=np.int64)
    rr = A1.shape[0]
    G = iso_GL(rr)
    for g in G:
        B = (g @ A1) % p
        P = np.zeros((n, n), dtype=np.int64)
        used = set(); ok = True
        for kk in range(n):
            col2 = A2[:, kk]
            found = False
            for j in range(n):
                if j in used: continue
                col1 = B[:, j]
                if not col1.any() and not col2.any():
                    P[j, kk] = 1; used.add(j); found = True; break
                if not col1.any() or not col2.any():
                    continue
                i = int(np.nonzero(col1)[0][0])
                lam = (int(col2[i]) * pow(int(col1[i]), -1, p)) % p
                if lam == 0: continue
                if np.array_equal((lam * col1) % p, col2):
                    P[j, kk] = lam; used.add(j); found = True; break
            if not found:
                ok = False; break
        if ok and np.array_equal((B @ P) % p, A2 % p):
            return g, P
    return None


_GL = {}
def iso_GL(rr):
    if rr not in _GL:
        mats = []
        for ent in itertools.product(range(p), repeat=rr * rr):
            g = np.array(ent, dtype=np.int64).reshape(rr, rr)
            if len(rref([list(map(int, x)) for x in g], p)) == rr:
                mats.append(g)
        _GL[rr] = mats
    return _GL[rr]


def main():
    rng = random.Random(2026)
    out = dict(description="Phase 13 monomial-equivalence analysis (3,4,1), r=2, n=8",
               meta=dict(python=platform.python_version(), numpy=np.__version__), E1=None, E2=None, E3=None, E4=None)
    # ---- E1: exhaustive classes of all 2-dim totally isotropic subspaces
    fam = iso.isotropic_subspaces(p, n)[2]
    cls = {}
    for D in fam:
        key = canon_monomial(list(D), p, n)
        cls.setdefault(key, []).append(D)
    classes = {}
    for key, Ds in cls.items():
        rep = Ds[0]
        inv = invariant_tuple(rep)
        classes[key] = dict(size=len(Ds), rep=[list(x) for x in rep], invariant=dict(k=inv[0], d=inv[1], WE_C=inv[2], WE_Cperp=inv[3]))
    keys = list(classes)
    out["E1"] = dict(num_isotropic_2subspaces=len(fam), num_monomial_classes=len(keys),
                     class_sizes=[classes[k_]["size"] for k_ in keys],
                     class_invariants=[classes[k_]["invariant"] for k_ in keys])
    # tuple collision check (E3)
    tuples = {}
    for idx, k_ in enumerate(keys):
        t = json.dumps(classes[k_]["invariant"], sort_keys=True)
        tuples.setdefault(t, []).append(idx)
    out["E3"] = dict(distinct_invariant_tuples=len(tuples), monomial_classes=len(keys),
                     tuple_collisions=[v for v in tuples.values() if len(v) > 1],
                     statement="tuple (k,d,WE(C),WE(C^perp)) separates classes iff distinct_invariant_tuples == monomial_classes")
    print("E1", out["E1"]["num_monomial_classes"], out["E1"]["class_sizes"], flush=True)
    print("E3", out["E3"], flush=True)
    # ---- E2: frames from the INDEPENDENT ring model
    ind = json.load(open(IND))
    run_m = next(r_ for r_ in ind["runs"] if r_["p"] == 3 and r_["k"] == 4 and r_["m"] == 1 and r_["c"] == 2)
    run_p = next(r_ for r_ in ind["runs"] if r_["p"] == 3 and r_["k"] == 4 and r_["m"] == 1 and r_["c"] == 1)
    G = np.array(run_m["gram"], dtype=np.int64) % p
    assert np.array_equal(G, np.array(run_p["gram"], dtype=np.int64) % p)
    extra = [d for d in run_m["ideals_detail"] if not d["split"]]
    plus6 = [d for d in run_p["ideals_detail"] if d["dimN"] == 6]
    frames = []
    while len(frames) < 300:
        M = pf.random_frame(G, p, n, rng, tries=30)
        if M is not None: frames.append(M)
    def classes_hit(ideals):
        hit = {}
        for idx, d in enumerate(ideals):
            for M in frames:
                D = D_of(d["NB"], M, p)
                assert len(D) == r
                key = canon_monomial(D, p, n)
                hit.setdefault(key, {"count": 0, "ideals": set(), "example": D})
                hit[key]["count"] += 1; hit[key]["ideals"].add(idx)
        return hit
    hit_e = classes_hit(extra); hit_p = classes_hit(plus6)
    out["E2"] = dict(frames_per_ideal=len(frames), num_extra_ideals=len(extra), num_plus_dim6_ideals=len(plus6),
                     extra_classes=[dict(class_index=keys.index(k_), samples=v["count"], ideals=sorted(v["ideals"]), d=classes[k_]["invariant"]["d"]) for k_, v in hit_e.items()],
                     plus_classes=[dict(class_index=keys.index(k_), samples=v["count"], ideals=sorted(v["ideals"]), d=classes[k_]["invariant"]["d"]) for k_, v in hit_p.items()],
                     extra_classes_also_hit_by_plus=all(k_ in hit_p for k_ in hit_e),
                     statement="SAMPLED frames: classes realised; exhaustive realisation follows from Witt (see proof file)")
    print("E2 extra classes", [(x["class_index"], x["samples"], x["d"]) for x in out["E2"]["extra_classes"]], flush=True)
    print("E2 plus classes", [(x["class_index"], x["samples"], x["d"]) for x in out["E2"]["plus_classes"]], flush=True)
    # ---- E4: explicit certificates
    certs = []
    for k_, v in hit_e.items():
        D_e = v["example"]
        if k_ in hit_p:
            D_p = hit_p[k_]["example"]
            cert = certificate(D_e, D_p)
            ok = cert is not None
            if ok:
                g, P = cert
                assert np.array_equal((g @ np.array(D_e) @ P) % p, np.array(D_p) % p)
            certs.append(dict(class_index=keys.index(k_), certificate_found=ok,
                              g=(g.tolist() if ok else None), P=(P.tolist() if ok else None),
                              verified=ok))
    out["E4"] = certs
    print("E4", [(c_["class_index"], c_["verified"]) for c_ in certs], flush=True)
    json.dump(out, open(OUT, "w"), indent=1)
    print("written")


if __name__ == "__main__":
    main()
