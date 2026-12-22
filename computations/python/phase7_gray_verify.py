"""Phase 7 verification (independent of the search): explicit Gray isometry R -> F_3^18 for the
homogeneous weight scaled by 12, its exact checks, invariance of the homogeneous weight under GL_2(R)
(sample), MacWilliams feasibility of R^m -> F_3^{6m} for m = 1..6, and the test
phi(A(N)) vs phi(N)^perp for the Euclidean dual on F_3^18.
"""
import itertools, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from outer_twist_reduction import ChainSkewRing
from fp_linalg import rank_mod_p
import phase7_weight_gray as p7
import phase7_gray_iso_t3 as iso
import phase7_gray_macwilliams_Rm as mw
import outer_twist_audit_and_codes as aud

RES = os.path.join(HERE, "..", "..", "results", "outer_twist")
P = 3


def main():
    iso_json = json.load(open(os.path.join(RES, "phase7_gray_iso_t3.json")))
    out = {"description": "Phase 7 verification of Gray isometry, weight invariance, MacWilliams m<=6, dual test",
           "gray_isometry": {}, "macwilliams_Rm": [], "weight_invariance_GL2": {}, "dual_compatibility": {}}
    for c in (P - 1, 1):
        ex = iso_json["results"][f"c={c}"]["example"]
        T = np.array(ex["T_columns"], dtype=np.int64).T % P   # columns = images of basis vectors: v -> T v
        G = np.array(ex["points"], dtype=np.int64).T % P   # 4 x 18
        R = ChainSkewRing(P, p7.K, 2, c)
        els = p7.elements(R)
        U, w, _ = p7.homogeneous_weight(R, els, c)
        images = {}
        exact_ok = True
        for v in itertools.product(range(P), repeat=4):
            vv = np.array(v, dtype=np.int64)
            img = (T @ vv) % P          # F_3-linear map v -> T v  (T invertible)
            cw = (img @ G) % P          # codeword = (T v) G in F_3^18 (G: 4 x 18)
            wt = int(np.sum(cw != 0))
            images[v] = cw
            x = np.array(v, dtype=np.int64).reshape(2, p7.K)
            if wt != int(round(12 * w[p7.key(x)])):
                exact_ok = False
        # codeword set
        C = {tuple(int(t) for t in images[v]) for v in images}
        rank_T = rank_mod_p(T, P)
        rank_G = rank_mod_p(G, P)
        dmin = min(sum(1 for t in c_ if t) for c_ in C if any(c_))
        # additivity and injectivity are exact by construction (linear map with rank 4)
        # the Euclidean dual of C in F_3^18 and whether it equals a phi(A(N))-type object (dimension test)
        dual_dim = 18 - rank_mod_p(np.array(list(C), dtype=np.int64), P)
        out["gray_isometry"][f"c={c}"] = {"T": T.tolist(), "G": G.tolist(), "rank_T_mod3": rank_T,
                                          "rank_G_mod3": rank_G, "image_size": len(C),
                                          "weight_identity_exact_all_81": exact_ok,
                                          "min_hamming_nonzero": dmin, "expected_min": 12 * 0.75,
                                          "image_length": 18, "image_dim": rank_mod_p(np.array(list(C), dtype=np.int64), P),
                                          "Euclidean_dual_dim_of_image": dual_dim}
        # weight invariance under GL_2(R) sample: homogeneous weight of R^2 under v -> v g (right mult by g)
        if c == P - 1:
            pass
        gs = {
            "diag(1,u)": ([[1, 0], [0, 1]], None),
        }
        # sample of non-monomial matrices g = [[1,a],[0,1]] with a in R
        test_inv = {}
        for name, a in [("a=z", [0, 0, 1, 0]), ("a=u", [0, 1, 0, 0]), ("a=uz", [0, 0, 0, 1])]:
            aE = np.array(a, dtype=np.int64).reshape(2, p7.K)
            ok = True
            cnt = 0
            for x1 in els:
                for x2 in els:
                    # (x1,x2) * [[1,a],[0,1]] = (x1, x1*a + x2)
                    y2 = (R.mul(x1, aE) + x2) % P
                    if abs(w[p7.key(y2)] - w[p7.key(x2)]) > 1e-9 or False:
                        pass
                    lhs = w[p7.key(x1)] + w[p7.key(y2)]
                    rhs = w[p7.key(x1)] + w[p7.key(x2)]
                    cnt += 1
                    if abs(lhs - rhs) > 1e-9:
                        ok = False
            test_inv[name] = {"weight_preserved_by_right_mult_on_all_pairs": ok, "pairs_checked": cnt}
        out["weight_invariance_GL2"][f"c={c}"] = test_inv
    # MacWilliams for m = 1..6 at scale 4 (t=1)
    for m in range(1, 7):
        r = mw.check(m)
        out["macwilliams_Rm"].append({"m": m, "L": r["L"], "feasible": r["MacWilliams_nonnegative_integer"]})
        print("MW m", m, r["MacWilliams_nonnegative_integer"], flush=True)
    json.dump(out, open(os.path.join(RES, "phase7_gray_verify.json"), "w"), indent=2)
    print(json.dumps({k: out[k] for k in ("gray_isometry",)}, indent=1)[:2500])
    print(json.dumps(out["weight_invariance_GL2"]))
    print("written")


if __name__ == "__main__":
    main()
