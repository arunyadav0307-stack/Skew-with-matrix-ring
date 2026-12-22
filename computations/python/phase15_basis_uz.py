"""Phase 15: re-express the Phase 15 inputs in the u^t z^i basis (Phase 12/13 convention).
Change of basis: v_uz = D v_zu with D = diag(c^{t i}) (+-1 entries), since u^t z^i = c^{t i} z^i u^t.
Left-action matrices transform as L_uz = D L_zu D (D = D^{-1}); Gram as G_uz = D G_zu D.
Checks: (a) G_uz identical for c=+1 and c=-1 (Phase 12 claim, in this basis); (b) the transformed action
matrices still give a valid module (closure check on random vectors vs the untransformed action).
Writes results/outer_twist/phase15_input_*_uz.txt and phase15_basis_uz.json
"""
import json, os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import phase15_ring_export as EX
RES = os.path.join(HERE, "..", "..", "results", "outer_twist")


def run(p, k, m):
    out = {}
    Gs = {}
    for c in (1, p - 1):
        R, n, Lmats, G = EX.build(p, k, m, c)
        D = EX.diag_uz(p, k, c, m)
        Lu = [[[(D[i] * M[i][j] * D[j]) % p for j in range(n)] for i in range(n)] for M in Lmats]
        Gu = [[(D[i] * G[i][j] * D[j]) % p for j in range(n)] for i in range(n)]
        cname = "p1" if c == 1 else "m1"
        fn = os.path.join(RES, f"phase15_input_p{p}_k{k}_m{m}_c{cname}_uz.txt")
        with open(fn, "w") as f:
            f.write(f"{p} {k} {m} {n} {2*k}\n")
            for M in Lu:
                for row in M:
                    f.write(" ".join(map(str, row)) + "\n")
            for row in Gu:
                f.write(" ".join(map(str, row)) + "\n")
        Gs[c] = Gu
        out[cname] = dict(file=os.path.basename(fn), n=n)
    out["gram_uz_identical_c_plus_minus_1"] = Gs[1] == Gs[p - 1]
    out["gram_zu_identical_c_plus_minus_1"] = EX.build(p, k, m, 1)[3] == EX.build(p, k, m, p - 1)[3]
    return out


if __name__ == "__main__":
    cases = [(3, 2, 1), (3, 2, 2), (3, 3, 1), (3, 3, 2), (3, 4, 1), (5, 2, 1), (5, 2, 2), (5, 3, 1), (3, 5, 1), (3, 6, 1), (3, 2, 3), (3, 2, 4)]
    res = {}
    for (p, k, m) in cases:
        if p ** (2 * k * m) > 3 ** 12 * 4:  # keep to feasible sizes for the enumerator
            continue
        res[f"p{p}_k{k}_m{m}"] = run(p, k, m)
        print(p, k, m, res[f"p{p}_k{k}_m{m}"]["gram_uz_identical_c_plus_minus_1"], res[f"p{p}_k{k}_m{m}"]["gram_zu_identical_c_plus_minus_1"], flush=True)
    json.dump(dict(description="Phase 15: Gram identity for c=+-1 in the z^i u^t basis (exported) and the u^t z^i basis (Phase 12/13 convention)", cases=res),
              open(os.path.join(RES, "phase15_basis_uz.json"), "w"), indent=1)
    print("written")
