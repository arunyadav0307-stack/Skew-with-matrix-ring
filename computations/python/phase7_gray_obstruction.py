"""Phase 7 Step 3: exact MacWilliams feasibility for an F_3-linear isometry (R, D*w) -> (F_3^L, Hamming).

If phi: R -> F_3^L is F_3-linear with wt_H(phi(x)) = D*w(x) for all x (R has F_3-dimension 4), then
C = phi(R) is a linear [L,4]_3 code with A_0=1, A_{3t}=4, A_{4t}=72, A_{6t}=4 where D=4t, and
the averaging identity forces L = 6t (sum of nonzero weights = 324t = 54 L).
Its dual distribution B_j = (1/81) sum_i A_i K_j(i) must be nonnegative integers (MacWilliams).
We test t = 1..T.  This is a necessary-condition test; passing it would not prove existence.
"""
import json, os, sys
from fractions import Fraction
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "phase7_gray_obstruction.json")
q = 3
dimC = 4
WEIGHTS_BY_TYPE = {"0.75": 4, "1.0": 72, "1.5": 4}   # from phase7_weight_gray.json (c=2 and c=1)


def kraw(L, j, i):
    return sum((-1) ** s * (q - 1) ** (j - s) * comb(i, s) * comb(L - i, j - s) for s in range(0, j + 1))


def test(t):
    L = 6 * t
    A = {0: 1}
    for wt, cnt in WEIGHTS_BY_TYPE.items():
        D_w = round(float(wt) * 4 * t)
        A[D_w] = A.get(D_w, 0) + cnt
    if sum(A.values()) != q ** dimC:
        return {"t": t, "error": "count mismatch"}
    B = []
    feasible = True
    for j in range(L + 1):
        s = Fraction(sum(a * kraw(L, j, i) for i, a in A.items()), q ** dimC)
        B.append(s)
        if s.denominator != 1 or s < 0:
            feasible = False
    return {"t": t, "L": L, "A": {str(k): v for k, v in sorted(A.items())},
            "dual_distribution": [str(b) for b in B], "MacWilliams_nonnegative_integer": feasible}


if __name__ == "__main__":
    T = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    results = [test(t) for t in range(1, T + 1)]
    for r in results:
        print(r["t"], r.get("L"), r.get("MacWilliams_nonnegative_integer"), r.get("error", ""))
    out = {"description": "MacWilliams feasibility of F_3-linear Gray isometry for homogeneous weight of R",
           "T": T, "results": results,
           "any_feasible": any(r.get("MacWilliams_nonnegative_integer") for r in results)}
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(out, open(OUT, "w"), indent=2)
    print("written", OUT)
