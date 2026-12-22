"""Phase 7 Step 3/5: MacWilliams feasibility for an F_3-linear isometry R^m -> F_3^{6m} (scale D = 4,
i.e. t=1), the only scale allowed by dual containment (see report).  The homogeneous weight distribution of
R^m (4w in {0,3,4,6}) is the m-fold convolution of the one-symbol distribution A_0=1, A_3=4, A_4=72, A_6=4.
Feasibility (nonnegative integer MacWilliams dual) is a necessary condition only.
"""
import json, os
from fractions import Fraction
from math import comb
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "phase7_gray_macwilliams_Rm.json")
q = 3
one = {0: 1, 3: 4, 4: 72, 6: 4}


def conv(a, b):
    c = {}
    for i, x in a.items():
        for j, y in b.items():
            c[i + j] = c.get(i + j, 0) + x * y
    return c


def kraw(L, j, i):
    return sum((-1) ** s * (q - 1) ** (j - s) * comb(i, s) * comb(L - i, j - s) for s in range(j + 1))


def check(m):
    A = {0: 1}
    for _ in range(m):
        A = conv(A, one)
    L = 6 * m
    dim = 4 * m
    B = []
    ok = True
    for j in range(L + 1):
        s = Fraction(sum(a * kraw(L, j, i) for i, a in A.items()), q ** dim)
        B.append(str(s))
        if s.denominator != 1 or s < 0:
            ok = False
    return {"m": m, "L": L, "dim": dim, "A": {str(k): v for k, v in sorted(A.items())},
            "dual_distribution": B, "MacWilliams_nonnegative_integer": ok}


if __name__ == "__main__":
    res = [check(m) for m in (1, 2, 3)]
    for r in res:
        print("m", r["m"], "L", r["L"], "feasible", r["MacWilliams_nonnegative_integer"])
    json.dump({"description": "MacWilliams feasibility, F_3-linear isometry R^m -> F_3^{6m}, scale 4",
               "results": res}, open(OUT, "w"), indent=2)
    print("written", OUT)
