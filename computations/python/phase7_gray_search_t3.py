"""Phase 7 Step 3: search for an F_3-linear [18,4]_3 code C with weight distribution
A_0=1, A_9=4, A_12=72, A_18=4 (scale t=3 of the homogeneous weight of R: wt = 12*w).

Columns of a generator matrix of C form a multiset of points of PG(3,3) with multiplicities m_P,
sum m_P = 18. For a nonzero functional a (hyperplane H_a), wt(aG) = 18 - sum_{P in H_a} m_P.
Required: hyperplane masses h_H = 18 - wt in {18-9, 18-12, 18-18} = {9, 6, 0} with
#(h=0) = 2 (weight 18 lines), #(h=6) = 36, #(h=9) = 2 (weight 9 lines).
Solve m = M^{-1} h (M = point-hyperplane incidence, invertible), require m nonnegative integer.
Enumerates all choices of the two zero-hyperplanes and two nine-hyperplanes.
Output: all solutions (multisets) and the number of codes found.  Existence of a weight-matching
F_3-isomorphism R -> C is tested separately (phase7_gray_iso_t3.py).
"""
import itertools, json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "phase7_gray_search_t3.json")
q = 3


def pg_points(dim=4):
    pts = []
    for v in itertools.product(range(q), repeat=dim):
        if any(v):
            first = next(x for x in v if x)
            if first == 1:
                pts.append(v)
    return pts


def main():
    pts = pg_points()
    N = len(pts)  # 40
    M = np.array([[1 if sum(a * b for a, b in zip(H, P)) % q == 0 else 0 for P in pts] for H in pts], dtype=float)
    Minv = np.linalg.inv(M)
    assert abs(np.linalg.det(M)) > 0.5
    sols = []
    count = 0
    idx = range(N)
    for Z in itertools.combinations(idx, 2):
        rest = [i for i in idx if i not in Z]
        for NN in itertools.combinations(rest, 2):
            h = np.full(N, 6.0)
            h[list(Z)] = 0.0
            h[list(NN)] = 9.0
            m = Minv @ h
            mr = np.round(m)
            if np.max(np.abs(m - mr)) < 1e-7 and np.all(mr >= 0):
                count += 1
                if len(sols) < 50:
                    sols.append({"zero_hyperplanes": [pts[i] for i in Z], "nine_hyperplanes": [pts[i] for i in NN],
                                 "multiplicities": {str(pts[i]): int(mr[i]) for i in range(N) if mr[i] > 0}})
    out = {"description": "PG(3,3) multiset search for [18,4]_3 with weights 9,12,18 (A=4,72,4)",
           "n_solutions_multisets": count, "examples": sols[:10]}
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(out, open(OUT, "w"), indent=2)
    print("solutions:", count)
    if sols:
        print(json.dumps(sols[0]))
    print("written", OUT)


if __name__ == "__main__":
    main()
