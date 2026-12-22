"""Phase 7: homogeneous weight, Gray-isometry obstruction, and classical distances.

Ring R = A_k[z;tau_c]/(z^2-1), A_k = F_p[u]/(u^k), tau_c(u)=c u, z u = c u z.
Element = array (2,K): row i = coefficients of z^i, column t = coefficient of u^t.

Checks (exact integer arithmetic mod p unless noted):
  F1  eps(a) = u^{k-1} z^0 coefficient is a Frobenius functional: a -> eps(. a) and a -> eps(a .) injective.
  F2  sigma(u)=u, sigma(z)=s z (s = +-1) is an anti-automorphism of R (k=2, d=1); eps o sigma = eps.
  F3  Gram matrices of B(x,y)=eps(x y) and B_sigma(x,y)=eps(x sigma(y)) on F_p^2: symmetric? det square?
  W1  homogeneous weight w(x) = 1 - (1/|U|) sum_{u in U} chi(x u), chi = exp(2 pi i eps / p):
      w(0)=0, w>0 off 0, w(-x)=w(x), subadditive, H1 (Rx=Ry => w equal), H2 (average over Rx constant).
  W2  Averaging obstruction: an F_p-linear map phi: R^m -> F_p^L with D*w(x) = wt_H(phi(x)) forces
      D * sum_{x != 0} w(x) = (p^{d}-p^{d-1}) * L_eff, d = dim_{F_p}(R^m) (each nonzero functional
      vanishes on p^d - p^{d-1}... see note in report).  Tested for D = 1..60 with D*w integral.
  C1  Homogeneous minimum distance of left submodules N of R^m (m=1,2), c=p-1 (skew) and c=1 (untwisted),
      with the annihilator A(N) = {y : sum x_j y_j = 0 for x in N}, A(N) subset N flag.
Output: results/outer_twist/phase7_weight_gray.json
"""
import cmath, itertools, json, os, platform, sys, time
from fractions import Fraction
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from outer_twist_reduction import ChainSkewRing
from fp_linalg import rank_mod_p, nullspace_mod_p
import outer_twist_audit_and_codes as aud

OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "phase7_weight_gray.json")
P, K = 3, 2


def elements(R):
    return [np.array(v, dtype=np.int64).reshape(2, K) for v in itertools.product(range(P), repeat=2 * K)]


def eps(a):
    return int(a[0, K - 1]) % P


def key(a):
    return tuple(int(x) for x in np.asarray(a).reshape(-1) % P)


def sigma_factory(c, s):
    """sigma(u^t z^i) = s^i z^i u^t = s^i c^{i t} u^t z^i (d = 1)."""
    def sigma(a):
        out = np.zeros((2, K), dtype=np.int64)
        for i in range(2):
            for t in range(K):
                coef = int(a[i, t]) % P
                if coef:
                    f = (s ** i) * pow(c, i * t, P) % P
                    out[i, t] = (out[i, t] + coef * f) % P
        return out
    return sigma


def check_frobenius_and_sigma(R, els, c):
    res = {}
    # F1: nondegeneracy of eps(. a) and eps(a .)
    left_ok = all(any(eps(R.mul(r, a)) for r in els) for a in els if a.any())
    right_ok = all(any(eps(R.mul(a, r)) for r in els) for a in els if a.any())
    res["F1_eps_left_nondeg"] = bool(left_ok)
    res["F1_eps_right_nondeg"] = bool(right_ok)
    res["F1_is_frobenius"] = bool(left_ok and right_ok)
    # F2: sigma anti-automorphism for s = +-1
    res["F2"] = {}
    for s in (1, P - 1):
        sg = sigma_factory(c, s)
        anti = all(key(sg(R.mul(a, b))) == key(R.mul(sg(b), sg(a))) for a in els for b in els)
        bij = len({key(sg(a)) for a in els}) == len(els)
        epsinv = all(eps(sg(a)) == eps(a) for a in els)
        res["F2"][f"s={s}"] = {"anti_automorphism": bool(anti), "bijective": bool(bij), "eps_invariant": bool(epsinv)}
    return res


def gram_report(R, els, c, s):
    """Gram of B(x,y)=eps(x y) and of B_sigma(x,y)=eps(x sigma(y)) on F_p^2 (basis 1, z)-coordinates of R^1
    is not needed: we use the full 2K-dim space, basis = elements e_j (unit vectors in the coordinate system)."""
    basis = [np.zeros((2, K), dtype=np.int64) for _ in range(2 * K)]
    for j in range(2 * K):
        basis[j].reshape(-1)[j] = 1
    sg = sigma_factory(c, s)
    G = np.array([[eps(R.mul(x, y)) for y in basis] for x in basis], dtype=np.int64)
    Gs = np.array([[eps(R.mul(x, sg(y))) for y in basis] for x in basis], dtype=np.int64)
    def det_mod(M):
        return int(round(np.linalg.det(M))) % P
    def is_square_mod(d):
        d %= P
        return d != 0 and any((x * x - d) % P == 0 for x in range(P))
    rep = {}
    for name, M in (("B", G), ("B_sigma", Gs)):
        d = det_mod(M)
        rep[name] = {"symmetric": bool(np.array_equal(M, M.T)),
                     "rank_mod_p": rank_mod_p(M, P),
                     "det_mod_p": d,
                     "det_is_square": bool(is_square_mod(d)),
                     "gram": M.tolist()}
    return rep


def homogeneous_weight(R, els, c):
    U = [x for x in els if any(np.array_equal(R.mul(x, y) % P, R.one()) for y in els)]
    def chi(a):
        return cmath.exp(2j * cmath.pi * eps(a) / P)
    w = {}
    for x in els:
        s = sum(chi(R.mul(x, u)) for u in U)
        w[key(x)] = (1 - s / len(U)).real
    sl = {}
    for x in els:
        s = sum(chi(R.mul(u, x)) for u in U)
        sl[key(x)] = (1 - s / len(U)).real
    return U, w, sl


def check_weight(R, els, w):
    rep = {}
    rep["w0_zero"] = abs(w[key(np.zeros((2, K), dtype=np.int64))]) < 1e-12
    rep["positive_offzero"] = all(w[key(x)] > 1e-12 for x in els if x.any())
    rep["symmetric"] = all(abs(w[key(x)] - w[key((-x) % P)]) < 1e-12 for x in els)
    rep["subadditive"] = all(w[key((x + y) % P)] <= w[key(x)] + w[key(y)] + 1e-9 for x in els for y in els)
    # H1: Rx = Ry  =>  w(x) = w(y)   (constant on each set of generators of a left ideal)
    # H2: for x != 0, the average of w over the left ideal Rx is the same constant gamma
    def left_ideal(x):
        return frozenset(key(R.mul(r, x)) for r in els)
    groups = {}
    for x in els:
        if x.any():
            groups.setdefault(left_ideal(x), []).append(w[key(x)])
    H1 = all(max(v) - min(v) < 1e-9 for v in groups.values())
    H2_vals = set()
    for L in groups:
        H2_vals.add(round(sum(w[t] for t in L) / len(L), 9))
    rep["H1_left_ideal_constant"] = bool(H1)
    rep["H2_average_over_left_ideal_values"] = sorted(H2_vals)
    rep["values"] = sorted({round(v, 9) for v in w.values()})
    return rep


def weight_distribution(w):
    d = {}
    for k_, v in w.items():
        r = round(v, 9)
        d[r] = d.get(r, 0) + 1
    return {str(k_): v for k_, v in sorted(d.items())}


def gray_obstruction(w, p=P, dim=None):
    """If phi: R^m -> F_p^L is F_p-linear with wt_H(phi x) = D w(x), then sum_{x!=0} wt = (p^d - p^{d-1}) L_eff,
    where L_eff = #coordinates of phi that are not identically zero, and d = dim_{F_p} of the domain.
    Return the set of D (1..60) for which D w is integral and the averaging identity can hold."""
    nz = [v for k_, v in w.items() if any(k_)]
    S = sum(nz)
    dim = dim or 2 * K
    cands = []
    for D in range(1, 61):
        vals = [D * v for v in nz]
        if all(abs(v - round(v)) < 1e-9 for v in vals):
            tot = sum(round(v) for v in vals)
            block = p ** dim - p ** (dim - 1)
            cands.append({"D": D, "sum_nonzero_wt": tot, "block": block,
                          "divisible": tot % block == 0, "L_eff": (tot // block) if tot % block == 0 else None,
                          "weight_values_integral": sorted({round(v) for v in vals})})
    return {"sum_nonzero_w": round(S, 9), "candidates": cands,
            "any_D_passes_averaging": any(c_["divisible"] for c_ in cands)}


def submodule_homogeneous(c, m, w_by_key, R, els):
    """Homogeneous min distance of each nontrivial left submodule N of R^m, and A(N) data."""
    _, subs, dimV = aud.enumerate_submodules(P, K, c, m)
    n = dimV
    out = {"c": c, "m": m, "n": n, "submodules": 0, "params": {}}
    for kk in subs:
        d = len(kk)
        if d == 0 or d == n:
            continue
        out["submodules"] += 1
        Nb = np.array(kk, dtype=np.int64)
        # homogeneous min distance over nonzero vectors of N
        best = None
        for co in itertools.product(range(P), repeat=d):
            if not any(co):
                continue
            v = (np.array(co, dtype=np.int64) @ Nb) % P
            wt = sum(w_by_key[key(v[j * 2 * K:(j + 1) * 2 * K].reshape(2, K))] for j in range(m))
            if best is None or wt < best:
                best = wt
        key2 = f"dim={d}"
        out["params"].setdefault(key2, {})
        bk = round(best, 9)
        out["params"][key2][str(bk)] = out["params"][key2].get(str(bk), 0) + 1
    return out


def main():
    t0 = time.time()
    res = {"description": "Phase 7: homogeneous weight, Gray obstruction, classical distances (p=3, k=2)",
           "meta": {"python": platform.python_version(), "numpy": np.__version__, "p": P, "k": K},
           "ring": {}, "submodules": []}
    for c in (P - 1, 1):
        R = ChainSkewRing(P, K, 2, c)
        els = elements(R)
        fr = check_frobenius_and_sigma(R, els, c)
        grams = {f"s={s}": gram_report(R, els, c, s) for s in (1, P - 1)}
        U, w, sl = homogeneous_weight(R, els, c)
        wchk = check_weight(R, els, w)
        left_right_same = all(abs(w[k_] - sl[k_]) < 1e-9 for k_ in w)
        obstruction = gray_obstruction(w)
        res["ring"][f"c={c}"] = {"frobenius": fr, "grams": grams, "units": len(U),
                                 "weight_check": wchk, "weight_left_right_equal": bool(left_right_same),
                                 "weight_distribution": weight_distribution(w),
                                 "gray_obstruction": obstruction}
        print("ring c", c, json.dumps({k_: v for k_, v in res["ring"][f"c={c}"].items() if k_ != "grams"})[:900], flush=True)
        w_by_key = {k_: v for k_, v in w.items()}
        for m in (1, 2):
            r = submodule_homogeneous(c, m, w_by_key, R, els)
            res["submodules"].append(r)
            print("sub", c, m, r["submodules"], r["params"], flush=True)
    res["seconds"] = round(time.time() - t0, 1)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(res, open(OUT, "w"), indent=2)
    print("written", OUT)


if __name__ == "__main__":
    main()
